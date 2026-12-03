# Evaluation protocol and results interpretation

## Evaluation question

The primary evaluation asks how well the three Weka regression algorithms estimate final Mathematics grade G3 at three distinct points in the school year. It is not a student-risk classification study and does not evaluate an intervention.

## Validation design

- Weka 3.8.7 `Evaluation` cross-validation.
- 10 folds per run.
- Seeds: 1, 7 and 42.
- Three classifiers evaluated for every stage and seed.
- Same seed/fold configuration reused across classifiers within a stage.
- No hyperparameter tuning.
- No external test cohort.

There are 27 model-stage-seed evaluations. The aggregate standard deviation is the sample standard deviation (`n - 1`) of the three run-level cross-validation scores. It describes sensitivity to these three random seeds; it is not a confidence interval and does not measure between-school or between-year uncertainty.

## Metrics

| Metric | Meaning | Direction | Use |
|---|---|---|---|
| MAE | Mean absolute difference between predicted and observed grade | Lower is better | Primary metric; average error in grade points |
| RMSE | Square root of mean squared error | Lower is better | Highlights larger errors more strongly |
| Correlation coefficient | Linear association between predictions and observed grades | Higher is better | Supplementary; not an error metric |

A high correlation does not guarantee low absolute error or calibrated predictions. Do not treat correlation as accuracy percentage.

## Aggregate results

Mean ± sample SD across three seeds:

| Stage | Model | MAE ↓ | RMSE ↓ | Correlation ↑ |
|---|---|---:|---:|---:|
| Early | LinearRegression | 3.4191 ± 0.0383 | 4.4717 ± 0.0198 | 0.3041 ± 0.0056 |
| Early | REPTree | **3.1153 ± 0.0444** | 4.1703 ± 0.0394 | 0.4273 ± 0.0207 |
| Early | RandomForest | 3.1326 ± 0.0019 | **4.1208 ± 0.0130** | **0.4420 ± 0.0064** |
| Intermediate | LinearRegression | 2.0745 ± 0.0194 | 2.8207 ± 0.0088 | 0.7890 ± 0.0018 |
| Intermediate | REPTree | **1.9707 ± 0.0680** | **2.7752 ± 0.0557** | 0.7979 ± 0.0118 |
| Intermediate | RandomForest | 2.1779 ± 0.0369 | 2.9928 ± 0.0112 | **0.8045 ± 0.0022** |
| Late | LinearRegression | 1.2856 ± 0.0187 | **2.0015 ± 0.0032** | 0.8995 ± 0.0003 |
| Late | REPTree | **1.1647 ± 0.0141** | 2.0817 ± 0.1170 | 0.8925 ± 0.0117 |
| Late | RandomForest | 1.4970 ± 0.0109 | 2.1793 ± 0.0123 | **0.9010 ± 0.0011** |

## Findings supported by these experiments

1. REPTree has the lowest mean MAE at all three prediction stages.
2. The lowest RMSE is stage-dependent: RandomForest early, REPTree intermediate, LinearRegression late.
3. RandomForest has the highest mean correlation at each stage, but does not have the lowest MAE/RMSE in every stage.
4. Errors decrease substantially as G1 and G2 become available.
5. The late stage is a later-in-year prediction scenario, not early warning.
6. The three-seed variation is generally modest, with late REPTree RMSE showing the largest reported standard deviation (0.1170).

## Prediction-level error diagnostics

To analyse individual prediction errors, Weka out-of-fold predictions were exported for all 27 model-stage-seed runs. The diagnostic includes observed-vs-predicted plots, residual distributions and MAE by observed-grade band.

- 10,665 prediction rows were parsed.
- 54 REPTree rows were printed with missing predictions (0.506% overall).
- Missing REPTree rows: early 1/1,185; intermediate 8/1,185; late 45/1,185.
- LinearRegression and RandomForest had no missing prediction rows.
- The raw missing flag is preserved. For the numerical cross-check, those predictions were scored as 0.0; the recomputed MAE/RMSE matched the canonical Weka logs across all 27 runs with maximum absolute difference 0.000072.

This zero-scoring behavior is an empirical reconstruction from the exported Weka outputs and canonical metrics, not a general claim about every Weka version. The missing cases are marked in the prediction plots. See [prediction diagnostic method](WEKA_PREDICTION_DIAGNOSTICS.md) and [generated diagnostic tables](../reports/tables/weka_prediction_diagnostics.md).

## What these results do not establish

- They do not prove one model is universally best.
- They do not show that demographic or lifestyle attributes cause grades.
- They do not show performance on unseen schools, countries, subjects or future cohorts.
- They do not establish calibrated individual-level uncertainty.
- They do not establish a learning curve, feature importance, subgroup fairness, or benefit from K-Means.
- They do not provide a direct comparison with the Python 80/20 reference results because the validation protocols and model implementations differ.

## Supporting figures

- `reports/figures/weka_mae.png`
- `reports/figures/weka_rmse.png`
- `reports/figures/weka_correlation.png`
- `reports/figures/g3_distribution.png`
- `reports/figures/numeric_correlation_matrix.png`
- `reports/figures/g3_numeric_feature_associations.png`
- `reports/figures/g3_categorical_associations.png`

## Source of truth

`experiments/weka/results_all_seeds.csv` contains all 27 per-seed rows. `experiments/weka/results_aggregated.csv` contains the derived aggregate values. Raw Weka logs are retained beside those files and under `experiments/weka/repeated/`.
