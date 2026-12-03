#!/usr/bin/env python3
"""Parse Weka out-of-fold predictions and generate residual diagnostics."""
from __future__ import annotations
import re
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "experiments" / "weka" / "predictions"
TABLES = ROOT / "reports" / "tables"
FIGURES = ROOT / "reports" / "figures"
CANONICAL = ROOT / "experiments" / "weka" / "results_all_seeds.csv"
SEEDS = (1, 7, 42)
STAGES = ("early", "intermediate", "late")
MODELS = ("LinearRegression", "REPTree", "RandomForest")
ROW = re.compile(r"^\s*(\d+)\s+(\?|[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?)\s+(\?|[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?)\s+(\?|[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?)\s*$")

def parse_log(path: Path, stage: str, model: str, seed: int) -> list[dict]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if "=== Predictions under cross-validation ===" not in text:
        raise ValueError(f"Missing CV prediction table: {path}")
    section = text.split("=== Predictions under cross-validation ===", 1)[1]
    rows = []
    for line in section.splitlines():
        match = ROW.match(line)
        if not match: continue
        index, actual, predicted, error = match.groups()
        a = None if actual == "?" else float(actual)
        p = None if predicted == "?" else float(predicted)
        missing = p is None
        scored = 0.0 if missing else p
        residual = None if a is None else scored - a
        rows.append({"stage": stage, "model": model, "seed": seed,
            "instance_order": int(index), "actual_g3": a, "predicted_g3_raw": p,
            "prediction_missing": missing, "scored_prediction_g3": scored,
            "residual_pred_minus_actual": residual,
            "absolute_error": None if residual is None else abs(residual)})
    if not rows: raise ValueError(f"No prediction rows parsed: {path}")
    return rows

def grade_band(value: float) -> str:
    if value == 0: return "0"
    if value <= 5: return "1-5"
    if value <= 9: return "6-9"
    if value <= 13: return "10-13"
    if value <= 17: return "14-17"
    return "18-20"

def main() -> None:
    rows = []
    for seed in SEEDS:
        for stage in STAGES:
            for model in MODELS:
                rows.extend(parse_log(BASE / f"seed_{seed}" / f"{stage}_{model}.txt", stage, model, seed))
    frame = pd.DataFrame(rows)
    frame["grade_band"] = frame["actual_g3"].apply(lambda x: "missing" if pd.isna(x) else grade_band(float(x)))
    TABLES.mkdir(parents=True, exist_ok=True); FIGURES.mkdir(parents=True, exist_ok=True)
    frame.to_csv(TABLES / "weka_oof_predictions.csv", index=False, float_format="%.6f")
    valid = frame.dropna(subset=["actual_g3", "scored_prediction_g3"]).copy()
    run_rows = []
    for (stage, model, seed), group in valid.groupby(["stage", "model", "seed"]):
        err = group.scored_prediction_g3.to_numpy() - group.actual_g3.to_numpy()
        run_rows.append({"stage": stage, "model": model, "seed": seed, "n_instances": len(group),
            "mae_from_scored_predictions": np.mean(np.abs(err)),
            "rmse_from_scored_predictions": np.sqrt(np.mean(err ** 2)),
            "missing_prediction_rows": int(group.prediction_missing.sum())})
    run_metrics = pd.DataFrame(run_rows)
    run_metrics.to_csv(TABLES / "weka_prediction_diagnostic_metrics.csv", index=False, float_format="%.6f")
    canonical = pd.read_csv(CANONICAL)
    check = run_metrics.merge(canonical, left_on=["stage", "model", "seed"],
                              right_on=["stage", "classifier", "seed"], validate="one_to_one")
    check["mae_difference_vs_weka"] = check.mae_from_scored_predictions - check.mae
    check["rmse_difference_vs_weka"] = check.rmse_from_scored_predictions - check.rmse
    check.to_csv(TABLES / "weka_prediction_metric_crosscheck.csv", index=False, float_format="%.6f")
    band = (valid.groupby(["stage", "model", "grade_band"], observed=False)
            .agg(n=("absolute_error", "size"), mae=("absolute_error", "mean"),
                 median_absolute_error=("absolute_error", "median"),
                 mean_signed_error=("residual_pred_minus_actual", "mean"),
                 missing_prediction_count=("prediction_missing", "sum")).reset_index())
    band.to_csv(TABLES / "weka_error_by_grade_band.csv", index=False, float_format="%.6f")
    missing_summary = (frame.groupby(["stage", "model"])
        .agg(prediction_rows=("prediction_missing", "size"), missing_predictions=("prediction_missing", "sum")).reset_index())
    missing_summary["missing_rate_percent"] = 100 * missing_summary.missing_predictions / missing_summary.prediction_rows
    missing_summary.to_csv(TABLES / "weka_missing_prediction_summary.csv", index=False, float_format="%.4f")
    for stage in STAGES:
        subset = valid[valid.stage == stage]
        fig, ax = plt.subplots(figsize=(7.8, 6.0))
        for model in MODELS:
            group = subset[subset.model == model]
            normal = group[~group.prediction_missing]
            absent = group[group.prediction_missing]
            ax.scatter(normal.actual_g3, normal.scored_prediction_g3, s=18, alpha=0.45, label=model)
            if len(absent):
                ax.scatter(absent.actual_g3, absent.scored_prediction_g3, s=48, marker="x",
                           linewidths=1.4, label=f"{model} missing → 0")
        ax.plot([0, 20], [0, 20], linestyle="--", linewidth=1.2, label="Ideal prediction")
        ax.set(xlim=(-0.5, 20.5), ylim=(-0.5, 20.5), xlabel="Observed final grade G3",
               ylabel="Scored out-of-fold prediction", title=f"Weka 10-fold CV predictions — {stage.capitalize()} stage")
        ax.grid(alpha=0.22); ax.legend(frameon=False, fontsize=8); fig.tight_layout()
        fig.savefig(FIGURES / f"weka_predictions_{stage}.png", dpi=180); plt.close(fig)
        data = [subset.loc[subset.model == model, "residual_pred_minus_actual"].to_numpy() for model in MODELS]
        fig, ax = plt.subplots(figsize=(7.8, 5.2))
        ax.boxplot(data, tick_labels=list(MODELS), showfliers=False)
        ax.axhline(0, linestyle="--", linewidth=1)
        ax.set(ylabel="Residual (scored prediction − observed grade points)",
               title=f"Out-of-fold residuals — {stage.capitalize()} stage")
        ax.grid(axis="y", alpha=0.22); fig.tight_layout()
        fig.savefig(FIGURES / f"weka_residuals_{stage}.png", dpi=180); plt.close(fig)
    pivot = band.pivot_table(index=["stage", "grade_band"], columns="model", values="mae")
    fig, axes = plt.subplots(1, 3, figsize=(15, 5), sharey=True)
    ordered = ["0", "1-5", "6-9", "10-13", "14-17", "18-20"]
    for ax, stage in zip(axes, STAGES):
        if stage in pivot.index.get_level_values(0):
            pivot.loc[stage].reindex(ordered).plot(kind="bar", ax=ax, legend=False)
        ax.set_title(stage.capitalize()); ax.set_xlabel("Observed G3 band")
        ax.tick_params(axis="x", rotation=0); ax.grid(axis="y", alpha=0.2)
    axes[0].set_ylabel("Mean absolute error (grade points)")
    handles, labels = axes[-1].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False)
    fig.suptitle("Weka out-of-fold MAE by observed grade band")
    fig.tight_layout(rect=(0, 0, 1, 0.90)); fig.savefig(FIGURES / "weka_mae_by_grade_band.png", dpi=180); plt.close(fig)
    total_missing = int(frame.prediction_missing.sum())
    check_max = max(check.mae_difference_vs_weka.abs().max(), check.rmse_difference_vs_weka.abs().max())
    note = f"""# Weka out-of-fold prediction diagnostics

Generated from Weka 3.8.7 cross-validation prediction output. These are Weka predictions, not Python reference-model predictions.

- Prediction rows parsed: {len(frame)}
- Scored instances: {len(valid)}
- Rows where Weka printed a missing prediction (?): {total_missing}
- Missing-prediction rate: {100 * total_missing / len(frame):.3f}%
- Expected model-stage-seed runs: 27
- Maximum absolute MAE/RMSE difference against the canonical Weka summaries after scoring missing predictions as 0: {check_max:.6f}

## Important missing-prediction behavior

Some REPTree prediction rows are printed as ?. The diagnostic preserves the original missing flag. For the metric cross-check, those entries are scored as 0.0: this reproduces the MAE and RMSE in the original Weka cross-validation logs to their printed precision. The chart marks these entries with an x and labels them as missing-to-zero. Do not hide or silently drop them.

## Interpretation

Residual = scored prediction minus observed G3. Positive residuals are over-predictions; negative residuals are under-predictions. The ideal prediction line is y=x. Points farther from it have larger absolute errors.

Grade-band comparisons are descriptive and can be unstable in bands with few observations. Predictions are pooled out-of-fold outputs from three repeated CV seeds on the same students, not independent cohorts. Instance order is Weka's evaluation output order, not a student identifier.

## Files

- reports/tables/weka_oof_predictions.csv
- reports/tables/weka_prediction_diagnostic_metrics.csv
- reports/tables/weka_prediction_metric_crosscheck.csv
- reports/tables/weka_error_by_grade_band.csv
- reports/tables/weka_missing_prediction_summary.csv
- reports/figures/weka_predictions_early.png, weka_predictions_intermediate.png, weka_predictions_late.png
- reports/figures/weka_residuals_early.png, weka_residuals_intermediate.png, weka_residuals_late.png
- reports/figures/weka_mae_by_grade_band.png

The missing-to-zero scoring rule is inferred empirically from the Weka output: it matches the canonical logged metrics to printed precision. Preserve raw logs if using a different Weka version.
"""
    (TABLES / "weka_prediction_diagnostics.md").write_text(note, encoding="utf-8")
    print(f"Parsed {len(frame)} rows; {total_missing} missing predictions ({100 * total_missing / len(frame):.3f}%).")
    print(f"Maximum metric cross-check difference: {check_max:.6f}")

if __name__ == "__main__":
    main()
