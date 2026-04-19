#!/usr/bin/env python3
import argparse
import os
import sys
import time
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv, table_match, write_json, write_jsonl


def classify_lite_error(task, status, error_text, sql_text):
    if status in {"missing_prediction", "empty_prediction"}:
        return "formato"
    if status == "ok":
        return "none"

    question = (task.get("question") or "").lower()
    sql = (sql_text or "").lower()
    error = (error_text or "").lower()
    combined = f"{question}\n{sql}\n{error}"

    temporal_keywords = [
        "janeiro", "fevereiro", "março", "abril", "maio", "junho",
        "julho", "agosto", "setembro", "outubro", "novembro", "dezembro",
        "entre fevereiro e janeiro", "mais recente", "mês", "mes", "month", "date", "data",
    ]
    temporal_sql_tokens = [
        "date_trunc", "extract(", "interval", "current_date", "current_timestamp", "::date",
        "to_date(", "between", "order by m.date_record", "date_record",
    ]
    question_has_temporal = any(token in question for token in temporal_keywords)
    sql_has_temporal = any(token in sql for token in temporal_sql_tokens)

    if status == "sql_error":
        if any(token in error for token in ["relation", "does not exist", "column", "invalid reference", "from-clause"]):
            return "schema_linking"
        if any(token in error for token in ["syntax error", "unterminated", "parse"]):
            return "formato"
        if any(token in error for token in ["timed out", "division by zero", "permission denied"]):
            return "execucao"
        if question_has_temporal and any(token in error for token in ["date", "timestamp", "interval", "extract", "date_trunc"]):
            return "temporal"
        return "execucao"

    if status == "wrong_result":
        if question_has_temporal and sql_has_temporal:
            return "temporal"
        logic_tokens = ["avg(", "sum(", "count(", "group by", "order by", "limit", "ratio", "delta", "variação", "maior", "menor"]
        if any(token in combined for token in logic_tokens):
            return "logica"
        return "logica"

    return "execucao"


def main():
    parser = argparse.ArgumentParser(description="Evaluate lite tasks on PostgreSQL using local table comparison.")
    parser.add_argument("--config", required=True, help="Path to config JSON.")
    parser.add_argument("--tasks", required=True, help="Path to tasks JSONL.")
    parser.add_argument("--predictions-dir", required=True, help="Directory containing <task_id>.sql files.")
    parser.add_argument("--results-dir", required=True, help="Directory to write results.")
    args = parser.parse_args()

    config = load_json(args.config)
    tasks = load_jsonl(args.tasks)
    timeout = config["evaluation"]["default_timeout_seconds"]
    tolerance = config["evaluation"]["numeric_tolerance"]
    os.makedirs(args.results_dir, exist_ok=True)
    exec_result_dir = os.path.join(args.results_dir, "exec_result")
    os.makedirs(exec_result_dir, exist_ok=True)

    per_task = []
    status_counts = {}
    error_category_counts = {}
    solved = 0
    evaluated = 0
    timed_task_count = 0
    total_eval_time_seconds = 0.0
    total_time_seconds = 0.0
    for task in tasks:
        if task.get("mode", "lite") != "lite":
            continue
        task_started_perf = time.perf_counter()
        task_id = task["task_id"]
        prediction_path = os.path.join(args.predictions_dir, f"{task_id}.sql")
        predicted_csv = os.path.join(exec_result_dir, f"{task_id}.csv")
        metadata_path = os.path.join(args.predictions_dir, f"{task_id}.meta.json")

        generation_time_seconds = None
        if os.path.exists(metadata_path):
            try:
                metadata = load_json(metadata_path)
                value = metadata.get("generation_time_seconds")
                if value is not None:
                    generation_time_seconds = float(value)
            except Exception:
                generation_time_seconds = None

        result = {
            "task_id": task_id,
            "mode": "lite",
            "difficulty": task.get("difficulty"),
            "prediction_path": prediction_path,
            "predicted_csv": predicted_csv,
            "gold_csv": os.path.join(ROOT, "gold", "exec_result", f"{task_id}.csv"),
            "score": 0,
            "status": "missing_prediction",
            "error_category": "formato",
            "generation_time_seconds": generation_time_seconds,
        }

        def finalize_and_append(row):
            nonlocal timed_task_count, total_eval_time_seconds, total_time_seconds
            evaluation_time = round(time.perf_counter() - task_started_perf, 6)
            row["evaluation_time_seconds"] = evaluation_time
            total = evaluation_time
            if row.get("generation_time_seconds") is not None:
                total += float(row["generation_time_seconds"])
            row["total_time_seconds"] = round(total, 6)
            timed_task_count += 1
            total_eval_time_seconds += evaluation_time
            total_time_seconds += total
            per_task.append(row)

        if not os.path.exists(prediction_path):
            result["error_category"] = classify_lite_error(task, result["status"], "", "")
            error_category_counts[result["error_category"]] = error_category_counts.get(result["error_category"], 0) + 1
            status_counts[result["status"]] = status_counts.get(result["status"], 0) + 1
            finalize_and_append(result)
            continue

        sql_text = ""
        with open(prediction_path, "r", encoding="utf-8") as handle:
            sql_text = handle.read().strip()
        if not sql_text:
            result["status"] = "empty_prediction"
            result["error_category"] = classify_lite_error(task, result["status"], "", sql_text)
            error_category_counts[result["error_category"]] = error_category_counts.get(result["error_category"], 0) + 1
            status_counts[result["status"]] = status_counts.get(result["status"], 0) + 1
            finalize_and_append(result)
            continue

        code, stderr = run_sql_to_csv(config, sql_text, predicted_csv, timeout)
        if code != 0:
            result["status"] = "sql_error"
            result["error"] = stderr
            result["error_category"] = classify_lite_error(task, result["status"], stderr, sql_text)
            error_category_counts[result["error_category"]] = error_category_counts.get(result["error_category"], 0) + 1
            status_counts[result["status"]] = status_counts.get(result["status"], 0) + 1
            finalize_and_append(result)
            continue

        params = task.get("comparison_params", {})
        score = table_match(
            predicted_csv,
            os.path.join(ROOT, "gold", "exec_result", f"{task_id}.csv"),
            required_columns=params.get("required_columns"),
            condition_columns=params.get("condition_columns"),
            ignore_order=params.get("ignore_order", config["evaluation"]["default_ignore_order"]),
            tolerance=tolerance,
            allow_header_mismatch=params.get("allow_header_mismatch", True),
        )

        result["score"] = score
        result["status"] = "ok" if score == 1 else "wrong_result"
        result["error_category"] = classify_lite_error(task, result["status"], "", sql_text)
        error_category_counts[result["error_category"]] = error_category_counts.get(result["error_category"], 0) + 1
        if score == 1:
            solved += 1
        evaluated += 1
        status_counts[result["status"]] = status_counts.get(result["status"], 0) + 1
        finalize_and_append(result)

    lite_tasks = [task for task in tasks if task.get("mode", "lite") == "lite"]
    total_lite = len(lite_tasks)

    summary = {
        "benchmark_mode": "lite",
        "metric": "EX",
        "score": (solved / total_lite) if total_lite else 0.0,
        "solved": solved,
        "total": total_lite,
        "evaluated": evaluated,
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "evaluation_backend": "local_table_match_on_exec_result",
        "status_counts": status_counts,
        "error_category_counts": error_category_counts,
        "execution_success_count": status_counts.get("ok", 0) + status_counts.get("wrong_result", 0),
        "avg_eval_time_per_task_seconds": round(total_eval_time_seconds / timed_task_count, 6) if timed_task_count else None,
        "avg_time_per_task_seconds": round(total_time_seconds / timed_task_count, 6) if timed_task_count else None,
    }

    write_json(os.path.join(args.results_dir, "summary.json"), summary)
    write_jsonl(os.path.join(args.results_dir, "per_task.jsonl"), per_task)
    print(summary)


if __name__ == "__main__":
    main()
