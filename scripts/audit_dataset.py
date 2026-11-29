#!/usr/bin/env python3
"""Generate a first-pass, reproducible audit of the Mathematics dataset."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "raw" / "student-mat.csv"
OUT = ROOT / "reports" / "tables"
OUT.mkdir(parents=True, exist_ok=True)

def main() -> None:
    if not SOURCE.exists():
        raise SystemExit("Dataset missing. Run: python scripts/download_data.py")
    df = pd.read_csv(SOURCE, sep=";")
    numeric = df.select_dtypes(include="number")
    report = {
        "source_file": str(SOURCE.relative_to(ROOT)),
        "shape": {"rows": int(df.shape[0]), "columns": int(df.shape[1])},
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": int(df.isna().sum().sum()),
        "missing_by_column": {k: int(v) for k, v in df.isna().sum().items() if v},
        "dtypes": {k: str(v) for k, v in df.dtypes.items()},
        "categorical_cardinality": {
            c: int(df[c].nunique(dropna=False))
            for c in df.columns if not pd.api.types.is_numeric_dtype(df[c])
        },
        "numeric_describe": numeric.describe().round(3).to_dict(),
        "target_G3_counts": {
            str(k): int(v) for k, v in df["G3"].value_counts().sort_index().items()
        },
        "grade_correlations": numeric[["G1", "G2", "G3"]].corr().round(4).to_dict(),
    }
    path = OUT / "dataset_audit.json"
    path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    df.describe(include="all").transpose().to_csv(OUT / "descriptive_statistics.csv")
    print(f"Dataset shape: {df.shape}")
    print(f"Duplicate rows: {report['duplicate_rows']}")
    print(f"Missing cells: {report['missing_cells']}")
    print(f"G3 mean: {df['G3'].mean():.3f}; std: {df['G3'].std():.3f}")
    print(f"Audit written to: {path}")

if __name__ == "__main__":
    main()
