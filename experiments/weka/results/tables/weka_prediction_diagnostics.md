# Weka out-of-fold prediction diagnostics

Generated from Weka 3.8.7 cross-validation prediction output. These are Weka predictions, not Python reference-model predictions.

- Prediction rows parsed: 10665
- Scored instances: 10665
- Rows where Weka printed a missing prediction (?): 54
- Missing-prediction rate: 0.506%
- Expected model-stage-seed runs: 27
- Maximum absolute MAE/RMSE difference against the canonical Weka summaries after scoring missing predictions as 0: 0.000072

## Important missing-prediction behavior

Some REPTree prediction rows are printed as ?. The diagnostic preserves the original missing flag. For the metric cross-check, those entries are scored as 0.0: this reproduces the MAE and RMSE in the original Weka cross-validation logs to their printed precision. The chart marks these entries with an x and labels them as missing-to-zero. Do not hide or silently drop them.

## Interpretation

Residual = scored prediction minus observed G3. Positive residuals are over-predictions; negative residuals are under-predictions. The ideal prediction line is y=x. Points farther from it have larger absolute errors.

Grade-band comparisons are descriptive and can be unstable in bands with few observations. Predictions are pooled out-of-fold outputs from three repeated CV seeds on the same students, not independent cohorts. Instance order is Weka's evaluation output order, not a student identifier.

## Files

- experiments/weka/results/tables/weka_oof_predictions.csv
- experiments/weka/results/tables/weka_prediction_diagnostic_metrics.csv
- experiments/weka/results/tables/weka_prediction_metric_crosscheck.csv
- experiments/weka/results/tables/weka_error_by_grade_band.csv
- experiments/weka/results/tables/weka_missing_prediction_summary.csv
- figures/weka_predictions_early.png, weka_predictions_intermediate.png, weka_predictions_late.png
- figures/weka_residuals_early.png, weka_residuals_intermediate.png, weka_residuals_late.png
- figures/weka_mae_by_grade_band.png

The missing-to-zero scoring rule is inferred empirically from the Weka output: it matches the canonical logged metrics to printed precision. Preserve raw logs if using a different Weka version.
