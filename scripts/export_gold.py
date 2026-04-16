#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv


def main():
    parser = argparse.ArgumentParser(description="Materialize local gold artifacts for lite evaluation.")
    parser.add_argument("--config", required=True, help="Path to config JSON.")
    parser.add_argument("--tasks", required=True, help="Path to tasks JSONL.")
    parser.add_argument("--output-dir", default=os.path.join(ROOT, "gold"), help="Directory for gold artifacts.")
    args = parser.parse_args()

    config = load_json(args.config)
    tasks = load_jsonl(args.tasks)
    timeout = config["evaluation"]["default_timeout_seconds"]
    exec_result_dir = os.path.join(args.output_dir, "exec_result")
    sql_dir = os.path.join(args.output_dir, "sql")
    eval_standard_path = os.path.join(args.output_dir, "spider2lite_eval.jsonl")

    if os.path.exists(exec_result_dir):
        shutil.rmtree(exec_result_dir)
    if os.path.exists(sql_dir):
        shutil.rmtree(sql_dir)
    os.makedirs(exec_result_dir, exist_ok=True)
    os.makedirs(sql_dir, exist_ok=True)
    eval_rows = []

    for task in tasks:
        if task.get("mode", "lite") != "lite":
            continue
        sql = task.get("gold_sql")
        if not sql:
            continue

        exec_destination = os.path.join(exec_result_dir, f"{task['task_id']}.csv")
        sql_destination = os.path.join(sql_dir, f"{task['task_id']}.sql")

        code, stderr = run_sql_to_csv(config, sql, exec_destination, timeout)
        if code != 0:
            raise SystemExit(f"Failed to materialize {task['task_id']}: {stderr}")

        with open(sql_destination, "w", encoding="utf-8") as handle:
            handle.write(sql.strip() + "\n")

        params = task.get("comparison_params", {})
        eval_rows.append(
            {
                "instance_id": task["task_id"],
                "condition_cols": params.get("condition_columns") or [],
                "ignore_order": params.get("ignore_order", config["evaluation"]["default_ignore_order"]),
            }
        )
        print(f"Wrote {exec_destination}")

    with open(eval_standard_path, "w", encoding="utf-8") as handle:
        for row in eval_rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"Wrote {eval_standard_path}")


if __name__ == "__main__":
    main()
