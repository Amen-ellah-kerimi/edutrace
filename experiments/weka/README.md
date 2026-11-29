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

## Run

On Ubuntu/WSL, bootstrap the portable Weka 3.8.7 distribution and numerical dependencies:

```bash
bash scripts/bootstrap_weka_ubuntu.sh
bash scripts/run_weka_repeated_cv.sh
```

The single-seed runner is also available:

```bash
bash scripts/run_weka_experiments.sh
```

If Weka is installed elsewhere, set `WEKA_JAR` and `WEKA_DEPS` before running the scripts.

The repeated runner creates:
- `results.csv`: seed 1 results.
- `repeated/seed_7/` and `repeated/seed_42/`: raw logs and stage ARFF files.
- `results_all_seeds.csv`: all 27 experiment rows.
- `results_aggregated.csv`: mean and sample standard deviation for each stage/model.
- `run_metadata.txt`: software versions, seed, folds and classifier settings.
- Raw Weka output text files for each model/stage/seed.

## Current results

See [results_aggregated.csv](results_aggregated.csv) for the main comparison, [results_all_seeds.csv](results_all_seeds.csv) for per-seed values, and [result interpretation](../../reports/tables/weka_results_summary.md) for the analysis.

## Interpretation guardrails

- Better results in the late stage are expected because G1 and G2 are strong predictors of G3.
- Late prediction is not an early-warning system: G2 is available only after the second grading period.
- G1/G2 are not inherently leakage when the prediction is explicitly made after those grades become available.
- The dataset is small and comes from two Portuguese secondary schools; it is not representative of all students or Tunisian schools.
- The 38 records with G3 = 0 are retained.
- Do not compare these Weka cross-validation scores directly against the earlier Python 80/20 test scores as if they used the same validation design.
