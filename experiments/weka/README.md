# Weka regression experiments

## Purpose

These are the required Weka experiments for EduTrace. The target is the numeric final Mathematics grade `G3` (0–20). All reported metrics come from Weka 3.8.7, not from scikit-learn.

## Dataset and prediction stages

- Dataset: UCI Student Performance Mathematics, 395 rows.
- Target: `G3`, numeric.
- Early: exclude `G1` and `G2` (30 predictors).
- Intermediate: include `G1`, exclude `G2` (31 predictors).
- Late: include `G1` and `G2` (32 predictors).

The stage-specific ARFF files are generated with Weka's `Remove` filter. The class attribute is always the final attribute.

## Evaluation protocol

- 10-fold cross-validation repeated with random seeds 1, 7 and 42.
- The same folds are used for all three classifiers within each stage and seed.
- LinearRegression: Weka defaults.
- REPTree: Weka defaults, seed matches the CV seed.
- RandomForest: 100 trees (`-I 100`), automatic feature count (`-K 0`), seed matches the CV seed.
- Metrics: MAE and RMSE (grade points); correlation coefficient is supplementary.
- No hyperparameter tuning has been performed. These are baseline comparisons, not globally optimal configurations.

## Reproducing the evaluation in Weka Explorer

Use Weka 3.8.7 with Java 21. Open the prepared stage-specific ARFF file in Weka Explorer, confirm `G3` is selected as the numeric class attribute, then open **Classify**. Select LinearRegression, REPTree, or RandomForest and apply the options documented above. Choose **10-fold cross-validation** and repeat with seeds 1, 7, and 42 for each of the three prediction stages. Record MAE, RMSE, and correlation for every run.

The repository retains the prepared ARFF inputs, raw Weka output logs, per-seed prediction exports, run metadata, and aggregate result tables. The recorded outputs allow the comparison to be inspected without rerunning the experiments.

## Current results

See [results_aggregated.csv](results_aggregated.csv) for the main comparison, [results_all_seeds.csv](results_all_seeds.csv) for per-seed values, and [result interpretation](results/tables/weka_results_summary.md) for the analysis.

## Interpretation guardrails

- Better results in the late stage are expected because G1 and G2 are strong predictors of G3.
- Late prediction is not an early-warning system: G2 is available only after the second grading period.
- G1/G2 are not inherently leakage when the prediction is explicitly made after those grades become available.
- The dataset is small and comes from two Portuguese secondary schools; it is not representative of all students or Tunisian schools.
- The 38 records with G3 = 0 are retained.
- Do not compare these Weka cross-validation scores directly against the earlier Python 80/20 test scores as if they used the same validation design.
