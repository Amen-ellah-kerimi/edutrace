# Experiment registry

This registry separates the completed primary experiment from exploratory baselines and unexecuted ideas.

## Completed primary experiment

| ID | Question | Dataset | Models | Validation | Status | Evidence |
|---|---|---|---|---|---|---|
| WKA-001 | How does prediction timing affect G3 regression performance, and how do three Weka model families compare? | Mathematics, 395 rows | LinearRegression, REPTree, RandomForest | 10-fold CV, seeds 1/7/42 | Completed | `experiments/weka/`, `reports/tables/weka_results_summary.md` |

Design: 3 stages × 3 classifiers × 3 seeds = 27 Weka evaluations. Reported metrics are the mean and sample standard deviation of each run-level CV metric across the three seeds.

## Exploratory / supporting analysis

| ID | Analysis | Status | Interpretation boundary |
|---|---|---|---|
| EDA-001 | Dataset audit and descriptive statistics | Completed | Data quality and distribution description only |
| EDA-002 | Pearson/Spearman matrices and G3 associations | Completed | Full-data descriptive associations, not causal effects or model importance |
| PY-001 | Python reference regressors with one fixed 80/20 split | Completed, exploratory | Separate validation design and different tree implementation; never merge with Weka result ranking |

## Planned, not executed

| ID | Proposed experiment | What it would answer | Minimum methodological requirement |
|---|---|---|---|
| FUT-001 | Training-size learning curves | Whether more training data may improve generalization; possible bias/variance signals | Fixed validation data; train on increasing subsets of training data; repeat subsampling; plot train and validation error |
| FUT-002 | Feature-group ablation | Which predefined groups add predictive value | Compare nested feature sets using identical folds and seeds; define groups before looking at outcome |
| FUT-003 | Model-specific feature importance | Which inputs affect each fitted model's predictions | Fold-safe permutation importance or carefully defined ablation; report variability and limitations |
| FUT-004 | Hyperparameter search | Whether tuned settings improve performance | Nested CV or a separate validation strategy; do not tune on the final evaluation folds |
| FUT-005 | K-Means profiles | Whether unsupervised profiles add descriptive value | Scale/encode appropriately; fit within training folds; choose K transparently; assess stability; do not claim predictive benefit without a downstream test |
| FUT-006 | External validation | Whether results transfer to another cohort, school, subject or year | Independent data with compatible definitions and a predeclared evaluation protocol |
| FUT-007 | Error subgroup analysis | Whether error differs across grade ranges or groups | Report subgroup sizes and uncertainty; avoid unsupported fairness claims from tiny groups |

## Experiment naming and required metadata

Use a stable ID and record:

- Research question and hypothesis.
- Dataset file, checksum, row count and target.
- Prediction stage and exact feature list.
- Preprocessing and its fit scope.
- Model class, library/version and complete options.
- Validation design, folds, random seeds and grouping constraints.
- Primary and secondary metrics.
- Raw logs, predictions if available, aggregate tables and figures.
- Limitations, deviations from protocol and decision made.

A planned experiment is not a result. Update this registry only after artifacts and checks exist.
