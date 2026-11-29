#!/usr/bin/env python3
"""Plot mean Weka CV errors across repeated random seeds."""
from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "experiments" / "weka" / "results_aggregated.csv"
OUT = ROOT / "reports" / "figures"
STAGES = ["early", "intermediate", "late"]
MODELS = ["LinearRegression", "REPTree", "RandomForest"]


def load_results() -> dict[tuple[str, str], dict[str, float]]:
    with RESULTS.open(newline="", encoding="utf-8") as handle:
        return {
            (row["stage"], row["classifier"]): {
                "mae": float(row["mae_mean"]),
                "mae_std": float(row["mae_std"]),
                "rmse": float(row["rmse_mean"]),
                "rmse_std": float(row["rmse_std"]),
                "correlation": float(row["correlation_coefficient_mean"]),
                "correlation_std": float(row["correlation_coefficient_std"]),
            }
            for row in csv.DictReader(handle)
        }


def make_plot(results: dict[tuple[str, str], dict[str, float]], metric: str) -> None:
    fig, ax = plt.subplots(figsize=(9, 5.2))
    x = list(range(len(STAGES)))
    width = 0.24
    for index, model in enumerate(MODELS):
        values = [results[(stage, model)][metric] for stage in STAGES]
        errors = [results[(stage, model)][f"{metric}_std"] for stage in STAGES]
        positions = [value + (index - 1) * width for value in x]
        bars = ax.bar(positions, values, width, yerr=errors, capsize=3, label=model)
        ax.bar_label(bars, fmt="%.2f", padding=3, fontsize=8)
    ax.set_xticks(x, ["Early\n(no G1/G2)", "Intermediate\n(+ G1)", "Late\n(+ G1, G2)"])
    ax.set_ylabel("Prediction error (grade points)")
    ax.set_title(f"Weka 3.8.7 — mean {metric.upper()} across 3 seeds")
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(frameon=False)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"weka_{metric}.png", dpi=180)
    plt.close(fig)


def main() -> None:
    results = load_results()
    make_plot(results, "mae")
    make_plot(results, "rmse")

    fig, ax = plt.subplots(figsize=(9, 5.2))
    x = list(range(len(STAGES)))
    width = 0.24
    for index, model in enumerate(MODELS):
        values = [results[(stage, model)]["correlation"] for stage in STAGES]
        errors = [results[(stage, model)]["correlation_std"] for stage in STAGES]
        positions = [value + (index - 1) * width for value in x]
        bars = ax.bar(positions, values, width, yerr=errors, capsize=3, label=model)
        ax.bar_label(bars, fmt="%.3f", padding=3, fontsize=8)
    ax.set_xticks(x, ["Early\n(no G1/G2)", "Intermediate\n(+ G1)", "Late\n(+ G1, G2)"])
    ax.set_ylabel("Correlation between predicted and actual grades")
    ax.set_ylim(0, 1.05)
    ax.set_title("Weka 3.8.7 — mean correlation across 3 seeds")
    ax.grid(axis="y", alpha=0.25)
    ax.set_axisbelow(True)
    ax.legend(frameon=False)
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "weka_correlation.png", dpi=180)
    plt.close(fig)
    print(f"Saved repeated-CV Weka comparison charts to {OUT}")


if __name__ == "__main__":
    main()
