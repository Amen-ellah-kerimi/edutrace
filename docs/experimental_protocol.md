# Experimental protocol

## 1. Objective

Compare three Weka regression algorithms for predicting the final Mathematics grade `G3` (0–20), while explicitly separating three prediction times according to availability of `G1` and `G2`.

## 2. Dataset

- UCI Student Performance Mathematics subset: `data/raw/student-mat.csv`.
- 395 observations, 33 columns: 32 candidate predictors and numeric target G3.
- No missing cells or exact duplicate rows in the audited file.
- All 38 G3=0 observations retained.
- Source population and limitations: [dataset card](dataset_card.md).

## 3. Feature availability

| Stage | Included predictors | Excluded grade columns | Count |
|---|---|---|---:|
| Early | All predictors other than G1/G2 | G1, G2 | 30 |
| Intermediate | Early predictors plus G1 | G2 | 31 |
| Late | Early predictors plus G1 and G2 | None | 32 |

The class attribute G3 is never included among predictors. Stage datasets are derived from the same ARFF input by Weka's unsupervised `Remove` filter, using source positions G1=31, G2=32, G3=33 (1-based Weka attribute indexing).

## 4. Algorithms and options

1. `weka.classifiers.functions.LinearRegression`: Weka defaults.
2. `weka.classifiers.trees.REPTree`: Weka defaults, seed supplied with `-S`.
3. `weka.classifiers.trees.RandomForest`: 100 trees (`-I 100`), automatic feature count (`-K 0`), seed supplied with `-S`.

No hyperparameter tuning is performed. These are baseline configurations, not optimized models. Exact invocation is implemented in `scripts/run_weka_experiments.sh`.

## 5. Validation

- Weka CLI `-x 10` 10-fold cross-validation.
- Weka evaluation seed `-s` values: 1, 7 and 42.
- The same fold seed is applied across the three classifiers within a stage.
- The REPTree and RandomForest internal seeds are set to the corresponding run seed.
- 3 stages × 3 classifiers × 3 seeds = 27 evaluations.
- Report mean and sample standard deviation across the three run-level metric values.

The three repeats are sensitivity checks over random seeds on the same 395 records. They are not independent external replications, confidence intervals, or evidence of population-wide generalization.

## 6. Preprocessing

- The source CSV is converted to ARFF with nominal columns explicitly declared as nominal and numeric/ordinal-coded columns as numeric.
- No missing-value imputation is performed because none was detected in the source file.
- No scaling, normalization, learned feature selection or dimensionality reduction is applied in the core Weka workflow.
- No records are removed based on G3 value.
- Any future learned preprocessing must be fitted inside each training fold to avoid leakage.

## 7. Metrics

- MAE: primary metric, average absolute error in grade points.
- RMSE: secondary metric, more sensitive to large residuals.
- Correlation coefficient: supplementary association between predictions and observed grades; not an error metric.

## 8. Outputs and provenance

- Raw logs: `experiments/weka/` and `experiments/weka/repeated/`.
- Per-seed result tables: `results.csv` in each seed output directory.
- All 27 rows: `experiments/weka/results_all_seeds.csv`.
- Aggregated values: `experiments/weka/results_aggregated.csv`.
- Metadata: `run_metadata.txt` in each run directory.
- Plot generation: `scripts/plot_weka_results.py`.

## 9. Deviations and exclusions

- The earlier Python 80/20 holdout baselines are exploratory and separate; they are not pooled or directly ranked against Weka CV results.
- K-Means, feature-group ablation, learning curves, hyperparameter search, model-specific feature importance and external validation are not part of the completed protocol.
- No pass/fail threshold is imposed; the primary task is numeric regression.

## 10. Reproduction

See [reproducibility.md](reproducibility.md) and [the experiment registry](experiments/README.md).
