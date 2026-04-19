#!/usr/bin/env python3
import argparse
import csv
import json
import os
import sys
import tempfile
import re
import time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv, table_match, write_json, write_jsonl


def read_results_metadata(path):
    with open(path, "r", encoding="utf-8") as handle:
        return [row for row in csv.DictReader(handle)]


def normalize_answer_paths(row):
    answer_type = row["answer_type"]
    payload = row["answer_or_path"]
    if answer_type == "files":
        return [item.strip() for item in payload.split(",") if item.strip()]
    return payload


def json_scalar_match(pred_value, gold_value, numeric=False, tolerance=1e-2):
    if numeric:
        try:
            return abs(float(pred_value) - float(gold_value)) <= tolerance
        except Exception:
            return False
    return str(pred_value) == str(gold_value)


def to_float(value):
    if isinstance(value, (int, float)):
        return float(value)
    return float(str(value))


def validate_json_rules(predicted, rules):
    non_empty_fields = rules.get("non_empty_fields", [])
    for field in non_empty_fields:
        value = predicted.get(field, "")
        if value is None or str(value).strip() == "":
            return 0, f"rule_non_empty_failed:{field}"

    enum_fields = rules.get("enum_fields", {})
    for field, allowed in enum_fields.items():
        if field not in predicted:
            return 0, f"rule_missing_field:{field}"
        if str(predicted[field]) not in {str(item) for item in allowed}:
            return 0, f"rule_enum_failed:{field}"

    regex_fields = rules.get("regex_fields", {})
    for field, pattern in regex_fields.items():
        if field not in predicted:
            return 0, f"rule_missing_field:{field}"
        if re.match(pattern, str(predicted[field])) is None:
            return 0, f"rule_regex_failed:{field}"

    numeric_min = rules.get("numeric_min", {})
    for field, min_value in numeric_min.items():
        if field not in predicted:
            return 0, f"rule_missing_field:{field}"
        try:
            if to_float(predicted[field]) < float(min_value):
                return 0, f"rule_numeric_min_failed:{field}"
        except Exception:
            return 0, f"rule_numeric_cast_failed:{field}"

    numeric_max = rules.get("numeric_max", {})
    for field, max_value in numeric_max.items():
        if field not in predicted:
            return 0, f"rule_missing_field:{field}"
        try:
            if to_float(predicted[field]) > float(max_value):
                return 0, f"rule_numeric_max_failed:{field}"
        except Exception:
            return 0, f"rule_numeric_cast_failed:{field}"

    comparisons = rules.get("comparisons", [])
    for item in comparisons:
        left_field = item.get("left")
        op = item.get("op")
        right_field = item.get("right")
        right_value = item.get("right_value")
        if not left_field or not op or (right_field is None and right_value is None):
            return 0, "rule_comparison_config_error"
        if left_field not in predicted:
            return 0, f"rule_missing_field:{left_field}"

        try:
            left_value = to_float(predicted[left_field])
            if right_field is not None:
                if right_field not in predicted:
                    return 0, f"rule_missing_field:{right_field}"
                right_val = to_float(predicted[right_field])
            else:
                right_val = float(right_value)
        except Exception:
            return 0, f"rule_comparison_cast_failed:{left_field}"

        if op == ">=" and not (left_value >= right_val):
            return 0, f"rule_comparison_failed:{left_field}_{op}"
        if op == ">" and not (left_value > right_val):
            return 0, f"rule_comparison_failed:{left_field}_{op}"
        if op == "<=" and not (left_value <= right_val):
            return 0, f"rule_comparison_failed:{left_field}_{op}"
        if op == "<" and not (left_value < right_val):
            return 0, f"rule_comparison_failed:{left_field}_{op}"
        if op == "==" and not (left_value == right_val):
            return 0, f"rule_comparison_failed:{left_field}_{op}"
        if op == "!=" and not (left_value != right_val):
            return 0, f"rule_comparison_failed:{left_field}_{op}"
        if op not in {">=", ">", "<=", "<", "==", "!="}:
            return 0, f"rule_comparison_operator_unsupported:{op}"

    return 1, ""


def classify_agent_error(task, status, error_text):
    if status == "ok":
        return "none"
    if status in {"missing_artifact"}:
        return "formato"
    if status in {"max_steps_exceeded"}:
        return "execucao"
    if status in {"unsupported_evaluator", "evaluation_error"}:
        return "execucao"

    question = (task.get("question") or "").lower()
    error = (error_text or "").lower()
    combined = f"{question}\n{error}"

    if "gold_sql_error" in error:
        return "execucao"
    if any(token in error for token in ["rule_regex_failed", "rule_enum_failed", "rule_non_empty_failed", "rule_missing_field", "missing_field"]):
        return "formato"
    if any(token in error for token in ["rule_numeric_cast_failed", "rule_comparison_cast_failed"]):
        return "formato"
    if any(token in error for token in ["field_mismatch:date", "field_mismatch:date_record", "field_mismatch:january", "field_mismatch:february"]):
        return "temporal"
    if any(token in combined for token in ["janeiro", "fevereiro", "data", "month"]) and "field_mismatch" in error:
        return "temporal"
    if any(token in error for token in ["field_mismatch", "rule_comparison_failed", "rule_numeric_min_failed", "rule_numeric_max_failed"]):
        return "logica"
    return "execucao"


def json_sql_match(config, artifact_path, gold_sql, parameters):
    tolerance = config["evaluation"].get("numeric_tolerance", 1e-2)
    with tempfile.TemporaryDirectory(prefix="agent_gold_") as temp_dir:
        gold_csv = os.path.join(temp_dir, "gold.csv")
        code, stderr = run_sql_to_csv(config, gold_sql, gold_csv, config["evaluation"]["default_timeout_seconds"])
        if code != 0:
            return 0, f"gold_sql_error: {stderr}"

        rows = load_jsonl(gold_csv) if gold_csv.endswith(".jsonl") else None
        del rows
        with open(gold_csv, "r", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            gold_rows = list(reader)
        if len(gold_rows) != 1:
            return 0, "json_sql_match expects exactly one gold row"

        gold_row = gold_rows[0]
        predicted = json.loads(open(artifact_path, "r", encoding="utf-8").read())
        required_fields = parameters.get("required_fields") or list(gold_row.keys())
        numeric_fields = set(parameters.get("numeric_fields") or [])

        for field in required_fields:
            if field not in predicted:
                return 0, f"missing_field:{field}"
            if not json_scalar_match(predicted[field], gold_row.get(field), field in numeric_fields, tolerance):
                return 0, f"field_mismatch:{field}"

        rules = parameters.get("rules", {})
        if rules:
            rule_score, rule_error = validate_json_rules(predicted, rules)
            if rule_score == 0:
                return 0, rule_error
        return 1, ""


def csv_sql_match(config, artifact_path, gold_sql, parameters):
    with tempfile.TemporaryDirectory(prefix="agent_gold_") as temp_dir:
        gold_csv = os.path.join(temp_dir, "gold.csv")
        code, stderr = run_sql_to_csv(config, gold_sql, gold_csv, config["evaluation"]["default_timeout_seconds"])
        if code != 0:
            return 0, f"gold_sql_error: {stderr}"
        return (
            table_match(
                artifact_path,
                gold_csv,
                required_columns=parameters.get("required_columns"),
                condition_columns=parameters.get("condition_columns"),
                ignore_order=parameters.get("ignore_order", False),
                tolerance=config["evaluation"].get("numeric_tolerance", 1e-2),
            ),
            "",
        )


def main():
    parser = argparse.ArgumentParser(description="Evaluate artifact-based agent tasks.")
    parser.add_argument("--config", required=True, help="Path to config JSON.")
    parser.add_argument("--tasks", required=True, help="Path to agent tasks JSONL.")
    parser.add_argument("--predictions-dir", required=True, help="Root directory containing produced task folders.")
    parser.add_argument("--results-dir", required=True, help="Directory to write evaluation outputs.")
    args = parser.parse_args()

    config = load_json(args.config)
    tasks = {item["task_id"]: item for item in load_jsonl(args.tasks) if item.get("mode") == "agent"}
    per_task = []
    solved = 0
    total = len(tasks)
    status_counts = {}
    error_category_counts = {}
    timed_task_count = 0
    total_eval_time_seconds = 0.0
    total_time_seconds = 0.0

    for task_id, task in tasks.items():
        task_started_perf = time.perf_counter()
        task = tasks[task_id]
        evaluation = task["evaluation"]
        score = 0
        status = "missing_artifact"
        error = ""
        task_dir = os.path.join(args.predictions_dir, task_id)
        artifact_path = os.path.join(task_dir, task["output_artifact"])
        status_path = os.path.join(task_dir, "status.json")
        task_status = {}
        if os.path.exists(status_path):
            task_status = load_json(status_path)
        generation_time_seconds = None
        try:
            raw_generation_time = task_status.get("generation_time_seconds")
            if raw_generation_time is not None:
                generation_time_seconds = float(raw_generation_time)
        except Exception:
            generation_time_seconds = None

        if task_status.get("status") == "completed" and os.path.exists(artifact_path):
            try:
                func = evaluation["func"]
                params = evaluation.get("parameters", {})
                if func == "json_sql_match":
                    score, error = json_sql_match(config, artifact_path, task["gold_sql"], params)
                elif func == "csv_sql_match":
                    score, error = csv_sql_match(config, artifact_path, task["gold_sql"], params)
                else:
                    status = "unsupported_evaluator"
                    error = func
                if status != "unsupported_evaluator":
                    status = "ok" if score == 1 else "wrong_result"
            except Exception as exc:
                status = "evaluation_error"
                error = str(exc)
        else:
            status = task_status.get("status", status)
            error = task_status.get("detail", "")

        solved += 1 if score == 1 else 0
        error_category = classify_agent_error(task, status, error)
        error_category_counts[error_category] = error_category_counts.get(error_category, 0) + 1
        status_counts[status] = status_counts.get(status, 0) + 1
        evaluation_time_seconds = round(time.perf_counter() - task_started_perf, 6)
        total_time = evaluation_time_seconds
        if generation_time_seconds is not None:
            total_time += generation_time_seconds
        total_time = round(total_time, 6)
        timed_task_count += 1
        total_eval_time_seconds += evaluation_time_seconds
        total_time_seconds += total_time
        per_task.append(
            {
                "task_id": task_id,
                "score": score,
                "status": status,
                "error_category": error_category,
                "error": error,
                "artifact_path": artifact_path,
                "difficulty": task.get("difficulty"),
                "generation_time_seconds": generation_time_seconds,
                "evaluation_time_seconds": evaluation_time_seconds,
                "total_time_seconds": total_time,
            }
        )

    summary = {
        "benchmark_mode": "agent",
        "metric": "SR",
        "score": (solved / total) if total else 0.0,
        "solved": solved,
        "total": total,
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "status_counts": status_counts,
        "error_category_counts": error_category_counts,
        "avg_eval_time_per_task_seconds": round(total_eval_time_seconds / timed_task_count, 6) if timed_task_count else None,
        "avg_time_per_task_seconds": round(total_time_seconds / timed_task_count, 6) if timed_task_count else None,
    }

    write_json(os.path.join(args.results_dir, "summary.json"), summary)
    write_jsonl(os.path.join(args.results_dir, "per_task.jsonl"), per_task)
    print(summary)


if __name__ == "__main__":
    main()
