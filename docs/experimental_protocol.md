# Experimental protocol

## Primary task

Regression of Mathematics final grade `G3` (0–20), using the UCI Student Performance dataset.

## Prediction stages

- **Early:** all non-grade predictors, excluding G1 and G2.
- **Intermediate:** early predictors plus G1.
- **Late:** early predictors plus G1 and G2.

These stages represent different points in the school year. Late-stage performance must not be presented as early-warning performance.

## Required Weka models

1. **LinearRegression:** interpretable linear baseline.
2. **REPTree:** pruned regression tree.
3. **RandomForest:** ensemble of randomized trees.

Weka is the required implementation environment for the three core classifiers. Python results are supporting exploratory references only and must never be presented as Weka results.

## Evaluation design

- Primary comparison: 10-fold cross-validation in Weka.
- Use the same folds within each prediction stage for all three classifiers.
- Record the Weka version, Java version, random seed, class attribute, and classifier options.
- Current baseline seed: 1.
- No hyperparameter tuning is included in the baseline comparison.
- Do not compare these cross-validation results directly with the separate Python 80/20 holdout results.

## Metrics

- **MAE:** average absolute prediction error in grade points; primary metric.
- **RMSE:** penalizes larger errors more strongly.
- **Correlation coefficient:** supplementary measure of association between predicted and actual grades.

## Leakage and preprocessing controls

- Never include G3 as a predictor.
- Exclude G1 and G2 from early prediction.
- Include G1 only in intermediate prediction.
- Include G1 and G2 only in late prediction.
- Any learned preprocessing, feature selection, scaling, PCA or clustering must be fitted on training data only within each validation fold.
- Do not repeatedly inspect evaluation results to choose features or parameters.

## Supporting analysis

K-Means is optional supporting work, not a replacement for the required supervised models. If included, justify the mixed-data representation and fit the clustering process within training folds before using cluster membership as a predictor.

## Experiment record

For every run, record: experiment ID, dataset, prediction stage, feature set, model, parameters, random seed, validation design, MAE, RMSE, correlation coefficient, runtime, and observations/decision.
