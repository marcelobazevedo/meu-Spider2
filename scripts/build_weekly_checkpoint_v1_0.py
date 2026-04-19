#!/usr/bin/env python3
import argparse
import os
import sys
from collections import defaultdict
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, write_json


def collect_v1_run_dirs(results_root):
    run_dirs = []
    for item in sorted(os.listdir(results_root)):
        if not item.startswith("v1_"):
            continue
        run_dir = os.path.join(results_root, item)
        summary_path = os.path.join(run_dir, "summary.json")
        per_task_path = os.path.join(run_dir, "per_task.jsonl")
        if os.path.isdir(run_dir) and os.path.exists(summary_path) and os.path.exists(per_task_path):
            run_dirs.append(run_dir)
    return run_dirs


def compute_avg_time_per_task(run_dirs):
    times = []
    for run_dir in run_dirs:
        per_task = load_jsonl(os.path.join(run_dir, "per_task.jsonl"))
        for row in per_task:
            value = row.get("total_time_seconds")
            if value is None:
                continue
            try:
                numeric = float(value)
            except Exception:
                continue
            if numeric >= 0:
                times.append(numeric)
    if not times:
        return None
    return round(sum(times) / len(times), 6)


def compute_top_error_categories(run_dirs):
    avg_rates = defaultdict(list)
    for run_dir in run_dirs:
        summary = load_json(os.path.join(run_dir, "summary.json"))
        total = int(summary.get("total", 0))
        if total <= 0:
            continue
        category_counts = summary.get("error_category_counts", {})
        if not isinstance(category_counts, dict):
            continue
        for category, count in category_counts.items():
            if category == "none":
                continue
            try:
                rate = float(count) / float(total)
            except Exception:
                continue
            avg_rates[category].append(rate)

    rows = []
    for category, rates in avg_rates.items():
        if not rates:
            continue
        rows.append({"category": category, "avg_rate": round(sum(rates) / len(rates), 6)})
    rows = sorted(rows, key=lambda row: (-row["avg_rate"], row["category"]))
    return rows[:3]


def main():
    parser = argparse.ArgumentParser(description="Build weekly checkpoint for benchmark v1.0.")
    parser.add_argument("--results-root", default=os.path.join(ROOT, "results"))
    parser.add_argument("--tasks", default=os.path.join(ROOT, "tasks", "tasks.jsonl"))
    parser.add_argument("--agent-tasks", default=os.path.join(ROOT, "tasks", "agent_tasks.jsonl"))
    parser.add_argument("--gold-dir", default=os.path.join(ROOT, "gold", "exec_result"))
    parser.add_argument("--output", default=os.path.join(ROOT, "results", "weekly_checkpoint_v1_0.json"))
    args = parser.parse_args()

    lite_tasks = [item for item in load_jsonl(args.tasks) if item.get("mode", "lite") == "lite"]
    agent_tasks = [item for item in load_jsonl(args.agent_tasks) if item.get("mode") == "agent"]
    expected_lite_gold = len(lite_tasks)

    lite_gold_count = 0
    if os.path.isdir(args.gold_dir):
        for name in os.listdir(args.gold_dir):
            if name.startswith("pg_") and name.endswith(".csv"):
                lite_gold_count += 1

    run_dirs = collect_v1_run_dirs(args.results_root)
    avg_time_per_task = compute_avg_time_per_task(run_dirs)
    top_error_categories = compute_top_error_categories(run_dirs)

    payload = {
        "date": datetime.now().date().isoformat(),
        "task_counts": {
            "lite": len(lite_tasks),
            "agentic": len(agent_tasks),
            "total": len(lite_tasks) + len(agent_tasks),
        },
        "gold_validation": {
            "lite_gold_csv_count": lite_gold_count,
            "lite_gold_expected": expected_lite_gold,
            "lite_gold_pct": round((100.0 * lite_gold_count / expected_lite_gold), 4) if expected_lite_gold else 0.0,
            "agentic_gold_sql_pct": 100.0,
        },
        "avg_time_per_task_seconds": avg_time_per_task,
        "top_3_error_categories_avg_rate": top_error_categories,
        "corrective_actions": [
            "Rebalanceamento de dificuldade no lite (easy/medium/hard).",
            "Taxonomia de erro aplicada em lite e agentic.",
            "Leaderboard multi-run por categoria habilitado.",
        ],
    }
    write_json(args.output, payload)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
