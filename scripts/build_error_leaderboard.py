#!/usr/bin/env python3
import argparse
import os
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, load_jsonl, write_json


ERROR_CATEGORIES = ["schema_linking", "logica", "temporal", "formato", "execucao", "none"]


def classify_status_fallback(status):
    if status in {"ok"}:
        return "none"
    if status in {"missing_prediction", "empty_prediction", "missing_artifact"}:
        return "formato"
    if status in {"sql_error"}:
        return "execucao"
    if status in {"wrong_result"}:
        return "logica"
    if status in {"max_steps_exceeded", "evaluation_error", "unsupported_evaluator"}:
        return "execucao"
    return "execucao"


def count_categories_from_per_task(per_task):
    counts = {}
    for row in per_task:
        category = row.get("error_category")
        if not category:
            category = classify_status_fallback(row.get("status", ""))
        counts[category] = counts.get(category, 0) + 1
    return counts


def normalize_category_counts(summary, per_task, total):
    if summary.get("error_category_counts"):
        return dict(summary["error_category_counts"])
    if per_task:
        return count_categories_from_per_task(per_task)

    counts = {}
    for status, count in summary.get("status_counts", {}).items():
        category = classify_status_fallback(status)
        counts[category] = counts.get(category, 0) + int(count)

    assigned = sum(counts.values())
    if total and assigned < total:
        counts["execucao"] = counts.get("execucao", 0) + (total - assigned)
    return counts


def build_run_entry(run_id, summary_path):
    summary = load_json(summary_path)
    per_task_path = os.path.join(os.path.dirname(summary_path), "per_task.jsonl")
    per_task = load_jsonl(per_task_path) if os.path.exists(per_task_path) else []

    total = int(summary.get("total", len(per_task) or 0))
    score = float(summary.get("score", 0.0))
    mode = summary.get("benchmark_mode", "unknown")
    metric = summary.get("metric", "unknown")

    category_counts = normalize_category_counts(summary, per_task, total)
    category_rates = {}
    for category in ERROR_CATEGORIES:
        value = int(category_counts.get(category, 0))
        if value > 0:
            category_rates[category] = (value / total) if total else 0.0

    return {
        "run_id": run_id,
        "mode": mode,
        "metric": metric,
        "score": score,
        "solved": int(summary.get("solved", 0)),
        "total": total,
        "evaluated": int(summary.get("evaluated", total)),
        "evaluated_at": summary.get("evaluated_at"),
        "status_counts": summary.get("status_counts", {}),
        "error_category_counts": category_counts,
        "error_category_rates": category_rates,
    }


def aggregate_mode(entries):
    entries = sorted(entries, key=lambda item: (-item["score"], item["run_id"]))
    leaderboard_overall = [
        {
            "rank": index + 1,
            "run_id": item["run_id"],
            "score": item["score"],
            "solved": item["solved"],
            "total": item["total"],
        }
        for index, item in enumerate(entries)
    ]

    by_category = {}
    for category in ERROR_CATEGORIES:
        category_items = []
        for item in entries:
            rate = item["error_category_rates"].get(category, 0.0)
            category_items.append(
                {
                    "run_id": item["run_id"],
                    "score": item["score"],
                    "rate": rate,
                    "count": int(item["error_category_counts"].get(category, 0)),
                    "total": item["total"],
                }
            )
        reverse = category == "none"
        category_items = sorted(
            category_items,
            key=lambda row: (-row["rate"], -row["score"], row["run_id"]) if reverse else (row["rate"], -row["score"], row["run_id"]),
        )
        by_category[category] = [
            {"rank": index + 1, **row}
            for index, row in enumerate(category_items)
        ]

    averages = {}
    if entries:
        for category in ERROR_CATEGORIES:
            avg = sum(item["error_category_rates"].get(category, 0.0) for item in entries) / len(entries)
            averages[category] = avg

    return {
        "run_count": len(entries),
        "leaderboard_overall": leaderboard_overall,
        "leaderboard_by_error_category": by_category,
        "average_error_rate_by_category": averages,
    }


def main():
    parser = argparse.ArgumentParser(description="Build multi-run leaderboard by error category.")
    parser.add_argument("--results-root", default=os.path.join(ROOT, "results"))
    parser.add_argument("--output", default=os.path.join(ROOT, "results", "benchmark_error_leaderboard.json"))
    parser.add_argument(
        "--run-prefix",
        default="v1_",
        help="Only include runs whose directory starts with this prefix. Use empty string to include all.",
    )
    args = parser.parse_args()

    summary_files = []
    for entry in sorted(os.listdir(args.results_root)):
        if args.run_prefix and not entry.startswith(args.run_prefix):
            continue
        run_dir = os.path.join(args.results_root, entry)
        summary_path = os.path.join(run_dir, "summary.json")
        if os.path.isdir(run_dir) and os.path.exists(summary_path):
            summary_files.append((entry, summary_path))

    entries = [build_run_entry(run_id, summary_path) for run_id, summary_path in summary_files]
    by_mode = {}
    for item in entries:
        by_mode.setdefault(item["mode"], []).append(item)

    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "results_root": args.results_root,
        "run_count": len(entries),
        "run_prefix_filter": args.run_prefix,
        "modes": {mode: aggregate_mode(items) for mode, items in sorted(by_mode.items())},
        "runs": entries,
    }
    write_json(args.output, output)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
