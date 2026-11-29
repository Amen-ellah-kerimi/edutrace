# Weka regression results — baseline comparison

## Experimental setup

- Dataset: UCI Student Performance Mathematics, 395 observations.
- Target: numeric final grade `G3` (0–20).
- Weka: 3.8.7.
- Java: OpenJDK 21.0.13.1.
- Validation: 10-fold cross-validation, seed 1.
- Models: LinearRegression (defaults), REPTree (seed 1), RandomForest (100 trees, automatic feature count, seed 1).
- Metrics: MAE and RMSE in grade points; correlation coefficient is supplementary.
- No hyperparameter tuning was performed.

## Results

| Prediction stage | Model | MAE ↓ | RMSE ↓ | Correlation ↑ |
|---|---|---:|---:|---:|
| Early (no G1/G2) | LinearRegression | 3.4633 | 4.4936 | 0.2980 |
| Early (no G1/G2) | REPTree | 3.1350 | 4.1637 | 0.4274 |
| Early (no G1/G2) | RandomForest | **3.1321** | **4.1183** | **0.4416** |
| Intermediate (+ G1) | LinearRegression | 2.0860 | 2.8107 | 0.7910 |
| Intermediate (+ G1) | **REPTree** | **1.8936** | **2.7115** | **0.8113** |
| Intermediate (+ G1) | RandomForest | 2.1822 | 2.9984 | 0.8032 |
| Late (+ G1, G2) | LinearRegression | 1.3059 | **2.0017** | 0.8996 |
| Late (+ G1, G2) | **REPTree** | **1.1809** | 2.1147 | 0.8900 |
| Late (+ G1, G2) | RandomForest | 1.5017 | 2.1908 | **0.8998** |

Machine-readable results: [results.csv](../../experiments/weka/results.csv). Full Weka output is stored in the adjacent per-model text files.

## Interpretation

1. **Prediction timing has a large effect.** Errors fall substantially when G1 and then G2 become available. This is expected because intermediate grades are direct measures of academic progress and strongly associated with G3.
2. **Early prediction is materially harder.** Without G1/G2, the best baseline is RandomForest, with MAE 3.1321 grade points and RMSE 4.1183.
3. **REPTree is strongest on MAE in the intermediate and late scenarios.** It obtains MAE 1.8936 after G1 and 1.1809 after G2.
4. **The late-stage winner depends on the metric.** REPTree has the lowest MAE, while LinearRegression has the lowest RMSE. There is no single model that wins every metric.
5. **The RandomForest does not dominate every scenario.** This is a useful result: more complex ensembles are not automatically better on a small dataset.

## Important interpretation and limitations

- These are baseline cross-validation estimates from one seed, not an untouched external test set and not tuned final models.
- The 10-fold cross-validation seed is 1. The model-specific seeds are also recorded in the run logs.
- The 38 observations with G3 = 0 were retained.
- The Mathematics dataset has only 395 observations and comes from two Portuguese secondary schools.
- The dataset is observational. Predictive associations do not show that a particular family, social or lifestyle factor causes a grade outcome.
- The late scenario is a prediction made after G2 is known; it should not be described as an early-warning model.
- Do not compare these Weka cross-validation values directly against the earlier Python 80/20 holdout values. The validation protocols differ.

## Next experiments

- Repeat cross-validation with additional seeds to assess split sensitivity.
- Inspect fold-level errors and predictions for the G3 = 0 group.
- If time permits, perform a small, controlled hyperparameter comparison without using evaluation folds as an informal test set.
- Prepare presentation figures and a concise discussion of when each prediction stage is practically useful.
