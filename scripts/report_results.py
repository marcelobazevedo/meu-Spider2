#!/usr/bin/env python3
import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl
from eval_utils import write_json


def main():
    parser = argparse.ArgumentParser(description="Print a compact benchmark report.")
    parser.add_argument("--results-dir", required=True, help="Directory containing summary.json and per_task.jsonl.")
    args = parser.parse_args()

    summary = load_json(os.path.join(args.results_dir, "summary.json"))
    per_task = load_jsonl(os.path.join(args.results_dir, "per_task.jsonl"))

    buckets = {}
    error_buckets = {}
    for item in per_task:
        bucket = item.get("difficulty") or "unknown"
        current = buckets.setdefault(bucket, {"solved": 0, "sr_solved": 0, "total": 0})
        current["total"] += 1
        current["solved"] += 1 if item["score"] == 1 else 0
        current["sr_solved"] += 1 if item.get("sr_score") == 1 else 0

        category = item.get("error_category") or "unknown"
        error_current = error_buckets.setdefault(bucket, {})
        error_current[category] = error_current.get(category, 0) + 1

    print(f"Mode: {summary['benchmark_mode']}")
    print(f"Metric: {summary['metric']}")
    print(f"Score ({summary['metric']}): {summary['score']:.4f} ({summary['solved']}/{summary['total']})")
    if "evaluated" in summary:
        print(f"Evaluated: {summary['evaluated']}/{summary['total']}")
    if summary.get("status_counts"):
        counts = ", ".join(f"{key}={value}" for key, value in sorted(summary["status_counts"].items()))
        print(f"Statuses: {counts}")
    if summary.get("error_category_counts"):
        counts = ", ".join(f"{key}={value}" for key, value in sorted(summary["error_category_counts"].items()))
        print(f"Error Categories: {counts}")
    if "sr_score" in summary:
        print(f"Success Rate (SR): {summary.get('sr_score', 0):.4f} ({summary.get('sr_solved', 0)}/{summary['total']})")
    for bucket, values in sorted(buckets.items()):
        score = values["solved"] / values["total"] if values["total"] else 0.0
        if "sr_score" in summary:
            sr_score = values["sr_solved"] / values["total"] if values["total"] else 0.0
            print(f"{bucket}: EX {score:.4f} | SR {sr_score:.4f} ({values['solved']}/{values['total']})")
        else:
            print(f"{bucket}: EX {score:.4f} ({values['solved']}/{values['total']})")

    print("Error By Difficulty:")
    for bucket, categories in sorted(error_buckets.items()):
        ordered = ", ".join(f"{key}={value}" for key, value in sorted(categories.items()))
        print(f"{bucket}: {ordered}")

    consolidated = {
        "benchmark_mode": summary.get("benchmark_mode"),
        "metric": summary.get("metric"),
        "score": summary.get("score"),
        "status_counts": summary.get("status_counts", {}),
        "error_category_counts": summary.get("error_category_counts", {}),
        "difficulty_metrics": {
            key: {
                "total": value["total"],
                "solved": value["solved"],
                "score": (value["solved"] / value["total"]) if value["total"] else 0.0,
                "sr_solved": value["sr_solved"],
                "sr_score": (value["sr_solved"] / value["total"]) if value["total"] else 0.0,
            }
            for key, value in sorted(buckets.items())
        },
        "error_by_difficulty": {key: value for key, value in sorted(error_buckets.items())},
    }
    write_json(os.path.join(args.results_dir, "error_difficulty_report.json"), consolidated)


if __name__ == "__main__":
    main()
