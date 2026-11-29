# Experimental protocol

## Primary task

Regression of Mathematics final grade `G3` (0–20), using the UCI Student Performance dataset.

## Prediction stages

- **Early:** all non-grade predictors, excluding G1 and G2 (30 predictors).
- **Intermediate:** early predictors plus G1 (31 predictors).
- **Late:** early predictors plus G1 and G2 (32 predictors).

These stages represent different points in the school year. Late-stage performance must not be presented as early-warning performance.

## Required Weka models

1. **LinearRegression:** interpretable linear baseline.
2. **REPTree:** pruned regression tree.
3. **RandomForest:** ensemble of randomized trees.

Weka is the required implementation environment for the three core models. Python is used for preparation, result aggregation, plots and automated checks; all reported core model metrics are from Weka.

## Evaluation design

- 10-fold cross-validation repeated with random seeds 1, 7 and 42.
- Within each stage and seed, all three models use the same fold configuration.
- Report aggregate MAE, RMSE and correlation as mean ± sample standard deviation across the three runs.
- Record Weka version, Java version, random seed, class attribute and classifier options.
- No hyperparameter tuning is included in this baseline comparison.
- Do not compare these Weka cross-validation results directly with the separate Python 80/20 holdout results.

## Metrics

- **MAE:** average absolute prediction error in grade points; primary metric.
- **RMSE:** penalizes larger errors more strongly.
- **Correlation coefficient:** supplementary measure of association between predicted and actual grades; not an error metric.

## Leakage and preprocessing controls

- Never include G3 as a predictor.
- Exclude G1 and G2 from early prediction.
- Include G1 only in intermediate prediction.
- Include G1 and G2 only in late prediction.
- Any learned preprocessing, feature selection, scaling, PCA or clustering must be fitted on training data only within each validation fold.
- Do not repeatedly inspect evaluation results to choose features or parameters.

## Supporting analysis

K-Means is optional supporting work, not a replacement for the required supervised models. It is not part of the completed core results and should not be presented as completed work.

## Experiment record

For every run, record: dataset, prediction stage, feature set, model, parameters, random seed, validation design, MAE, RMSE, correlation coefficient, runtime, and observations/decision. See `experiments/weka/run_metadata.txt`, per-seed raw logs and the aggregated CSV for the completed runs.
