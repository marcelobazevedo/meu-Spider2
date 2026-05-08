#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DEFAULT_MODES = ["zero-shot", "few-shot", "agent"]
METRICS = [
    ("ex", "EX (per task)", (0.0, 1.0)),
    ("lev", "Levenshtein", (0.0, 1.0)),
    ("ves", "VES", (0.0, 1.0)),
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate a single panel with boxplots from per-task report details.")
    p.add_argument("--reports-dir", default="predictions", help="Directory with mode subfolders.")
    p.add_argument("--modes", nargs="*", default=DEFAULT_MODES, help="Modes to include.")
    p.add_argument("--output-dir", default="figures", help="Output directory.")
    p.add_argument("--output-name", default="boxplot_panel_metrics.png", help="Output image filename.")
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
            for metric, _, _ in METRICS:
                if metric in detail and detail[metric] is not None:
                    rows.append({"mode": mode, "task_id": task_id, "metric": metric, "value": float(detail[metric])})
    if not rows:
        raise RuntimeError("No per-task detail rows found in reports.")
    return pd.DataFrame(rows)


def load_sr_by_mode(reports_dir: Path, modes: list[str]) -> dict[str, float]:
    sr = {}
    for mode in modes:
        report_path = reports_dir / mode / "evaluation_report.json"
        if not report_path.exists():
            raise FileNotFoundError(f"File not found: {report_path}")
        report = json.loads(report_path.read_text(encoding="utf-8"))
        summary = report.get("summary", {})
        sr[mode] = float(summary.get("success_rate", summary.get("success_rate_pct", 0.0) / 100.0))
    return sr


def main() -> None:
    args = parse_args()
    reports_dir = Path(args.reports_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams.update(
        {
            "font.size": 10,
            "axes.titlesize": 11,
            "axes.labelsize": 10,
            "xtick.labelsize": 9,
            "ytick.labelsize": 9,
            "legend.fontsize": 9,
        }
    )

    df = load_long_df(reports_dir, args.modes)
    sr_by_mode = load_sr_by_mode(reports_dir, args.modes)

    fig, axes = plt.subplots(2, 2, figsize=(11, 7), constrained_layout=True)
    axes = list(axes.flatten() if hasattr(axes, "flatten") else axes)

    for ax, (metric, label, ylims) in zip(axes, METRICS):
        subset = df[df["metric"] == metric]
        grouped = [g["value"].values for _, g in subset.groupby("mode")]
        labels = [m for m, _ in subset.groupby("mode")]
        short_labels = [lbl.replace("zero-shot", "Zero").replace("few-shot", "Few").replace("agent", "Agent") for lbl in labels]
        ax.boxplot(grouped, labels=labels, showmeans=True)
        ax.set_xticklabels(short_labels)
        ax.set_title(label)
        ax.set_xlabel("Mode")
        ax.set_ylabel("Value")
        ax.set_ylim(*ylims)
        ax.grid(axis="y", linestyle="--", alpha=0.35)

    # 4th panel: SR as bar chart (aggregate metric per mode)
    ax_sr = axes[-1]
    modes = list(sr_by_mode.keys())
    mode_labels = [m.replace("zero-shot", "Zero").replace("few-shot", "Few").replace("agent", "Agent") for m in modes]
    sr_vals = [sr_by_mode[m] for m in modes]
    bars = ax_sr.bar(mode_labels, sr_vals, color=["#4C78A8", "#F58518", "#54A24B"])
    ax_sr.set_title("SR (aggregate)")
    ax_sr.set_xlabel("Mode")
    ax_sr.set_ylabel("Value")
    ax_sr.set_ylim(0.0, 1.0)
    ax_sr.grid(axis="y", linestyle="--", alpha=0.35)
    for b, v in zip(bars, sr_vals):
        ax_sr.text(b.get_x() + b.get_width() / 2, b.get_height(), f"{v:.2f}", ha="center", va="bottom", fontsize=9)

    fig.suptitle("NL2SQL Benchmark (20 tasks): Metric Distributions by Mode", fontsize=13, fontweight="bold")

    out = output_dir / args.output_name
    fig.savefig(out, dpi=300, bbox_inches="tight")
    fig.savefig(out.with_suffix(".pdf"), bbox_inches="tight")
    plt.close(fig)

    # Optional CSV export for reproducibility
    df.to_csv(output_dir / "task_level_metrics_long.csv", index=False)

    print(f"OK: panel generated at {out}")


if __name__ == "__main__":
    main()
