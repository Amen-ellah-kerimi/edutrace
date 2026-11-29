#!/usr/bin/env python3
"""Run first Python reference baselines across prediction stages.

The DecisionTreeRegressor is a tree-family reference only; it is NOT Weka REPTree.
The course-required Weka runs must be performed separately and reported as such.
"""
from pathlib import Path
import time
import pandas as pd
import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.model_selection import train_test_split, KFold, cross_validate
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw" / "student-mat.csv"
OUT = ROOT / "reports" / "tables"
OUT.mkdir(parents=True, exist_ok=True)
TARGET = "G3"
SEED = 42

CATEGORICAL = [
    "school", "sex", "address", "famsize", "Pstatus", "Mjob", "Fjob",
    "reason", "guardian", "schoolsup", "famsup", "paid", "activities",
    "nursery", "higher", "internet", "romantic",
]

def build_pipeline(frame: pd.DataFrame, estimator) -> Pipeline:
    categorical = [c for c in CATEGORICAL if c in frame.columns]
    numeric = [c for c in frame.columns if c not in categorical and c != TARGET]
    prep = ColumnTransformer(
        transformers=[
            ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical),
            ("numeric", "passthrough", numeric),
        ],
        remainder="drop",
    )
    return Pipeline([("preprocess", prep), ("model", estimator)])

def main() -> None:
    df = pd.read_csv(DATA, sep=";")
    X_all = df.drop(columns=[TARGET])
    y = df[TARGET]

    # One fixed holdout is shared by all stages and models.
    X_train_all, X_test_all, y_train, y_test = train_test_split(
        X_all, y, test_size=0.20, random_state=SEED
    )
    cv = KFold(n_splits=5, shuffle=True, random_state=SEED)

    model_factories = {
        "LinearRegression": lambda: LinearRegression(),
        "DecisionTree_proxy_not_REPTree": lambda: DecisionTreeRegressor(random_state=SEED),
        "RandomForest_100": lambda: RandomForestRegressor(
            n_estimators=100, random_state=SEED, n_jobs=-1
        ),
    }
    stages = {
        "early": lambda x: x.drop(columns=["G1", "G2"]),
        "intermediate": lambda x: x.drop(columns=["G2"]),
        "late": lambda x: x.copy(),
    }

    rows = []
    for stage, transform in stages.items():
        X_train = transform(X_train_all.copy())
        X_test = transform(X_test_all.copy())
        for model_name, factory in model_factories.items():
            estimator = build_pipeline(X_train, factory())
            started = time.perf_counter()
            cv_result = cross_validate(
                estimator, X_train, y_train, cv=cv,
                scoring={
                    "mae": "neg_mean_absolute_error",
                    "rmse": "neg_root_mean_squared_error",
                    "r2": "r2",
                },
                n_jobs=1,
                return_train_score=False,
            )
            cv_seconds = time.perf_counter() - started
            estimator.fit(X_train, y_train)
            prediction = estimator.predict(X_test)
            rows.append({
                "stage": stage,
                "model": model_name,
                "raw_feature_columns": X_train.shape[1],
                "cv_mae_mean": -cv_result["test_mae"].mean(),
                "cv_mae_std": cv_result["test_mae"].std(ddof=1),
                "cv_rmse_mean": -cv_result["test_rmse"].mean(),
                "cv_rmse_std": cv_result["test_rmse"].std(ddof=1),
                "cv_r2_mean": cv_result["test_r2"].mean(),
                "cv_r2_std": cv_result["test_r2"].std(ddof=1),
                "test_mae": mean_absolute_error(y_test, prediction),
                "test_rmse": np.sqrt(mean_squared_error(y_test, prediction)),
                "test_r2": r2_score(y_test, prediction),
                "cv_runtime_seconds": round(cv_seconds, 3),
                "seed": SEED,
                "train_rows": len(X_train),
                "test_rows": len(X_test),
            })
            print(f"{stage:12s} | {model_name:34s} | "
                  f"CV MAE={rows[-1]['cv_mae_mean']:.3f} | "
                  f"Test MAE={rows[-1]['test_mae']:.3f} | "
                  f"Test RMSE={rows[-1]['test_rmse']:.3f}")

    result = pd.DataFrame(rows)
    result.to_csv(OUT / "python_reference_baselines.csv", index=False)
    print(f"\nSaved {len(result)} configurations to {OUT / 'python_reference_baselines.csv'}")
    print("\nIMPORTANT: DecisionTree proxy is not Weka REPTree. These are exploratory Python references.")

if __name__ == "__main__":
    main()
