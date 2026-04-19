#!/usr/bin/env python3
import argparse
import csv
import os
import sys
import tempfile
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, run_sql_to_csv, write_json, write_jsonl


def csv_row_count(path):
    with open(path, "r", encoding="utf-8") as handle:
        return sum(1 for _ in csv.DictReader(handle))


def main():
    parser = argparse.ArgumentParser(description="Review v1.0 stratified sample (agent-assisted).")
    parser.add_argument("--config", default=os.path.join(ROOT, "config.json"))
    parser.add_argument("--input", default=os.path.join(ROOT, "manifests", "human_review_v1_0_sample.jsonl"))
    parser.add_argument("--output", default=os.path.join(ROOT, "manifests", "human_review_v1_0_completed.jsonl"))
    parser.add_argument("--summary", default=os.path.join(ROOT, "results", "human_review_v1_0_summary.json"))
    args = parser.parse_args()

    config = load_json(args.config)
    rows = load_jsonl(args.input)
    timeout = config["evaluation"]["default_timeout_seconds"]

    reviewed = []
    status_counts = {}
    for row in rows:
        item = dict(row)
        gold_sql = item.get("gold_sql", "")
        status = "review_fail"
        notes = ""
        if not gold_sql.strip():
            status = "review_fail"
            notes = "gold_sql vazio"
        else:
            with tempfile.TemporaryDirectory(prefix="review_v1_0_") as tmp:
                csv_path = os.path.join(tmp, "out.csv")
                code, stderr = run_sql_to_csv(config, gold_sql, csv_path, timeout)
                if code != 0:
                    status = "review_fail"
                    notes = f"erro_sql: {stderr[:180]}"
                else:
                    count = csv_row_count(csv_path)
                    status = "review_pass"
                    notes = f"consulta executa; linhas={count}"

        item["review_status"] = status
        item["review_notes"] = notes
        item["reviewed_at"] = datetime.now(timezone.utc).isoformat()
        reviewed.append(item)
        status_counts[status] = status_counts.get(status, 0) + 1

    write_jsonl(args.output, reviewed)
    write_json(
        args.summary,
        {
            "sample_size": len(reviewed),
            "status_counts": status_counts,
            "generated_at": datetime.now(timezone.utc).isoformat(),
        },
    )
    print(f"Wrote {args.output}")
    print(f"Wrote {args.summary}")


if __name__ == "__main__":
    main()
