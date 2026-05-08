#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DEFAULT_MODES = ["zero-shot", "few-shot", "agent"]
DEFAULT_METRICS = ["ex", "ex_value_only", "lev", "ves"]
LABELS = {
    "ex": "Execution Accuracy (per task: 0/1)",
    "ex_value_only": "Execution Accuracy Value Only (per task: 0/1)",
    "lev": "Normalized Levenshtein Distance",
    "ves": "Valid Efficiency Score",
}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate boxplots from per-task metrics in evaluation_report.json files.")
    p.add_argument("--reports-dir", default="predictions", help="Directory with mode subfolders.")
    p.add_argument("--modes", nargs="*", default=DEFAULT_MODES, help="Modes to include.")
    p.add_argument("--metrics", nargs="*", default=DEFAULT_METRICS, help="Detail metrics to plot.")
    p.add_argument("--output-dir", default="figures", help="Output directory.")
    return p.parse_args()


def load_long_df(reports_dir: Path, modes: list[str]) -> pd.DataFrame:
    rows = []
    for mode in modes:
        report_path = reports_dir / mode / "evaluation_report.json"
        if not report_path.exists():
            raise FileNotFoundError(f"File not found: {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        for detail in report.get("details", []):
            task_id = detail.get("task_id")
            for metric in DEFAULT_METRICS:
                if metric in detail and detail[metric] is not None:
                    rows.append(
                        {
                            "mode": mode,
                            "task_id": task_id,
                            "metric": metric,
                            "value": float(detail[metric]),
                        }
                    )
    if not rows:
        raise RuntimeError("No per-task detail rows found in reports.")
    return pd.DataFrame(rows)


def save_task_metrics_csv(df: pd.DataFrame, output_dir: Path) -> None:
    out_csv = output_dir / "task_level_metrics_long.csv"
    df.to_csv(out_csv, index=False)


def plot_metric_boxplot(df: pd.DataFrame, metric: str, output_dir: Path) -> None:
    subset = df[df["metric"] == metric].copy()
    if subset.empty:
        print(f"[skip] no rows for metric: {metric}")
        return

    grouped = [g["value"].values for _, g in subset.groupby("mode")]
    labels = [m for m, _ in subset.groupby("mode")]

    fig, ax = plt.subplots(figsize=(8, 4.8))
    ax.boxplot(grouped, labels=labels, showmeans=True)
    ax.set_title(f"Boxplot by mode: {metric}")
    ax.set_xlabel("Mode")
    ax.set_ylabel(LABELS.get(metric, metric))
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    fig.tight_layout()
    fig.savefig(output_dir / f"boxplot_{metric}.png", dpi=180)
    plt.close(fig)


def main() -> None:
    args = parse_args()
    reports_dir = Path(args.reports_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    df = load_long_df(reports_dir, args.modes)
    save_task_metrics_csv(df, output_dir)

    for metric in args.metrics:
        plot_metric_boxplot(df, metric, output_dir)

    print(f"OK: boxplots generated in {output_dir}")
    print("Source: per-task values from evaluation_report.json details.")


if __name__ == "__main__":
    main()
