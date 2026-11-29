#!/usr/bin/env python3
"""Aggregate repeated Weka 10-fold CV runs across random seeds."""
from __future__ import annotations

import csv
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "experiments" / "weka"
SOURCES = [
    BASE / "results.csv",
    BASE / "repeated" / "seed_7" / "results.csv",
    BASE / "repeated" / "seed_42" / "results.csv",
]
METRICS = ("mae", "rmse", "correlation_coefficient")


def main() -> None:
    all_rows: list[dict[str, str]] = []
    for source in SOURCES:
        with source.open(newline="", encoding="utf-8") as handle:
            all_rows.extend(csv.DictReader(handle))

    if len(all_rows) != 27:
        raise ValueError(f"Expected 27 rows across 3 seeds, found {len(all_rows)}")

    with (BASE / "results_all_seeds.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(all_rows[0]))
        writer.writeheader()
        writer.writerows(all_rows)

    grouped: dict[tuple[str, str], list[dict[str, str]]] = {}
    for row in all_rows:
        grouped.setdefault((row["stage"], row["classifier"]), []).append(row)

    aggregated = []
    for (stage, classifier), rows in sorted(grouped.items()):
        record = {"stage": stage, "classifier": classifier, "runs": str(len(rows))}
        for metric in METRICS:
            values = [float(row[metric]) for row in rows]
            record[f"{metric}_mean"] = f"{statistics.mean(values):.4f}"
            record[f"{metric}_std"] = f"{statistics.stdev(values):.4f}"
        aggregated.append(record)

    fields = ["stage", "classifier", "runs"]
    for metric in METRICS:
        fields.extend([f"{metric}_mean", f"{metric}_std"])
    with (BASE / "results_aggregated.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(aggregated)

    print(f"Aggregated {len(all_rows)} experiment results from seeds 1, 7, 42.")
    print(f"Wrote {BASE / 'results_aggregated.csv'}")


if __name__ == "__main__":
    main()
