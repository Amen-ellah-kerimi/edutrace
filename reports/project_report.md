# EduTrace — Student Academic Performance Prediction and Analysis

> Documentation entry point: [`docs/README.md`](../docs/README.md). This report is the consolidated research narrative; the dataset card, model cards, experiment registry, reproducibility guide and responsible-use statement provide the audit details.

**Course:** Introduction to Artificial Intelligence  
**Assigned topic:** Project 4 — Prediction of academic success/failure  
**Dataset:** UCI Student Performance, Mathematics subset  
**Implementation:** Weka 3.8.7; Python for preparation, analysis and reporting  
**Target:** Final Mathematics grade (`G3`, 0–20)

---

## Abstract

EduTrace investigates how well a student's final Mathematics grade can be estimated from school, demographic, family, study, lifestyle and academic-history attributes. The project treats the task as supervised regression and compares LinearRegression, REPTree and RandomForest in Weka. To represent realistic prediction moments, three feature-availability stages are evaluated: before either intermediate grade is known, after G1 is known, and after both G1 and G2 are known. Each stage/model combination is evaluated using 10-fold cross-validation with three random seeds (1, 7 and 42), producing 27 Weka evaluations. REPTree achieves the lowest mean MAE in all three stages, while the best RMSE model varies by stage. Performance improves substantially when intermediate grades become available. The results demonstrate the importance of prediction timing, but they do not establish causal relationships or generalization to other school systems.

## 1. Problem definition

The objective is to estimate `G3`, a numeric final Mathematics grade on a 0–20 scale. Regression was selected instead of pass/fail classification because it retains the full grade information and avoids introducing an arbitrary pass threshold.

For a student represented by feature vector \(x\), the model learns a function \(f\) from historical examples and produces \(\hat{G3}=f(x)\). The prediction error is evaluated against the observed final grade. The system is an analytical prediction prototype, not an automated decision-maker about students.

## 2. Dataset and exploratory analysis

The source is the UCI Student Performance dataset by Cortez and Silva (2008). EduTrace uses `student-mat.csv` only: 395 records and 33 columns (32 candidate predictors plus G3). The audit found no missing cells and no exact duplicate rows. The 38 records with G3 = 0 (9.6%) were retained.

The dataset covers two Portuguese secondary schools. It is relatively small and observational. Several attributes are ordinal-coded (e.g. study time and family relationship quality); their codes are ordered categories, not necessarily equal-interval measurements.

### 2.1 Final grade distribution

![Distribution of final Mathematics grades](figures/g3_distribution.png)

The mean G3 is 10.415, median 11, standard deviation 4.581, and observed range 0–20. The non-trivial zero-grade group is retained rather than silently treated as invalid data.

### 2.2 Full numeric correlation matrix

![Full Pearson correlation matrix](figures/numeric_correlation_matrix.png)

The matrix covers numeric and ordinal-coded fields. Pearson correlation assumes numeric spacing; a parallel Spearman rank-correlation matrix is therefore also saved. Nominal categories are not assigned arbitrary integer codes and are analyzed separately.

### 2.3 Associations with the target

![Numeric and ordinal-coded feature associations](figures/g3_numeric_feature_associations.png)

The strongest numeric associations with G3 are G2 (Pearson r = 0.905; Spearman rho = 0.957) and G1 (r = 0.801; rho = 0.878). Past class failures show a negative association (r = -0.360; rho = -0.361). These associations are descriptive, not causal. The strong G1/G2 relationships are the reason prediction timing must be explicit: those grades are unavailable early in the year.

![Nominal feature associations](figures/g3_categorical_associations.png)

Nominal variables are summarized using eta-squared, the share of observed G3 variance associated with group membership. The largest values are modest (mother's job: 0.037; desire for higher education: 0.033). Small category groups can make such summaries unstable. These values are not model feature importance.

The full matrices and ranked tables are stored under `reports/tables/`. See [exploratory analysis](tables/exploratory_analysis.md) for the methodology and cautions.

## 3. Prediction stages and feature availability

The core experiment isolates the impact of grade-history availability:

| Stage | G1 available? | G2 available? | Predictor count | Interpretation |
|---|---:|---:|---:|---|
| Early | No | No | 30 | Before intermediate grades |
| Intermediate | Yes | No | 31 | After first-period grade |
| Late | Yes | Yes | 32 | After second-period grade |

The only intended difference between stages is whether G1 and G2 are available. G1/G2 are legitimate predictors after the corresponding assessment has occurred; they are excluded from early prediction. Therefore, the late-stage result must never be described as an early-warning result.

## 4. Models and how they learn

### 4.1 LinearRegression

Linear regression learns coefficients for a weighted sum of input attributes. During training, it estimates coefficients that minimize squared prediction error under the model's assumptions. It is a useful interpretable baseline, but its linear form may miss nonlinear relationships and interactions.

### 4.2 REPTree

REPTree learns a sequence of decision rules. At each internal node, it selects a split that reduces prediction error; a leaf predicts a numeric grade for the observations reaching it. Reduced-error pruning removes branches that do not improve validation performance, helping control tree complexity. It can represent nonlinear thresholds and interactions, but a single tree can be sensitive to data changes.

### 4.3 RandomForest

RandomForest learns an ensemble of decision trees using randomized training samples and randomized candidate features. It averages their numeric predictions. Combining trees can reduce variance and capture nonlinear patterns, though the ensemble is less directly interpretable than one tree.

### 4.4 Configurations

- LinearRegression: Weka defaults.
- REPTree: Weka defaults, with its random seed aligned to the evaluation seed.
- RandomForest: 100 trees (`-I 100`), automatic feature count (`-K 0`), seed aligned to the evaluation seed.
- No hyperparameter tuning was performed; these are baseline configurations.

## 5. Experimental protocol

The core comparison was executed in Weka 3.8.7 with OpenJDK 21. Each model was evaluated with 10-fold cross-validation at seeds 1, 7 and 42. Within a stage and seed, the three models use the same fold configuration. This gives 3 stages × 3 models × 3 seeds = 27 evaluations.

The reported values are the mean and sample standard deviation across the three repeated 10-fold evaluations. The three seeds provide a limited sensitivity check against one fold partition; they are not three independent external datasets.

### Metrics

- **MAE:** average absolute grade-point error. Primary metric; lower is better.
- **RMSE:** square root of mean squared error. It penalizes larger errors more heavily; lower is better.
- **Correlation coefficient:** association between predicted and actual grades. Higher is better, but high correlation does not guarantee small prediction errors.

The main Weka results use cross-validation. Earlier Python 80/20 holdout results are retained as historical reference outputs only and must not be compared directly with the Weka CV scores.

## 6. Results

Values are mean ± sample standard deviation across seeds 1, 7 and 42.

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

### 6.1 Error comparison

![MAE by stage and model](figures/weka_mae.png)

![RMSE by stage and model](figures/weka_rmse.png)

REPTree has the lowest MAE at all three stages. For RMSE, RandomForest is best early, REPTree is best intermediate, and LinearRegression is best late. The rankings are metric-dependent; there is no single model that wins every metric and stage.

### 6.2 Correlation comparison

![Prediction correlation by stage and model](figures/weka_correlation.png)

Correlation rises as G1 and G2 become available. It is a supplementary metric: for example, late RandomForest has the highest correlation (0.9010) but not the lowest MAE or RMSE.

### 6.3 Main interpretation

1. Prediction timing is a major factor: error falls sharply from early to intermediate and late stages.
2. Early prediction is substantially harder because the model lacks the previous subject grades.
3. REPTree is the strongest baseline by MAE in this experiment, but metric-dependent trade-offs remain.
4. RandomForest's added complexity does not guarantee superior performance on this small dataset.
5. The largest reported standard deviation is late REPTree RMSE (0.1170), so that estimate varies more across the three seeds than the other aggregate values.

### 6.4 Prediction-level error diagnostics

To support the assignment's request to analyse errors, Weka's out-of-fold predictions were exported for all 27 model-stage-seed runs. This produced 10,665 prediction rows. The diagnostic plots show observed versus predicted grades, residual distributions and MAE by observed-grade band.

A notable implementation detail was found: Weka printed 54 REPTree prediction rows as missing (question mark), equal to 0.506% of all exported predictions. The counts were 1/1,185 early, 8/1,185 intermediate and 45/1,185 late. LinearRegression and RandomForest had no missing prediction rows in these exports. The diagnostic preserves the missing flag and marks these cases in the figures.

For the metric cross-check, the missing prediction entries were assigned a scored value of 0.0. This empirical reconstruction reproduces the canonical Weka MAE/RMSE values across all 27 runs with a maximum absolute difference of 0.000072. The behavior and caveat are documented in [Weka prediction diagnostics](../docs/WEKA_PREDICTION_DIAGNOSTICS.md). It should be rechecked if the Weka version changes.

![Late-stage observed versus predicted grades](figures/weka_predictions_late.png)

![Late-stage residual distributions](figures/weka_residuals_late.png)

![MAE by observed grade band](figures/weka_mae_by_grade_band.png)

Residuals are scored prediction minus observed G3. Positive values indicate over-prediction; negative values indicate under-prediction. Grade-band comparisons are descriptive and can be unstable for small groups. Weka instance order is not a student identifier.

## 7. Learning curves and what has not been measured

The current core protocol measures cross-validation performance on the full 395-row dataset. It does **not** include a controlled training-size learning-curve experiment. A learning curve would repeatedly train the same model on increasing fractions of a training pool and evaluate it on an untouched, fixed validation set. It can reveal whether more training data is likely to help and whether a model appears to be underfitting or overfitting.

No learning-curve values are claimed in this report. They should be added as a separate experiment with a fixed holdout and nested/subsampled training sets, not inferred from the existing 10-fold aggregate metrics. Likewise, the exploratory association tables above are not model-specific feature importance. A validated permutation-importance or ablation experiment would be needed for that claim.

## 8. Limitations and responsible use

- Only 395 Mathematics observations are available.
- The records come from two Portuguese secondary schools; transfer to Tunisia or other curricula is unverified.
- The data is observational; predictive association is not causation.
- Self-reported and coarse-coded attributes may contain measurement error.
- Repeated cross-validation is internal validation, not an external school/year test.
- No hyperparameter optimization was performed.
- Late-stage predictions use G1 and G2 and are not early-warning predictions.
- A prediction should support human review, not label or penalize a student.

## 9. Reproducibility and project structure

From the repository root:

```bash
# Audit and descriptive exploration
.venv/bin/python scripts/audit_dataset.py
.venv/bin/python scripts/visualize_dataset.py
.venv/bin/python scripts/analyze_dataset.py

# Required Weka experiment and all comparison plots
bash scripts/run_weka_repeated_cv.sh

# Automated checks
.venv/bin/python -m unittest discover -s tests -v
```

Key artifacts:

- `data/raw/student-mat.csv` — source data.
- `data/processed/student-mat*.arff` — Weka input files.
- `experiments/weka/results_all_seeds.csv` — all 27 rows.
- `experiments/weka/results_aggregated.csv` — aggregate means and standard deviations.
- `experiments/weka/` — raw logs and run metadata.
- `reports/figures/` — generated plots.
- `reports/tables/` — audit, descriptive statistics, correlation matrices and result tables.
- `docs/` — dataset dictionary, decisions, protocol and presentation handoff.

## 10. Documentation and evidence inventory

- [Dataset card](../docs/dataset_card.md) and [attribute dictionary](../docs/dataset.md).
- [Experimental protocol](../docs/experimental_protocol.md) and [experiment registry](../docs/experiments/README.md).
- [Evaluation report](../docs/evaluation.md) and [model cards](../docs/model_cards/README.md).
- [Reproducibility guide](../docs/reproducibility.md).
- [Responsible-use statement](../docs/responsible_use.md).
- [Architecture and data flow](../docs/architecture.md).

## 11. References

Cortez, P. & Silva, A. (2008). *Using data mining to predict secondary school student performance.* UCI Machine Learning Repository, Student Performance dataset. https://archive.ics.uci.edu/dataset/320/student+performance

Weka 3: https://www.cs.waikato.ac.nz/ml/weka/
