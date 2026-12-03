# EduTrace — complete step-by-step technical methodology

This document records the full workflow from the original question to the final evaluation. It is intended as the detailed technical companion to the eight-slide oral presentation.

## 1. Problem definition and scope

### 1.1 Research question

Can the final Mathematics grade of a secondary-school student (G3, on a 0–20 scale) be estimated from information available about that student at a defined point during the school year?

This is a supervised-learning problem: each training example contains input attributes and a known numeric outcome. The learned model estimates the outcome for a new feature vector.

### 1.2 Why regression was selected

Project 4 explicitly permits either classification or regression. EduTrace predicts G3 as a numeric value rather than converting it into pass/fail classes.

Reasons:
- G3 is already numeric and ordered on a 0–20 scale.
- Regression preserves the distance between grades. Predicting 9 instead of 10 is a smaller error than predicting 2 instead of 10.
- Classification would require defining a pass threshold and would discard within-class grade differences.
- The assignment explicitly recommends REPTree, RandomForest and LinearRegression for regression.

The model output is an estimate, not a guaranteed grade and not a decision about a student's future.

### 1.3 Prediction time is part of the problem

G1 and G2 are first- and second-period grades. They are powerful predictors of G3, but they are not known at the beginning of the year. To avoid making an unrealistic early-prediction claim, we evaluate three separate feature-availability scenarios:

| Scenario | G1 available? | G2 available? | Predictors | Realistic interpretation |
|---|---:|---:|---:|---|
| Early | No | No | 30 | Before either intermediate grade exists |
| Intermediate | Yes | No | 31 | After G1 is recorded |
| Late | Yes | Yes | 32 | After both G1 and G2 are recorded |

G3 is the target in all three scenarios and is never used as an input. Including G1/G2 is not automatically leakage: it is valid only when the stated prediction date occurs after those grades are known. It would be leakage or an invalid claim if a late-stage model were presented as an early-year warning system.

## 2. Dataset acquisition and provenance

### 2.1 Source

- Dataset: Student Performance, UCI Machine Learning Repository, dataset 320.
- Original study: Cortez and Silva (2008).
- Selected file: student-mat.csv (Mathematics only).
- Source URL: https://archive.ics.uci.edu/dataset/320/student+performance
- DOI: https://doi.org/10.24432/C5TG7T
- The archive also contains Portuguese-subject records; they are not merged into this experiment.

The source describes students from two Portuguese secondary schools. It is not a representative sample of Tunisian students or all secondary-school systems.

### 2.2 Download / source file

The reproducible downloader is scripts/download_data.py. It fetches the official UCI archive and extracts the CSVs when the Mathematics CSV is absent. It deliberately does not overwrite an existing student-mat.csv.

Command:

```bash
python3 scripts/download_data.py
```

The checked-in working dataset is data/raw/student-mat.csv. Keep the original source file unchanged; derived data belongs in data/processed/.

### 2.3 Dataset dimensions and attributes

The selected Mathematics file contains:
- 395 student records (instances).
- 33 columns.
- 32 candidate predictor attributes.
- One numeric target attribute, G3.
- 17 nominal attributes and 16 numeric-coded attributes in the source representation (including G1, G2 and G3).

The attribute dictionary is in docs/dataset.md. Broad feature groups are:
- School and demographics.
- Family context.
- School choice and support.
- Study and academic history.
- Social, lifestyle and health context.
- Intermediate grades G1 and G2.
- Target G3.

Some integer-coded variables are ordinal categories, not necessarily equal-interval measurements. Their codes must not automatically be interpreted as precise continuous quantities.

## 3. Data audit and exploratory analysis

### 3.1 Integrity checks

Run:

```bash
.venv/bin/python scripts/audit_dataset.py
```

The script records shape, duplicates, missing cells, data types, category cardinalities, descriptive statistics, G3 counts and grade correlations in reports/tables/dataset_audit.json. It also writes reports/tables/descriptive_statistics.csv.

Audited findings:
- 395 rows and 33 columns.
- 0 exact duplicate rows.
- 0 missing cells.
- All 38 rows with G3 = 0 are retained (about 9.6%).
- G3 range: 0–20.
- Mean G3: 10.415.
- Median G3: 11.
- Sample standard deviation: 4.581.

No missing-value imputation is justified by the selected source file because no missing cells were detected. Zero-grade records are not missing values; they are observed target values in the dataset and were retained.

### 3.2 Target distribution

Run:

```bash
.venv/bin/python scripts/visualize_dataset.py
```

The target-distribution figure is reports/figures/g3_distribution.png. It helps show the range, concentration and zero-grade group. The mean alone does not describe the full distribution.

### 3.3 Numeric and ordinal relationships

The exploratory analysis computes Pearson and Spearman associations for numeric-coded attributes. Pearson describes linear association under the numeric coding; Spearman uses ranks and is more appropriate when an ordinal ordering matters but equal intervals are not assumed.

Important observed relationships:
- G1 vs G3: Pearson r = 0.801; Spearman rho = 0.878.
- G2 vs G3: Pearson r = 0.905; Spearman rho = 0.957.
- Past class failures have a negative association with G3 (Pearson r about -0.360).

The full correlation matrices are descriptive. They do not establish causality, and they are not model-specific feature importance.

### 3.4 Nominal attributes

Nominal attributes are not assigned arbitrary integer values for correlation. The exploratory analysis summarizes their relationship with numeric G3 using eta-squared. The largest reported values are modest (mother's job: 0.037; desire for higher education: 0.033). These are descriptive group associations, not causal effects or model feature importance.

### 3.5 Exploratory commands and outputs

```bash
.venv/bin/python scripts/visualize_dataset.py
.venv/bin/python scripts/analyze_dataset.py
```

Outputs are stored in reports/figures/ and reports/tables/. Keep exploratory analysis separate from the core Weka model comparison.

## 4. Data preparation for Weka

### 4.1 CSV format

The UCI CSV uses semicolons as delimiters. It includes nominal text fields and numeric or ordinal-coded fields. The conversion script reads the semicolon-separated CSV and writes an ARFF file.

### 4.2 ARFF conversion

Run:

```bash
.venv/bin/python scripts/convert_csv_to_arff.py
```

Output: data/processed/student-mat.arff.

The ARFF header explicitly declares nominal fields such as school, sex, address, family status, jobs, support flags and other yes/no categories. Numeric and ordinal-coded attributes are declared numeric. G1, G2 and G3 are numeric. The target G3 is the final attribute because the Weka commands select the class with -c last.

### 4.3 What was not done, and why

Core Weka preprocessing does not:
- Impute missing values (none were detected).
- Remove the G3=0 records.
- Normalize or standardize attributes.
- Apply learned feature selection.
- Apply dimensionality reduction.

Normalization is not required for the selected tree models and is not part of the documented LinearRegression baseline configuration. No transformations were introduced without a demonstrated need. Any future learned transformation must be fitted inside each training fold, not once on the full dataset, to avoid validation leakage.

### 4.4 Stage-specific datasets

The Weka unsupervised attribute Remove filter creates:
- student-mat-early.arff: removes G1 and G2 (30 predictors + G3).
- student-mat-intermediate.arff: removes G2 (31 predictors + G3).
- student-mat-late.arff: keeps both grades (32 predictors + G3).

The original source column positions are G1=31, G2=32, G3=33 (1-based positions). Only the availability of the intermediate grades changes between scenarios.

## 5. Model selection and configurations

The three algorithms are explicitly recommended for Project 4 regression.

### 5.1 LinearRegression

Weka class: weka.classifiers.functions.LinearRegression.

It estimates a weighted linear combination of the input attributes. It is a useful baseline because it is relatively simple and provides a contrast to tree-based methods. A linear model may fail to represent nonlinear thresholds and complex interactions.

Configuration: Weka defaults. No hyperparameter search was performed.

### 5.2 REPTree

Weka class: weka.classifiers.trees.REPTree.

REPTree is a decision-tree regressor. It recursively splits the data into regions and predicts a numeric value at each leaf. It can represent nonlinear thresholds and interactions. A single tree is interpretable but can be sensitive to sample changes.

Configuration: Weka defaults; the tree's random seed is set to the corresponding evaluation seed.

### 5.3 RandomForest

Weka class: weka.classifiers.trees.RandomForest.

RandomForest builds an ensemble of randomized decision trees and combines their numeric predictions. Averaging multiple trees can reduce variance, but the model is less directly interpretable and does not necessarily outperform simpler methods on a small dataset.

Configuration: 100 trees (-I 100), automatic feature count (-K 0), random seed aligned with the corresponding evaluation seed.

### 5.4 Why compare these three?

- LinearRegression is the simple linear baseline.
- REPTree tests a single nonlinear decision tree.
- RandomForest tests an ensemble of randomized trees.
- All three are appropriate for a numeric regression target and are named in the Project 4 suggestions.
- They offer different complexity/interpretability trade-offs.

No model is described as optimized. The study compares documented baseline configurations.

## 6. Experimental protocol

### 6.1 Validation method

Each model is evaluated using 10-fold cross-validation in Weka 3.8.7. In each fold, nine parts are used to train and the remaining part is used to evaluate; the process repeats until every part has served as the evaluation fold.

The dataset has 395 rows, so each fold evaluates roughly 39–40 rows. Cross-validation makes efficient use of a small dataset and is the protocol recommended by the common assignment instructions when appropriate.

### 6.2 Repeated seeds

The entire 10-fold process is repeated with random seeds 1, 7 and 42. Within each stage and seed, all three classifiers receive the same fold seed so the comparison is more controlled.

The three repetitions give:
3 prediction stages × 3 models × 3 seeds = 27 Weka evaluations.

The mean and sample standard deviation are calculated across the three run-level metric values. The standard deviation measures sensitivity to these three fold randomizations. It is not a confidence interval and does not replace external validation.

### 6.3 Exact configurations

- Weka version: 3.8.7 portable distribution.
- Java: OpenJDK 21.0.13.1.
- Folds: 10.
- Evaluation seeds: 1, 7, 42.
- LinearRegression: defaults.
- REPTree: defaults plus matching seed.
- RandomForest: 100 trees, automatic feature count, matching seed.
- Memory: 1 GB heap for the experiment runner.
- No hyperparameter tuning.

### 6.4 Run commands

```bash
bash scripts/bootstrap_weka_ubuntu.sh
bash scripts/run_weka_repeated_cv.sh
```

The bootstrap script prepares the portable Weka distribution and its Java dependencies outside the repository. The experiment runner creates stage-specific ARFF files, runs the classifiers, extracts metrics, aggregates repeated results and generates comparison figures.

### 6.5 Fair comparison

The comparison is controlled by:
- Same source observations.
- Same target definition.
- Same feature availability within each stage.
- Same 10-fold evaluation protocol.
- Same fold seed across classifiers within a stage.
- Explicit classifier settings.
- Identical metric definitions.

The three stages are not meant to be compared as if they had identical information: each stage represents a different prediction date and available information set.

## 7. Metrics and interpretation

### 7.1 Mean Absolute Error (MAE)

MAE is the average absolute difference between predicted and observed grades:

MAE = (1/n) × sum(|G3 − predicted G3|).

It is measured in grade points and is the primary metric. Lower is better. An MAE of 2 means the predictions differ from observed grades by 2 points on average in absolute terms.

### 7.2 Root Mean Squared Error (RMSE)

RMSE = sqrt((1/n) × sum((G3 − predicted G3)^2)).

It is also measured in grade points. Squaring errors makes large misses count more heavily. Lower is better.

### 7.3 Correlation coefficient

The correlation coefficient measures linear association between predicted and observed grades. Higher positive values indicate predictions tend to rise with observed grades. It is not an error measure and must never be described as an accuracy percentage. A model can have high correlation while still making large grade-point errors.

## 8. Results and interpretation

All values below are mean ± sample standard deviation across seeds 1, 7 and 42.

| Stage | Model | MAE ↓ | RMSE ↓ | Correlation ↑ |
|---|---|---:|---:|---:|
| Early | LinearRegression | 3.4191 ± 0.0383 | 4.4717 ± 0.0198 | 0.3041 ± 0.0056 |
| Early | REPTree | 3.1153 ± 0.0444 | 4.1703 ± 0.0394 | 0.4273 ± 0.0207 |
| Early | RandomForest | 3.1326 ± 0.0019 | 4.1208 ± 0.0130 | 0.4420 ± 0.0064 |
| Intermediate | LinearRegression | 2.0745 ± 0.0194 | 2.8207 ± 0.0088 | 0.7890 ± 0.0018 |
| Intermediate | REPTree | 1.9707 ± 0.0680 | 2.7752 ± 0.0557 | 0.7979 ± 0.0118 |
| Intermediate | RandomForest | 2.1779 ± 0.0369 | 2.9928 ± 0.0112 | 0.8045 ± 0.0022 |
| Late | LinearRegression | 1.2856 ± 0.0187 | 2.0015 ± 0.0032 | 0.8995 ± 0.0003 |
| Late | REPTree | 1.1647 ± 0.0141 | 2.0817 ± 0.1170 | 0.8925 ± 0.0117 |
| Late | RandomForest | 1.4970 ± 0.0109 | 2.1793 ± 0.0123 | 0.9010 ± 0.0011 |

### 8.1 Main findings

- REPTree has the lowest mean MAE at all three stages.
- RMSE winners vary: RandomForest early, REPTree intermediate, LinearRegression late.
- RandomForest has the highest mean correlation in each stage, but it does not have the lowest error in every stage.
- Errors decrease as G1 and G2 become available. This is expected because those prior grades are strongly associated with G3.
- Late prediction is easier but happens later. It is not an early-warning result.
- RandomForest's greater complexity does not guarantee better performance on this small dataset.

### 8.2 Existing core figures

- reports/figures/g3_distribution.png — target distribution.
- reports/figures/numeric_correlation_matrix.png — numeric/ordinal relationships.
- reports/figures/g3_numeric_feature_associations.png — ranked numeric associations.
- reports/figures/g3_categorical_associations.png — nominal group associations.
- reports/figures/weka_mae.png — primary model error comparison.
- reports/figures/weka_rmse.png — larger-error-sensitive comparison.
- reports/figures/weka_correlation.png — supplementary prediction association.

### 8.3 Prediction-error diagnostics

Weka can export out-of-fold predictions during cross-validation. EduTrace includes a separate diagnostic runner that exports those predictions and generates actual-vs-predicted, residual-distribution and error-by-grade-band plots. These diagnostics are separate from the original 27 metric runs and are cross-checked against the canonical metric table. The export contains 10,665 rows; 54 REPTree predictions are printed as missing (0.506% overall): 1 early, 8 intermediate and 45 late. Scoring those missing outputs as 0.0 reproduces the original Weka MAE/RMSE logs to within 0.000072 maximum absolute difference. The raw missing flags remain visible in the diagnostic CSV and plots. See [Weka prediction diagnostics](WEKA_PREDICTION_DIAGNOSTICS.md).

See docs/WEKA_PREDICTION_DIAGNOSTICS.md and reports/tables/weka_prediction_diagnostics.md after running:

```bash
bash scripts/run_weka_prediction_diagnostics.sh
```

Residual = predicted G3 − observed G3. Positive residuals are over-predictions; negative residuals are under-predictions. A point on the y=x line is a perfect prediction.

## 9. Critical analysis and limitations

1. **Small sample:** 395 Mathematics observations limit the complexity of conclusions.
2. **Narrow source population:** data comes from two Portuguese secondary schools.
3. **No local external validation:** no Tunisian school cohort was used; local generalization cannot be claimed.
4. **Observational data:** associations do not prove causal effects.
5. **Measurement limitations:** several questionnaire attributes are self-reported or coarsely coded.
6. **Prediction timing:** G1/G2 make intermediate/late prediction possible but invalidate an early-warning interpretation.
7. **Internal validation only:** repeated cross-validation is not an independent test from a different school or year.
8. **No tuning:** results are baseline comparisons, not optimized model performance.
9. **No fairness audit:** subgroup performance and possible disparate error rates were not established.
10. **No intervention evidence:** the project does not show that using predictions improves educational outcomes.

Potential improvements:
- Collect a larger, recent and locally representative dataset.
- Validate on a separate school or later academic year.
- Pre-register a prediction date and only use information available then.
- Tune parameters within a nested validation design.
- Report uncertainty and subgroup error rates with adequate sample sizes.
- Evaluate whether an intervention based on predictions actually helps students.

## 10. Reproducibility and artifact map

From the repository root:

```bash
# Environment
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

# Data audit and exploration
.venv/bin/python scripts/audit_dataset.py
.venv/bin/python scripts/visualize_dataset.py
.venv/bin/python scripts/analyze_dataset.py

# CSV to ARFF
.venv/bin/python scripts/convert_csv_to_arff.py

# Weka 3.8.7 setup and core experiment
bash scripts/bootstrap_weka_ubuntu.sh
bash scripts/run_weka_repeated_cv.sh

# Optional prediction-level diagnostics
bash scripts/run_weka_prediction_diagnostics.sh

# Automated checks
.venv/bin/python -m unittest discover -s tests -v
```

Important outputs:
- data/raw/student-mat.csv — original source data.
- data/processed/student-mat.arff — Weka-ready file.
- experiments/weka/ — raw Weka logs and stage ARFF files.
- experiments/weka/results_all_seeds.csv — 27 run-level metric rows.
- experiments/weka/results_aggregated.csv — nine stage/model aggregates.
- reports/tables/ — audit, descriptive statistics, correlation and results tables.
- reports/figures/ — charts.
- reports/project_report.md — consolidated research report.
- docs/ — data dictionary, methodology, model/evaluation and reproducibility documentation.

## 11. Eight-section presentation mapping

The professor's page-20 sequence is mapped to one slide per section:
1. Problem and objective — research question, regression target and rationale.
2. Data — UCI provenance, sample dimensions, attributes and data issues.
3. Data preparation — audit, CSV-to-ARFF, nominal/numeric types, missing/duplicate handling, grade-stage feature sets.
4. Methods — LinearRegression, REPTree and RandomForest with configurations and rationale.
5. Experimental protocol — Weka 3.8.7, 10-fold CV, seeds, 27 runs, fairness and metrics.
6. Results and comparison — MAE/RMSE/correlation, tables and prediction diagnostics.
7. Critical analysis — errors, leakage, limitations, bias and future work.
8. Conclusion and demonstration — key takeaways and a reproducible Weka results demonstration.

The oral presentation is 10–12 minutes plus 5 minutes of questions. Every member must speak and be able to explain the whole project.

## 12. References

- Cortez, P., & Silva, A. M. G. (2008). Using data mining to predict secondary school student performance. *Proceedings of the 5th Annual Future Business Technology Conference*.
- UCI Machine Learning Repository. Student Performance, dataset 320. https://archive.ics.uci.edu/dataset/320/student+performance
- Weka 3: https://www.cs.waikato.ac.nz/ml/weka/
