#!/usr/bin/env python3
import argparse
import csv
import json
import os
import sys
import tempfile
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, number_match, run_sql_to_csv, string_match, table_match, write_json, write_jsonl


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

    for task_id, task in tasks.items():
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
        status_counts[status] = status_counts.get(status, 0) + 1
        per_task.append(
            {
                "task_id": task_id,
                "score": score,
                "status": status,
                "error": error,
                "artifact_path": artifact_path,
                "difficulty": task.get("difficulty"),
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
    }

    write_json(os.path.join(args.results_dir, "summary.json"), summary)
    write_jsonl(os.path.join(args.results_dir, "per_task.jsonl"), per_task)
    print(summary)


if __name__ == "__main__":
    main()
