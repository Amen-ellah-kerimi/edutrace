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

- Weka Evaluation, 10-fold cross-validation.
- Cross-validation random seed: 1.
- All three classifiers use the same dataset folds within each prediction stage.
- LinearRegression: Weka defaults.
- REPTree: Weka defaults, seed 1.
- RandomForest: 100 trees (`-I 100`), automatic feature count (`-K 0`), seed 1.
- Metrics: MAE and RMSE (grade points); correlation coefficient is supplementary.

No hyperparameter tuning has been performed. These are baseline comparisons, not a claim that the reported configurations are globally optimal.

## Run

On Ubuntu/WSL, bootstrap the portable Weka 3.8.7 distribution and numerical dependencies:

```bash
bash scripts/bootstrap_weka_ubuntu.sh
bash scripts/run_weka_experiments.sh
```

If Weka is installed elsewhere, set `WEKA_JAR` and `WEKA_DEPS`:

```bash
WEKA_JAR=/path/to/weka.jar WEKA_DEPS=/path/to/dependency-jars bash scripts/run_weka_experiments.sh
```

The run creates the stage ARFF files, one raw Weka output log per stage/model, `run_metadata.txt`, and `results.csv`.

## Current results

See [results.csv](results.csv) for the machine-readable table and the per-model text files for full Weka output. The summary is generated from the cross-validation section only; training-set errors are not used for model comparison.

## Interpretation guardrails

- Better results in the late stage are expected because G1 and G2 are strong predictors of G3.
- Late prediction is not an early-warning system: G2 is available only after the second grading period.
- G1/G2 are not inherently leakage when the prediction is explicitly made after those grades become available.
- The dataset is small and comes from two Portuguese secondary schools; it is not representative of all students or Tunisian schools.
- The 38 records with G3 = 0 are retained.
- Do not compare these Weka 10-fold CV scores numerically against the earlier Python 80/20 test scores as if they used the same validation design.
