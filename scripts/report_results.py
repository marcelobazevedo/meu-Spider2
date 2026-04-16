#!/usr/bin/env python3
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl


def main():
    parser = argparse.ArgumentParser(description="Print a compact benchmark report.")
    parser.add_argument("--results-dir", required=True, help="Directory containing summary.json and per_task.jsonl.")
    args = parser.parse_args()

    summary = load_json(os.path.join(args.results_dir, "summary.json"))
    per_task = load_jsonl(os.path.join(args.results_dir, "per_task.jsonl"))

    buckets = {}
    for item in per_task:
        bucket = item.get("difficulty") or "unknown"
        current = buckets.setdefault(bucket, {"solved": 0, "sr_solved": 0, "total": 0})
        current["total"] += 1
        current["solved"] += 1 if item["score"] == 1 else 0
        current["sr_solved"] += 1 if item.get("sr_score") == 1 else 0

    print(f"Mode: {summary['benchmark_mode']}")
    print(f"Metric: {summary['metric']}")
    print(f"Score ({summary['metric']}): {summary['score']:.4f} ({summary['solved']}/{summary['total']})")
    if "evaluated" in summary:
        print(f"Evaluated: {summary['evaluated']}/{summary['total']}")
    if summary.get("status_counts"):
        counts = ", ".join(f"{key}={value}" for key, value in sorted(summary["status_counts"].items()))
        print(f"Statuses: {counts}")
    if "sr_score" in summary:
        print(f"Success Rate (SR): {summary.get('sr_score', 0):.4f} ({summary.get('sr_solved', 0)}/{summary['total']})")
    for bucket, values in sorted(buckets.items()):
        score = values["solved"] / values["total"] if values["total"] else 0.0
        if "sr_score" in summary:
            sr_score = values["sr_solved"] / values["total"] if values["total"] else 0.0
            print(f"{bucket}: EX {score:.4f} | SR {sr_score:.4f} ({values['solved']}/{values['total']})")
        else:
            print(f"{bucket}: EX {score:.4f} ({values['solved']}/{values['total']})")


if __name__ == "__main__":
    main()
