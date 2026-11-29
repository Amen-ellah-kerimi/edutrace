#!/usr/bin/env python3
"""Extract Weka cross-validation regression metrics into a tidy CSV."""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

METRICS = {
    "correlation_coefficient": r"Correlation coefficient\s+([-+0-9.eE]+)",
    "mae": r"Mean absolute error\s+([-+0-9.eE]+)",
    "rmse": r"Root mean squared error\s+([-+0-9.eE]+)",
}


def parse_log(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    section = text.split("=== Cross-validation ===", 1)
    if len(section) != 2:
        raise ValueError(f"No cross-validation summary found in {path}")
    cv = section[1].split("=== ", 1)[0]
    row: dict[str, str] = {}
    for key, pattern in METRICS.items():
        match = re.search(pattern, cv)
        if not match:
            raise ValueError(f"Missing {key} in {path}")
        row[key] = match.group(1)
    return row


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--folds", type=int, default=10)
    parser.add_argument("--seed", type=int, default=1)
    args = parser.parse_args()

    rows = []
    for stage in ("early", "intermediate", "late"):
        for classifier in ("LinearRegression", "REPTree", "RandomForest"):
            log = args.input / f"{stage}_{classifier}.txt"
            metrics = parse_log(log)
            rows.append({
                "stage": stage,
                "classifier": classifier,
                **metrics,
                "validation": f"{args.folds}-fold cross-validation",
                "seed": str(args.seed),
            })

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} Weka result rows to {args.output}")


if __name__ == "__main__":
    main()
