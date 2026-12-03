# Weka prediction-level diagnostics

## Why this analysis was added

The original experiment tables report aggregate MAE, RMSE and correlation for each model/stage/seed. The assignment also asks the team to analyse errors, not merely list summary metrics. Weka can export out-of-fold predictions during cross-validation, so this analysis adds instance-level diagnostic evidence.

## How it was generated

Run from the repository root:

```bash
bash scripts/run_weka_prediction_diagnostics.sh
```

The script uses the same Weka 3.8.7 installation, ARFF stage files, model configurations, 10 folds and seeds (1, 7, 42) as the primary experiment. It adds Weka's -p 0 prediction-output option and writes the prediction logs under experiments/weka/predictions/seed_N/.

The Python analysis script parses the Weka prediction tables, preserves the actual/predicted values and missing-prediction flag, calculates residuals, and generates tables and plots. It does not train scikit-learn models.

## Main discovery: missing REPTree outputs

Across 27 prediction exports:
- 10,665 prediction rows were parsed (27 × 395).
- 54 rows (0.506%) were printed by Weka with a missing prediction marker (?).
- All 54 occurred in REPTree outputs.
- Early REPTree: 1 / 1,185 (0.084%).
- Intermediate REPTree: 8 / 1,185 (0.675%).
- Late REPTree: 45 / 1,185 (3.798%).
- LinearRegression and RandomForest had no missing prediction rows in these exports.

This is worth mentioning in the critical-analysis section. It does not invalidate the canonical Weka experiment, but it is a behavior that should not be hidden.

## How the missing rows were handled in the diagnostics

The raw exported prediction remains missing in the CSV and is explicitly flagged. For a numerical metric cross-check, the missing prediction entries were assigned a scored value of 0.0. This was an empirical reconstruction of the behavior represented by the original Weka metric summaries: across all 27 runs, the recomputed MAE and RMSE matched the canonical Weka run-level values with a maximum absolute difference of 0.000072.

This agreement is strong evidence that the zero fallback reproduces the scoring reflected in the original Weka logs. It is still described as an empirical cross-check rather than an undocumented claim about Weka internals. The plots mark those cases with an x and label them as missing-to-zero. If a different Weka version is used, rerun the cross-check rather than assuming identical behavior.

## Residual interpretation

Residual = scored prediction − observed G3:
- Positive residual: over-prediction.
- Negative residual: under-prediction.
- Zero residual: exact prediction.

The observed-vs-predicted plot includes the ideal y=x diagonal. Points farther from the diagonal have larger absolute errors. Grade-band MAE provides an additional view of where errors concentrate, but groups with small sample sizes must be interpreted cautiously.

The exported instance order is Weka's cross-validation output order. It is not a student ID and must not be used to identify or join individual students across separate runs.

## Generated evidence

Tables:
- reports/tables/weka_oof_predictions.csv
- reports/tables/weka_prediction_diagnostic_metrics.csv
- reports/tables/weka_prediction_metric_crosscheck.csv
- reports/tables/weka_error_by_grade_band.csv
- reports/tables/weka_missing_prediction_summary.csv
- reports/tables/weka_prediction_diagnostics.md

Figures:
- reports/figures/weka_predictions_early.png
- reports/figures/weka_predictions_intermediate.png
- reports/figures/weka_predictions_late.png
- reports/figures/weka_residuals_early.png
- reports/figures/weka_residuals_intermediate.png
- reports/figures/weka_residuals_late.png
- reports/figures/weka_mae_by_grade_band.png

## Recommended use in the presentation

Use the late-stage observed-vs-predicted plot on slide 7 if it remains readable at presentation size. Mention the 54 missing REPTree output rows and the 3.80% late-stage rate in the limitations/diagnostics discussion. Do not spend long describing the parser. The key point is transparent error analysis and reproducible evidence.

For the core performance comparison, continue using the canonical values in experiments/weka/results_aggregated.csv and reports/tables/weka_results_summary.md. The prediction export is diagnostic evidence that has been cross-checked against those results.
