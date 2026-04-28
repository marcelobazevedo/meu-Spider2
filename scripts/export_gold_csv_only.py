#!/usr/bin/env python3
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv


def main():
    parser = argparse.ArgumentParser(description="Materialize only gold CSV files in a flat output directory.")
    parser.add_argument("--config", required=True, help="Path to config JSON.")
    parser.add_argument("--tasks", required=True, help="Path to tasks JSONL.")
    parser.add_argument("--output-dir", default=os.path.join(ROOT, "gold"), help="Directory for gold CSV files.")
    args = parser.parse_args()

    config = load_json(args.config)
    tasks = load_jsonl(args.tasks)
    timeout = config["evaluation"]["default_timeout_seconds"]

    os.makedirs(args.output_dir, exist_ok=True)

    written = 0
    for task in tasks:
        sql = (task.get("gold_sql") or "").strip()
        if not sql:
            continue

        preferred_name = os.path.basename(task.get("gold_result_path") or "")
        output_name = preferred_name if preferred_name else f"{task['task_id']}.csv"
        output_path = os.path.join(args.output_dir, output_name)

        code, stderr = run_sql_to_csv(config, sql, output_path, timeout)
        if code != 0:
            raise SystemExit(f"Failed to materialize {task['task_id']}: {stderr}")

        written += 1
        print(f"Wrote {output_path}")

    print(f"Done. {written} gold CSV file(s) created in {args.output_dir}.")


if __name__ == "__main__":
    main()
