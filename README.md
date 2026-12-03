# EduTrace

**Student Academic Performance Prediction and Analysis**

EduTrace compares three Weka regression models for estimating the final Mathematics grade (`G3`, 0–20) using the UCI Student Performance Mathematics subset. It evaluates three prediction moments according to whether `G1` and `G2` are available.

> Research prototype only. This is an offline academic experiment, not a student assessment or decision system.

## Start here

- [`report.md`](report.md) — complete A-to-Z project record and source of truth.
- [`presentation/`](presentation/) — eight Markdown preparation notes, one for each required presentation section. These explain the project and answer the assignment questions; **they are not slides**.

## Dataset exploration

The report and preparation notes include the target distribution, student cohort profile, categorical composition, full numeric correlation matrix, numeric/ordinal associations, and nominal-feature eta-squared analysis. See `figures/` for the source graphs.

## Results at a glance

395 records · 33 columns · 3 models · 3 prediction stages · 3 seeds · 27 Weka evaluations.

| Stage | Lowest MAE | MAE | Lowest RMSE | RMSE |
|---|---|---:|---|---:|
| Early | REPTree | 3.1153 | RandomForest | 4.1208 |
| Intermediate | REPTree | 1.9707 | REPTree | 2.7752 |
| Late | REPTree | 1.1647 | LinearRegression | 2.0015 |

Means across seeds 1, 7, and 42. REPTree has the lowest mean MAE at every stage; the RMSE winner varies. Performance improves when G1/G2 become available, so the late-stage result is not an early-warning result. Full interpretation and diagnostics are in `report.md`.

## Repository layout

- `data/raw/` — source dataset files.
- `data/processed/` — prepared ARFF data.
- `experiments/weka/` — Weka inputs, raw logs, predictions, and run outputs.
- `experiments/weka/results/tables/` — audit, descriptive, aggregate diagnostic tables.
- `figures/` — generated exploratory and model-diagnostic figures.
- `presentation/` — eight section-by-section Markdown briefing notes.
- `tests/` — automated integrity checks.

## Reproducing the Weka evaluation

Use Weka 3.8.7 with Java 21. Open each prepared stage-specific ARFF file in Weka Explorer, confirm `G3` is the class attribute, then use the **Classify** panel to run LinearRegression, REPTree, and RandomForest with the options documented in `report.md`. Select **10-fold cross-validation** and repeat with seeds 1, 7, and 42. The saved experiment records and aggregate tables are under `experiments/weka/`.

The repository includes the prepared datasets, Weka experiment records, diagnostic tables, figures, and integrity tests.

## Source

Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T.

Cortez, P., & Silva, A. M. G. (2008). *Using data mining to predict secondary school student performance.* Proceedings of the 5th Annual Future Business Technology Conference.
