#!/usr/bin/env python3
import argparse
import os
import sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from eval_utils import load_json, write_json


def collect_runs(results_root, run_prefix):
    runs = []
    for run_id in sorted(os.listdir(results_root)):
        if run_prefix and not run_id.startswith(run_prefix):
            continue
        run_dir = os.path.join(results_root, run_id)
        summary_path = os.path.join(run_dir, "summary.json")
        if not os.path.isdir(run_dir) or not os.path.exists(summary_path):
            continue
        summary = load_json(summary_path)
        runs.append(
            {
                "run_id": run_id,
                "mode": summary.get("benchmark_mode", "unknown"),
                "metric": summary.get("metric", "unknown"),
                "score": float(summary.get("score", 0.0)),
                "solved": int(summary.get("solved", 0)),
                "total": int(summary.get("total", 0)),
                "evaluated": int(summary.get("evaluated", summary.get("total", 0))),
                "evaluated_at": summary.get("evaluated_at"),
                "status_counts": summary.get("status_counts", {}),
                "error_category_counts": summary.get("error_category_counts", {}),
            }
        )
    return runs


def build_mode_board(runs):
    ordered = sorted(runs, key=lambda row: (-row["score"], row["run_id"]))
    return [
        {
            "rank": index + 1,
            "run_id": row["run_id"],
            "metric": row["metric"],
            "score": row["score"],
            "solved": row["solved"],
            "total": row["total"],
            "evaluated": row["evaluated"],
            "evaluated_at": row["evaluated_at"],
            "status_counts": row["status_counts"],
            "error_category_counts": row["error_category_counts"],
        }
        for index, row in enumerate(ordered)
    ]


def main():
    parser = argparse.ArgumentParser(description="Build benchmark v1.0 internal leaderboard.")
    parser.add_argument("--results-root", default=os.path.join(ROOT, "results"))
    parser.add_argument("--output", default=os.path.join(ROOT, "results", "benchmark_v1_0_leaderboard.json"))
    parser.add_argument(
        "--run-prefix",
        default="v1_",
        help="Only include runs whose directory starts with this prefix. Use empty string to include all.",
    )
    args = parser.parse_args()

    runs = collect_runs(args.results_root, args.run_prefix)
    by_mode = {}
    for run in runs:
        by_mode.setdefault(run["mode"], []).append(run)

    payload = {
        "benchmark_id": "benchmark_v1.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "run_count": len(runs),
        "run_prefix_filter": args.run_prefix,
        "leaderboard": {mode: build_mode_board(mode_runs) for mode, mode_runs in sorted(by_mode.items())},
        "notes": "Leaderboard interno baseado em runs v1 disponíveis localmente no diretório results/.",
    }
    write_json(args.output, payload)
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
