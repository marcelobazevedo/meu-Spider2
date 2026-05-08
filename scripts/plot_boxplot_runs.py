#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


DEFAULT_METRICS = [
    "success_rate_pct",
    "execution_accuracy_pct",
    "execution_accuracy_value_only_pct",
    "avg_levenshtein_pct",
    "valid_efficiency_score_pct",
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate boxplots from run-level data.")
    p.add_argument("--runs-csv", required=True, help="CSV with columns: run_id,mode,<metrics>")
    p.add_argument("--output-dir", default="figures", help="Output directory")
    p.add_argument("--metrics", nargs="*", default=DEFAULT_METRICS)
    return p.parse_args()


def main() -> None:
    args = parse_args()
    out = Path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(args.runs_csv)
    required = {"run_id", "mode"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"CSV is missing required columns: {sorted(missing)}")

    for metric in args.metrics:
        if metric not in df.columns:
            print(f"[skip] metric not found in CSV: {metric}")
            continue

        fig, ax = plt.subplots(figsize=(8, 4.8))
        groups = [g[metric].dropna().values for _, g in df.groupby("mode")]
        labels = [m for m, _ in df.groupby("mode")]

        ax.boxplot(groups, labels=labels, showmeans=True)
        ax.set_title(f"Boxplot: {metric} by mode")
        ax.set_ylabel(metric)
        ax.set_xlabel("Mode")
        ax.grid(axis="y", linestyle="--", alpha=0.35)

        fig.tight_layout()
        fig.savefig(out / f"boxplot_{metric}.png", dpi=180)
        plt.close(fig)

    print(f"OK: boxplots generated in {out}")


if __name__ == "__main__":
    main()
