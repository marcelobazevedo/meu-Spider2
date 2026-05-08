#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List

import matplotlib.pyplot as plt


DEFAULT_MODES = ["zero-shot", "few-shot", "agent"]
METRICS = [
    ("success_rate_pct", "Success Rate (%)"),
    ("execution_accuracy_pct", "Execution Accuracy (EX, %)"),
    ("execution_accuracy_value_only_pct", "Execution Accuracy Value Only (EX value, %)"),
    ("avg_levenshtein_pct", "Levenshtein Distance (%)"),
    ("valid_efficiency_score_pct", "Valid Efficiency Score (VES, %)"),
]


def load_summary(report_path: Path) -> Dict[str, float]:
    data = json.loads(report_path.read_text(encoding="utf-8"))
    summary = data.get("summary", {})
    return {k: float(summary.get(k, 0.0)) for k, _ in METRICS}


def plot_bar(metric_key: str, metric_label: str, mode_values: Dict[str, float], output_dir: Path) -> None:
    modes = list(mode_values.keys())
    values = [mode_values[m] for m in modes]

    fig, ax = plt.subplots(figsize=(8, 4.8))
    bars = ax.bar(modes, values)

    ax.set_title(f"{metric_label} by Mode")
    ax.set_ylabel(metric_label)
    ax.set_xlabel("Mode")
    ax.grid(axis="y", linestyle="--", alpha=0.35)

    for b, v in zip(bars, values):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height(), f"{v:.2f}", ha="center", va="bottom", fontsize=9)

    fig.tight_layout()
    out = output_dir / f"bar_{metric_key}.png"
    fig.savefig(out, dpi=180)
    plt.close(fig)


def save_table_csv(mode_to_metrics: Dict[str, Dict[str, float]], output_dir: Path) -> None:
    header = ["mode"] + [k for k, _ in METRICS]
    lines = [",".join(header)]
    for mode, mvals in mode_to_metrics.items():
        row = [mode] + [f"{mvals[k]:.4f}" for k, _ in METRICS]
        lines.append(",".join(row))
    (output_dir / "metrics_summary.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Generate metric charts by approach.")
    p.add_argument(
        "--reports-dir",
        default="predictions",
        help="Directory containing zero-shot, few-shot, and agent subfolders with evaluation_report.json",
    )
    p.add_argument(
        "--modes",
        nargs="*",
        default=DEFAULT_MODES,
        help="Modes to include (default: zero-shot few-shot agent)",
    )
    p.add_argument("--output-dir", default="figures", help="Output directory for charts and CSV")
    return p.parse_args()


def main() -> None:
    args = parse_args()
    reports_dir = Path(args.reports_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    mode_to_metrics: Dict[str, Dict[str, float]] = {}

    for mode in args.modes:
        rp = reports_dir / mode / "evaluation_report.json"
        if not rp.exists():
            raise FileNotFoundError(f"File not found: {rp}")
        mode_to_metrics[mode] = load_summary(rp)

    save_table_csv(mode_to_metrics, output_dir)

    for metric_key, metric_label in METRICS:
        mode_values = {mode: vals[metric_key] for mode, vals in mode_to_metrics.items()}
        plot_bar(metric_key, metric_label, mode_values, output_dir)

    # gráfico único comparativo (todas as métricas)
    fig, ax = plt.subplots(figsize=(10.5, 5.2))
    x = range(len(METRICS))
    width = 0.23
    modes = list(mode_to_metrics.keys())
    shifts = [-(width), 0.0, width]

    for idx, mode in enumerate(modes):
        vals = [mode_to_metrics[mode][k] for k, _ in METRICS]
        xpos = [i + shifts[idx] for i in x]
        ax.bar(xpos, vals, width=width, label=mode)

    ax.set_xticks(list(x))
    ax.set_xticklabels([label.replace(" (%)", "") for _, label in METRICS], rotation=15, ha="right")
    ax.set_ylabel("Value (%)")
    ax.set_title("Comparative Metrics by Mode")
    ax.grid(axis="y", linestyle="--", alpha=0.35)
    ax.legend()
    fig.tight_layout()
    fig.savefig(output_dir / "bar_all_metrics.png", dpi=180)
    plt.close(fig)

    print(f"OK: charts and CSV generated in {output_dir}")
    print("Note: a true boxplot requires run-level data (distribution), not only final averages.")


if __name__ == "__main__":
    main()
