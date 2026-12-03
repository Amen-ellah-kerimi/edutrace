# EduTrace — Complete Technical Report

**Project:** Prediction of Academic Success/Failure — Project 4  
**Course:** Introduction to Artificial Intelligence  
**Dataset:** UCI Student Performance, Mathematics subset  
**Target:** Final Mathematics grade (`G3`, 0–20)  
**Core implementation:** Weka 3.8.7, Java 21, Python 3.12  
**Status:** Offline academic experiment; not a deployed student decision system

---

## Executive summary

EduTrace investigates how accurately a student's final Mathematics grade can be estimated from school, demographic, family, study, lifestyle, and academic-history attributes. We formulate the task as supervised regression because the target `G3` is numeric. We use 395 records from the UCI Mathematics dataset, audit all 33 columns, preserve nominal attributes in ARFF, and construct three feature-availability snapshots: early (no G1/G2), intermediate (G1 only), and late (G1 and G2).

Three Weka regression learners are compared: LinearRegression, REPTree, and RandomForest. Each stage/model combination is evaluated with 10-fold cross-validation under seeds 1, 7, and 42: 27 evaluations in total. REPTree has the lowest mean MAE at all three stages; the best RMSE algorithm changes by stage; RandomForest has the highest correlation at each stage. The error reduction in later stages reflects the additional information in G1/G2 and must not be represented as an early-warning result.

The project includes descriptive data analysis, cohort profile graphs, correlation and categorical association analysis, repeated-CV comparisons, out-of-fold prediction plots, residual analysis, and grade-band diagnostics. A significant caveat is that 54 REPTree prediction outputs are missing in Weka's exported prediction tables, especially in the late stage. This is preserved and explicitly discussed. The dataset is small and comes from two Portuguese schools; external validation, local Tunisian validation, hyperparameter tuning, and fairness testing have not been performed.

## How to use this report

This is the complete project reference. It combines the full technical explanation, actual evidence, interpretation, limitations, and reproducibility notes. The eight files in `presentation/` are focused, presentation-preparation chapters derived from this report. They are intended to help teammates build their own slides; they are not a generated slide deck.

## Repository evidence map

| Location | Contents |
|---|---|
| `data/raw/` | Original UCI data files and source attribute dictionary |
| `data/processed/` | Common Weka ARFF input |
| `experiments/weka/` | Stage ARFF files, raw Weka logs, repeated-seed outputs, metadata |
| `experiments/weka/results_all_seeds.csv` | All 27 run-level results |
| `experiments/weka/results_aggregated.csv` | Means and standard deviations across three seeds |
| `experiments/weka/results/tables/` | Dataset audit, descriptive statistics, correlations, predictions, diagnostics |
| `figures/` | Dataset, model-comparison, prediction, and residual graphs |
| `tests/` | Structural, prediction-diagnostic, and Weka-result checks |
| `presentation/` | Eight detailed Markdown briefing chapters |

---


---

## 1. Problem definition and objectives

## 1.1 The question we are investigating

The project studies whether information available about a secondary-school student can be used to estimate their **final Mathematics grade, G3**, on the dataset's 0–20 scale.

Formally, each record contains a feature vector \(x_i\) and an observed final grade \(y_i=G3_i\). We want to learn a function \(f\) from historical examples so that:

\[
\widehat{G3}_i=f(x_i),\qquad e_i=\widehat{G3}_i-G3_i
\]

The project is not simply “predict whether a student passes”. It estimates a numerical outcome and measures the size and direction of grade-point errors.

## 1.2 Why this problem matters

A grade estimate can help investigate patterns in academic performance and the information available at different points in a school year. In a real educational setting, an early estimate might be used to prompt a teacher to review a student's situation. That possibility also creates risk: a model can be wrong, can reflect the biases of its training sample, and can be mistaken for an objective judgment.

For that reason, EduTrace is an **offline academic experiment**. It does not recommend interventions, rank students, or make decisions about them. The model output is a prediction to analyse, not a label of a student's ability or potential.

## 1.3 Why regression rather than classification?

The target G3 is already numeric. Regression preserves the difference between grades. A prediction of 12 for an observed grade of 13 is one point away; a prediction of 4 is nine points away. MAE and RMSE retain this information.

A pass/fail classifier would require a threshold and would collapse all grades on either side into the same class. The threshold is a policy decision that is not needed for the chosen task. Project 4 allows numeric grade prediction, so we chose regression and did not invent a pass threshold.

## 1.4 Objectives and measurable outputs

1. **Understand the cohort:** audit the Mathematics dataset, describe the target distribution, inspect attribute types, and quantify descriptive associations.
2. **Prepare valid inputs:** convert the semicolon-separated CSV into ARFF while preserving nominal fields; create feature sets that reflect when G1 and G2 become available.
3. **Compare model families:** evaluate LinearRegression, REPTree, and RandomForest using the same stage/seed/fold protocol.
4. **Measure error:** report MAE and RMSE in grade points and correlation as a supplementary measure.
5. **Inspect failure modes:** analyse out-of-fold predictions, residuals, grade-band errors, and missing Weka predictions.
6. **State limits:** distinguish internal validation from external generalization and prediction from causation.

## 1.5 The central experimental question: when is the prediction made?

G1 and G2 are earlier Mathematics grades. They are powerful predictors of G3, but they do not exist at the beginning of the year. A model that uses them must be described as a later-stage estimate.

We therefore define three distinct information snapshots:

| Scenario | Available grade history | Predictors | Practical interpretation |
|---|---|---:|---|
| Early | Neither G1 nor G2 | 30 | Estimate before either period grade is available |
| Intermediate | G1 only | 31 | Estimate after the first-period grade |
| Late | G1 and G2 | 32 | Estimate after the second-period grade |

![G1 and G2 are strongly associated with the final grade](figures/grade_correlations.png)

The three scenarios answer different operational questions. Their metrics should not be read as a pure algorithm comparison with identical information: later scenarios are easier partly because they contain more direct academic history.

## 1.6 What success looks like

A successful project is not one that claims “AI predicts students perfectly”. It is one that:

- uses the correct target and valid features for each prediction moment;
- evaluates models consistently;
- explains why metric rankings differ;
- shows actual data and prediction evidence;
- acknowledges missing predictions and dataset limitations;
- avoids claims that the experiment cannot support.

## 1.7 Expected questions and defensible answers

**Why G3?** It is the final Mathematics grade and the numeric outcome selected for Project 4.

**Why not pass/fail?** Regression preserves grade-point differences and avoids an arbitrary threshold.

**Is the late model an early-warning model?** No. It uses G1 and G2, which are only available after those assessments.

**Can a teacher use this to decide a student's future?** No. The study is a small, internally validated prototype using a Portuguese dataset; it is not externally validated or approved for decisions.

**What is the main research question?** How do three regression algorithms behave as more academic-history information becomes available?

## Evidence to show

- Target distribution: `![G3 distribution](figures/g3_distribution.png)`
- Grade-history relationship: `![Grade correlations](figures/grade_correlations.png)`
- Full project narrative: [`report.md`](report.md)


---

## 2. Data understanding and exploratory study

## 2.1 Source and provenance

EduTrace uses the **Mathematics subset** (`student-mat.csv`) of the UCI Student Performance dataset by Paulo Cortez and Alice Maria Gonçalves Silva (2008).

- UCI dataset page: https://archive.ics.uci.edu/dataset/320/student+performance
- Source file: `data/raw/student-mat.csv`
- Supporting attribute dictionary: [`data/raw/student.txt`](data/raw/student.txt)
- Related Portuguese-subject file is retained in `data/raw/student-por.csv`, but is **not pooled** into this experiment.
- The source describes students from two Portuguese secondary schools: Gabriel Pereira (GP) and Mousinho da Silveira (MS).

The Mathematics file has **395 student records and 33 columns**: 32 candidate input attributes and the target G3. The unit of observation is one student record for the Mathematics course.

## 2.2 What the 33 columns describe

The attribute dictionary groups naturally into six conceptual families. This grouping helps explain the dataset to an audience; it is not a feature-engineering transformation.

| Family | Attributes | What they describe |
|---|---|---|
| School and demographics | `school`, `sex`, `age`, `address` | School, sex category, age, urban/rural home address |
| Family context | `famsize`, `Pstatus`, `Medu`, `Fedu`, `Mjob`, `Fjob`, `guardian`, `famrel` | Household, parents' education/jobs, guardian, family relationship rating |
| School engagement and support | `reason`, `schoolsup`, `famsup`, `paid`, `activities`, `nursery`, `higher`, `internet` | School-choice reason, support, paid classes, activities, education aspirations, access |
| Study and behaviour | `traveltime`, `studytime`, `failures`, `freetime`, `goout`, `Dalc`, `Walc`, `absences` | Travel time, study-time category, prior failures, social/leisure and alcohol-frequency scales, absences |
| Health and personal context | `health`, `romantic` | Self-reported health scale and relationship indicator |
| Academic history/outcome | `G1`, `G2`, `G3` | First-period, second-period, and final subject grades |

The full source dictionary is authoritative for category meanings. Examples:
- `studytime`: 1 = less than 2 hours/week; 2 = 2–5; 3 = 5–10; 4 = more than 10.
- `traveltime`: 1 = under 15 minutes; 2 = 15–30; 3 = 30–60; 4 = over 60 minutes.
- `famrel`, `freetime`, `goout`, `Dalc`, `Walc`, and `health` are coded 1–5 scales.
- `G1`, `G2`, `G3` are grades on a 0–20 scale.

**Important type distinction:** the 17 string-valued attributes are nominal categories. Several integer-valued attributes are ordinal codes or counts, not continuous physical measurements. For example, the difference between studytime code 1 and 2 is not guaranteed to equal the difference between 3 and 4.

## 2.3 Cohort composition

![Selected categorical cohort composition](figures/categorical_cohort_profile.png)

The Mathematics sample is not evenly balanced across every category. Examples from the audit:

- School GP: 349 students; MS: 46.
- Female: 208; male: 187.
- Urban address: 307; rural: 88.
- Mother is recorded as guardian: 273; father: parents of 90? (see source counts in `descriptive_statistics.csv`); other: remaining records.

The sample is therefore not a balanced national survey. An aggregate metric can hide performance differences across subgroups, and the small MS group is one reason not to overinterpret subgroup patterns.

![Student cohort profile: age, absences, study time, and past failures](figures/student_cohort_profile.png)

The profile shows several useful properties:
- Ages range from 15 to 22, with mean age 16.696 and median 17.
- Absences are right-skewed: mean 5.709, median 4, standard deviation 8.003, maximum 75. A few high-absence records create a long tail.
- Weekly study-time category 2 (2–5 hours) is the most common (198 students); category 1 is 105, category 3 is 65, category 4 is 27.
- The `failures` field is concentrated at zero (312 records). The source coding groups some values: it records `n` when 1 ≤ n < 3 and otherwise uses 4 for the 3-or-more category; do not interpret it as an unrestricted count.

## 2.4 Target: final Mathematics grade G3

![Distribution of final Mathematics grades](figures/g3_distribution.png)

| Statistic | G3 |
|---|---:|
| Count | 395 |
| Mean | 10.415 |
| Median | 11 |
| Standard deviation (sample) | 4.581 |
| Minimum / maximum | 0 / 20 |
| 25th / 75th percentile | 8 / 14 |
| Number with G3 = 0 | 38 (9.6%) |

The distribution is discrete, bounded, and has a noticeable zero-grade group. The zero values are present in the source data; they were retained. Removing them without a documented data-quality reason would change the population and potentially make the task artificially easier.

A regression model may output a decimal value even though observed grades are integer-valued. That is a normal consequence of regression; it is not automatically rounded in the reported MAE/RMSE calculations.

## 2.5 Integrity audit

The reproducible audit reports:

| Check | Result | Interpretation |
|---|---:|---|
| Rows | 395 | One Mathematics record per row |
| Columns | 33 | 32 candidate predictors + G3 |
| Missing cells | 0 | No imputation required for this file |
| Exact duplicate rows | 0 | No exact-row deduplication required |
| G3 = 0 | 38 | Retained as observed target values |

Audit artifact: `experiments/weka/results/tables/dataset_audit.json`.

## 2.6 Numeric and ordinal associations with G3

![Numeric and ordinal-coded feature associations with G3](figures/g3_numeric_feature_associations.png)

| Attribute | Pearson r with G3 | Spearman rho with G3 | Interpretation |
|---|---:|---:|---|
| G2 | 0.905 | 0.957 | Strongest association; later assessment in same subject |
| G1 | 0.801 | 0.878 | Strong association; earlier assessment in same subject |
| failures | -0.360 | -0.361 | More recorded past failures associate with lower final grades |
| Medu | 0.217 | 0.225 | Modest positive association with mother's education code |
| age | -0.162 | -0.173 | Modest negative association in this sample |
| Fedu | 0.153 | 0.170 | Modest positive association with father's education code |
| goout | -0.133 | -0.166 | Modest negative rank association |
| Dalc | -0.055 | -0.121 | Weak negative association |

Pearson measures linear association using numeric values. Spearman measures rank association and is a useful sensitivity view for ordinal-coded variables. Agreement in direction for `failures`, `Medu`, and `age` suggests their broad monotonic relationships are not solely a Pearson linearity artefact. Neither coefficient establishes causality.

![Full numeric Pearson correlation matrix](figures/numeric_correlation_matrix.png)

The matrix includes numeric and ordinal-coded variables. For example, G1 and G2 correlate at 0.852. Predictor intercorrelation can indicate overlapping information, but the matrix alone does not prove multicollinearity has harmed any particular model.

## 2.7 Nominal associations with G3

Nominal fields must not be assigned arbitrary integers and then treated as ordered measurements. Instead, the exploratory script uses **eta-squared**: the between-category share of observed G3 variance for each nominal field.

![Nominal feature associations with G3](figures/g3_categorical_associations.png)

The largest values are still small: mother's job `Mjob` 0.037, desire for higher education `higher` 0.033, romantic relationship 0.017, school-choice reason 0.016, and father's job 0.013. This is descriptive group association, not causal influence and not validated model feature importance. Small categories can make estimates unstable.

## 2.8 What this exploration tells us before modelling

1. The dataset is small (395 records), so validation variance and model complexity matter.
2. No missing-value imputation is justified by the raw Mathematics file.
3. The target has a real zero-grade group and a wide spread; errors should be inspected by grade range.
4. G1/G2 dominate the numeric association ranking, which motivates explicit prediction-time scenarios.
5. The source population is Portuguese and drawn from two schools; Tunisian transfer cannot be assumed.
6. Descriptive associations guide questions, but must not be mislabelled as causal effects or trained-model importance.

## Reproducible evidence

- `data/raw/student-mat.csv`, `data/raw/student.txt`
- `experiments/weka/results/tables/dataset_audit.json`
- `experiments/weka/results/tables/descriptive_statistics.csv`
- `experiments/weka/results/tables/numeric_pearson_correlation_matrix.csv`
- `experiments/weka/results/tables/numeric_spearman_correlation_matrix.csv`
- `experiments/weka/results/tables/numeric_feature_associations_with_g3.csv`
- `experiments/weka/results/tables/categorical_feature_associations_with_g3.csv`
- Dataset audit, descriptive-statistics, correlation, and cohort-profile outputs


---

## 3. Data preparation and feature construction

## 3.1 Preparation objective

The purpose of preparation was not to “clean” the dataset by changing as many values as possible. It was to create a Weka-readable representation while preserving the meaning of the source fields, then construct three valid input sets that correspond to three points in the academic year.

The pipeline has two distinct operations:
1. **Format conversion:** semicolon-separated CSV → ARFF, with nominal fields explicitly typed.
2. **Feature availability filtering:** remove G1 and/or G2 when they would not yet exist at the prediction time.

## 3.2 Pipeline overview

```mermaid
flowchart TD
    A[UCI student-mat.csv<br/>395 rows × 33 columns] --> B[Audit schema, missingness, duplicates, G3]
    B --> C[CSV → ARFF<br/>preserve nominal vs numeric types]
    C --> D[Common Weka input<br/>G3 is class attribute]
    D --> E[Early: remove G1 and G2<br/>30 predictors]
    D --> F[Intermediate: remove G2<br/>31 predictors]
    D --> G[Late: retain G1 and G2<br/>32 predictors]
    E --> H[Weka 10-fold CV]
    F --> H
    G --> H
```

## 3.3 Step 1 — load the original CSV correctly

The raw file uses a **semicolon delimiter**, not a comma. The converter reads it with `pandas.read_csv(..., sep=';')`. Reading it with the default comma separator would incorrectly parse the whole line as one field or otherwise corrupt the schema.

The converter also strips embedded double-quote characters from string values and explicitly converts `G1`, `G2`, and `G3` to numeric values. The source stores grades in a way that can otherwise lead to inconsistent type inference. This guarantees that the grades are represented as numeric values in the ARFF.

## 3.4 Step 2 — preserve attribute semantics in ARFF

ARFF supports explicit attribute declarations. The conversion script defines these 17 attributes as nominal:

`school`, `sex`, `address`, `famsize`, `Pstatus`, `Mjob`, `Fjob`, `reason`, `guardian`, `schoolsup`, `famsup`, `paid`, `activities`, `nursery`, `higher`, `internet`, `romantic`.

The remaining 16 fields are declared numeric, including ordinal-coded fields, counts, and G1/G2/G3. That is how the source dataset represents them. It does **not** mean every integer code is a continuous measurement. We retain their values and explain their ordinal nature rather than inventing a new encoding.

Why this matters: Weka can treat a nominal attribute as a set of categories. If `school` or `sex` were converted to arbitrary integers, a model might interpret category codes as having numeric order and distance that do not exist.

## 3.5 Step 3 — audit before deciding whether to clean

The audit found zero missing cells and zero exact duplicate rows in the 395×33 Mathematics file. Therefore:

| Operation | Decision | Evidence and reasoning |
|---|---|---|
| Missing-value imputation | **Not applied** | There are no missing cells to impute in this file. |
| Exact duplicate removal | **Not applied** | Audit found zero exact duplicate rows. |
| Remove G3=0 | **Not applied** | 38 zero-grade observations are present in the source; no source evidence justifies deleting them. |
| Normalize/standardize | **Not applied** | Not part of the defined Weka baseline protocol; we do not claim it was tested. |
| One-hot encode nominal attributes | **Not manually applied** | Nominal types are preserved in ARFF; Weka handles them according to each learner's implementation. |
| Feature selection | **Not applied** | The main experiment compares availability of G1/G2, not a feature-selection algorithm. |
| Oversampling/undersampling | **Not applied** | This is numeric regression, and no synthetic balancing procedure was used. |

This table is important: “data preparation” does not mean we fabricated a cleaning step where none was needed. The only deliberate data transformations were representation conversion and feature availability filtering.

## 3.6 Step 4 — create the three prediction snapshots

The source ARFF attribute order places G1 at position 31, G2 at 32, and G3 at 33 (Weka attribute positions are 1-based). In Weka Explorer, the `Remove` filter is applied to create the three prediction snapshots:

- **Early:** remove attributes 31 and 32 (`G1`, `G2`). The resulting dataset has 30 predictors + G3.
- **Intermediate:** remove attribute 32 (`G2`). The resulting dataset has 31 predictors + G3.
- **Late:** keep both G1 and G2. The resulting dataset has 32 predictors + G3.

G3 is never an input predictor. In Weka, `G3` is selected as the class attribute for all three snapshots.

| Stage | Removed | Kept grade-history inputs | Total attributes including G3 |
|---|---|---|---:|
| Early | G1, G2 | None | 31 |
| Intermediate | G2 | G1 | 32 |
| Late | None | G1, G2 | 33 |

![Grade-history relationships motivating staged availability](figures/grade_correlations.png)

## 3.7 Why the staged design prevents leakage

**Data leakage** occurs when model training or evaluation uses information that would not be available at the moment a real prediction is supposed to be made. G1 and G2 are not inherently forbidden variables: they are valid when the prediction occurs after those grades have been recorded. They are invalid for a prediction made before that time.

The early feature set therefore removes both. The intermediate set permits G1 but not G2. The late set permits both. This makes the prediction-time assumption explicit rather than quietly giving an “early warning” model access to future assessment results.

The strong G1/G2–G3 associations make the distinction especially important. If the three stages were collapsed into one result, the model could appear more useful than it would be at an earlier decision point.

## 3.8 Before/after verification

Expected structural checks:

| File | Expected predictors | Class | Total attributes |
|---|---:|---|---:|
| `student-mat-early.arff` | 30 | G3 | 31 |
| `student-mat-intermediate.arff` | 31 | G3 | 32 |
| `student-mat-late.arff` | 32 | G3 | 33 |

The generated stage ARFF files are stored in `experiments/weka/` and copied into each repeated-run output directory. The original CSV and common ARFF are retained so that stage files can be regenerated.

## 3.9 Limitations of this preparation design

- The dataset is already complete, so the pipeline does not test imputation strategies.
- No scaling comparison was run; do not claim normalization improved the models.
- The ordinal codes are retained as numeric, which is a modelling assumption for algorithms that use numeric splits/coefficients.
- No external data harmonization is performed; the dataset's Portuguese coding and school context remain intact.
- The stage comparison changes the available predictors by design; it does not isolate algorithm performance at an identical feature count.

## Prepared data and evidence

The source CSV is converted to ARFF for use in Weka Explorer. The three stage-specific ARFF files are prepared by applying Weka's attribute-removal filter while preserving `G3` as the class attribute.
- Raw input: `data/raw/student-mat.csv`
- Common ARFF: `data/processed/student-mat.arff`
- Stage ARFF files: `experiments/weka/student-mat-early.arff`, `student-mat-intermediate.arff`, `student-mat-late.arff`
- Audit: `experiments/weka/results/tables/dataset_audit.json`


---

## 4. Methods, algorithms, and parameters

## 4.1 Why compare multiple model families?

A single model score cannot tell us whether the result depends on a linear relationship, nonlinear thresholds, or an ensemble of trees. We selected three regression learners that represent distinct modelling strategies:

1. **LinearRegression:** parametric linear baseline.
2. **REPTree:** a single pruned decision tree.
3. **RandomForest:** an ensemble of randomized decision trees.

All three are appropriate for a numeric target such as G3. They are also among the methods suggested by the course's Project 4 brief.

## 4.2 LinearRegression — global additive relationship

A linear model predicts a value from a weighted sum of its inputs:

\[
\hat y=\beta_0+\beta_1x_1+\cdots+\beta_px_p
\]

The training procedure estimates coefficients that minimize squared residual error subject to Weka's implementation and options. Each coefficient represents a conditional contribution under the model's assumptions, not a causal effect.

**Strengths:** useful baseline; relatively compact; coefficients can help inspect direction and scale of the fitted relationship.

**Weaknesses:** the form may be too simple when the relationship changes across grade ranges or when attributes interact. Correlated predictors can also make coefficient estimates harder to interpret.

**Why include it?** It tells us how far a straightforward linear approach can go before using nonlinear tree structures.

## 4.3 REPTree — interpretable threshold rules

REPTree builds a decision tree for numeric prediction. Internal nodes split observations according to attribute values; each leaf provides a numeric prediction. The learner uses reduced-error pruning to remove branches that do not help on its pruning procedure.

A simplified example of a tree rule is:

```text
if failures <= threshold:
    if studytime <= threshold:
        predict leaf mean
    else:
        predict another leaf mean
else:
    predict a different leaf mean
```

This is an illustration of the tree concept, not a claim that these exact splits occur in our fitted tree.

**Strengths:** can express nonlinear thresholds and interactions without requiring us to specify them in advance; one tree is easier to explain than an ensemble.

**Weaknesses:** a single tree can be unstable; small changes in the training folds may change its splits; pruning and leaf-size choices influence bias/variance.

**Why include it?** It is a strong, interpretable nonlinear baseline and is explicitly suggested in the assignment.

## 4.4 RandomForest — averaging many randomized trees

RandomForest trains multiple decision trees using randomized training samples and randomized candidate features, then combines their predictions (averaging for regression). Individual trees can vary, while averaging can reduce variance.

**Strengths:** captures nonlinearities and interactions; averaging often makes predictions more stable than a single tree.

**Weaknesses:** the ensemble is less directly interpretable; it can require more computation; more trees do not guarantee lower error on every dataset or metric.

**Why include it?** It tests whether an ensemble improves on one pruned tree and a linear baseline.

## 4.5 Exact Weka settings

| Learner | Weka class | Options used | Notes |
|---|---|---|---|
| LinearRegression | `weka.classifiers.functions.LinearRegression` | Weka defaults | No explicit options supplied |
| REPTree | `weka.classifiers.trees.REPTree` | `-S <seed>` | Other settings are Weka defaults; seed matches evaluation seed |
| RandomForest | `weka.classifiers.trees.RandomForest` | `-I 100 -K 0 -S <seed>` | 100 trees; automatic feature count; seed matches evaluation seed |

The seeds are 1, 7, and 42. `-K 0` delegates feature-count selection to Weka's automatic setting. The model settings were **not tuned** by grid search, random search, or nested validation. These are baseline configurations, not proven optimal hyperparameters.

## 4.6 Why the same protocol matters

The comparison is meaningful only if each algorithm sees the same stage-specific input and is evaluated under the same fold-seed setup. The experiment runner sets the same number of folds and seed for the three models in a given run. REPTree and RandomForest internal random seeds are aligned to that run seed.

The data stage is intentionally different across early/intermediate/late; within a stage, the comparison is controlled.

## 4.7 Complexity versus performance: what the results show

The model with the most trees is not the automatic winner. REPTree has the lowest mean MAE at all three stages. RandomForest has the highest correlation at all three stages, but not the lowest MAE or RMSE in every stage. LinearRegression achieves the lowest late-stage RMSE.

This is a useful finding: the relationship between features and G3 is not summarized by “more complex is always better”. The best choice depends on the error measure and the prediction time.

![Mean MAE by stage and model](figures/weka_mae.png)

## 4.8 What was not done

- No hyperparameter search.
- No feature-selection method.
- No manual one-hot encoding pipeline.
- No normalization/standardization experiment.
- No ensemble stacking or boosting.
- No claim of causal interpretation from model coefficients or tree splits.

These are possible extensions, not hidden steps in the current work.

## Weka experiment records

The experiment configurations, per-run results, prediction outputs, and aggregate metrics are retained under `experiments/weka/`. The reported protocol uses Weka 3.8.7, 10-fold cross-validation, and the three stated random seeds.
- Per-run logs: `experiments/weka/` and `experiments/weka/repeated/`
- Run metadata: `experiments/weka/run_metadata.txt`
- Aggregate metrics: `experiments/weka/results_aggregated.csv`


---

## 5. Evaluation protocol and metrics

## 5.1 Experiment matrix

The core study combines:
- 3 feature-availability stages: early, intermediate, late;
- 3 regression algorithms: LinearRegression, REPTree, RandomForest;
- 3 random seeds: 1, 7, 42;
- 10 folds per Weka cross-validation run.

Therefore:

\[
3\;\text{stages}\times3\;\text{models}\times3\;\text{seeds}=27\;\text{evaluations}
\]

Each evaluation runs 10-fold cross-validation over the 395 records. There are 27 result rows in `experiments/weka/results_all_seeds.csv` and nine aggregate rows in `results_aggregated.csv`.

## 5.2 What 10-fold cross-validation means

The dataset is partitioned into ten folds. For each iteration, one fold is held out for evaluation and the other nine folds are used to fit the model. This rotates until every fold has served as the held-out fold once. Predictions from the held-out fold are therefore generated by a model that did not train on those held-out rows.

```mermaid
flowchart LR
    A[395 records] --> B[Split into 10 folds]
    B --> C[Train on folds 2–10]
    C --> D[Evaluate on fold 1]
    B --> E[Rotate held-out fold]
    E --> F[Repeat until all 10 folds evaluated]
    D --> G[Aggregate held-out predictions and metrics]
    F --> G
```

This uses data efficiently on a small dataset compared with reserving a large single test subset. It does not create an independent external cohort: all folds come from the same 395 student records.

## 5.3 Why repeat with seeds 1, 7, and 42?

A single random fold assignment can influence a result, especially with a small dataset. Repeating the 10-fold evaluation with three seeds checks whether the ranking and metric values are sensitive to the partition/randomization.

For each stage and seed, the three classifiers receive the same Weka cross-validation seed. REPTree and RandomForest internal seeds are also set to the same run seed. This does not make every internal model operation identical, but it reduces avoidable differences in the comparison.

The aggregate table reports the mean and **sample standard deviation across three run-level scores**. The standard deviation is a descriptive seed-sensitivity measure; it is not a confidence interval, and the three runs are not three independent samples of schools.

## 5.4 Metrics: what question does each answer?

Let (y_i) be the observed grade, \hat{y}_i the prediction, and (n) the number of evaluated records.

### Mean Absolute Error (MAE)

\[
MAE=\frac{1}{n}\sum_{i=1}^{n}|y_i-\hat y_i|
\]

MAE is the average absolute error in **grade points**. It is the primary metric because it is directly interpretable: MAE 2 means the prediction is, on average, two grade points away from the observed grade. Lower is better.

### Root Mean Squared Error (RMSE)

\[
RMSE=\sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat y_i)^2}
\]

RMSE is also in grade points, but squaring residuals before averaging gives larger errors greater influence. A model can have lower MAE but higher RMSE if it has a few larger misses. Lower is better.

### Correlation coefficient

Correlation measures how strongly predictions and observed grades vary together. Higher is better as a measure of association, but it is **not an accuracy percentage** and does not measure average grade-point distance. A model can rank students similarly yet be systematically too high or too low.

## 5.5 Why MAE is primary

The project question is about estimating grades. An average absolute grade-point deviation is easy to communicate to a teacher or student and is less dominated by extreme misses than RMSE. RMSE is still valuable because large errors matter, while correlation is retained as a supplementary view of trend agreement.

## 5.6 Results aggregation

For each stage/model pair, three seed-specific Weka outputs are aggregated. The reported table includes:
- number of runs (3);
- mean MAE and sample standard deviation;
- mean RMSE and sample standard deviation;
- mean correlation and sample standard deviation.

The full run-level records are in `experiments/weka/results_all_seeds.csv`; aggregate results are in `experiments/weka/results_aggregated.csv`.

## 5.7 Fairness and comparison boundaries

Within a stage, each model uses the same stage-specific ARFF and corresponding fold seed. Across stages, the feature set intentionally changes because the research question changes from early to later prediction.

Python reference baselines from an earlier 80/20 split are kept separately in `python_reference_baselines.csv`. They are not merged with Weka cross-validation results because the validation procedures and model implementations differ. In particular, a Python DecisionTree proxy is not the Weka REPTree algorithm.

## 5.8 What this protocol cannot establish

- It does not prove performance on a new school, a future academic year, or Tunisia.
- It does not quantify confidence intervals for deployment.
- Three seeds do not eliminate sampling uncertainty.
- No hyperparameter tuning or nested model-selection procedure was performed.
- Cross-validation metrics are internal estimates for this dataset and these feature stages.

## Evidence

- Weka 3.8.7 experiment configurations and saved run outputs
- `experiments/weka/results_all_seeds.csv`
- `experiments/weka/results_aggregated.csv`
- `experiments/weka/run_metadata.txt`
- `experiments/weka/repeated/seed_7/run_metadata.txt` and `seed_42/run_metadata.txt`


---

## 6. Results and interpretation

## 6.1 Aggregate Weka results

The following values are means ± sample standard deviations across seeds 1, 7, and 42. Lower MAE/RMSE is better; higher correlation is better.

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

## 6.2 MAE — average absolute grade-point error

![Weka MAE comparison across stages](figures/weka_mae.png)

**What the graph shows:** all models improve as G1 and then G2 become available. REPTree has the lowest mean MAE at all three stages:
- Early: 3.1153 grade points.
- Intermediate: 1.9707 grade points.
- Late: 1.1647 grade points.

This means REPTree is the best of these baselines when the criterion is average absolute error. It does not mean every individual REPTree prediction is best, nor that the model is ready for real student decisions.

## 6.3 RMSE — sensitivity to large misses

![Weka RMSE comparison across stages](figures/weka_rmse.png)

The RMSE winner changes:
- Early: RandomForest, 4.1208.
- Intermediate: REPTree, 2.7752.
- Late: LinearRegression, 2.0015.

This differs from MAE because RMSE penalizes large residuals more heavily. The late-stage LinearRegression result has slightly higher MAE than REPTree but lower RMSE, indicating that the distribution of its errors differs—particularly in its larger errors. This is exactly why we report both metrics.

## 6.4 Correlation — trend agreement, not accuracy

![Weka prediction correlation comparison](figures/weka_correlation.png)

RandomForest has the highest mean correlation at each stage (0.4420, 0.8045, 0.9010). It does **not** have the lowest MAE at any stage in this experiment. High correlation means predictions tend to move with observed grades; it does not guarantee small grade-point errors or calibration.

## 6.5 How much does prediction timing change MAE?

Using the REPTree means as an illustrative within-model comparison:
- Early → Intermediate: MAE decreases from 3.1153 to 1.9707, a reduction of about 36.7%.
- Intermediate → Late: MAE decreases from 1.9707 to 1.1647, a further reduction of about 40.9%.
- Early → Late: MAE decreases by about 62.6%.

These are descriptive differences between the feature-availability scenarios, not causal effects of adding one grade. The later feature sets contain more direct information about the same subject's achievement.

## 6.6 Out-of-fold prediction scatter plots

Each point is an out-of-fold prediction from Weka cross-validation. The dashed diagonal represents perfect agreement (`predicted = observed`). Points farther from the diagonal have larger absolute error.

![Early-stage observed versus predicted](figures/weka_predictions_early.png)

![Intermediate-stage observed versus predicted](figures/weka_predictions_intermediate.png)

![Late-stage observed versus predicted](figures/weka_predictions_late.png)

The early plot has much wider dispersion around the ideal line. Intermediate and late predictions cluster more tightly around it, consistent with the aggregate MAE/RMSE improvements. The figures pool predictions from three repeated seeds on the same 395 students; they are not 10,665 distinct students.

## 6.7 Residual analysis

Residual is defined as:

\[
r_i=\hat y_i-y_i
\]

- Positive residual: model over-predicted the observed final grade.
- Negative residual: model under-predicted the observed final grade.
- Residual near zero: prediction was close to the observed grade.

![Early-stage residual distributions](figures/weka_residuals_early.png)

![Intermediate-stage residual distributions](figures/weka_residuals_intermediate.png)

![Late-stage residual distributions](figures/weka_residuals_late.png)

A residual distribution centred near zero is desirable, but spread and tails matter too. A compact central box with long tails means most errors may be moderate while some students have much larger misses. Compare the stages: the spread contracts as grade-history information becomes available.

## 6.8 Error by observed grade band

![Mean absolute error by observed G3 band](figures/weka_mae_by_grade_band.png)

The analysis groups observed grades into `0`, `1–5`, `6–9`, `10–13`, `14–17`, and `18–20`. This is useful because one overall MAE can conceal systematic behaviour across the grade range.

The zero-grade band is especially important. It contains 38 students per seed (114 pooled prediction rows) and is difficult for models that do not have G1/G2. For late REPTree, the grade-zero band contains 40 missing predictions across the three seeds; those missing outputs are scored as zero in the diagnostic reconstruction, so its band MAE must be interpreted with that caveat.

Small bands such as grades 18–20 have only 54 pooled rows across the three seeds. Their MAE estimates are less stable than those for the large 10–13 band (495 pooled rows). Do not compare bands without checking `n`.

## 6.9 Missing predictions in Weka output

The diagnostic parser read 10,665 rows (= 27 runs × 395 students). Weka printed 54 REPTree prediction values as `?`:

| Stage | REPTree prediction rows | Missing | Missing rate |
|---|---:|---:|---:|
| Early | 1,185 | 1 | 0.0844% |
| Intermediate | 1,185 | 8 | 0.6751% |
| Late | 1,185 | 45 | 3.7975% |

LinearRegression and RandomForest had zero missing predictions in these exports. The raw missing flag is preserved in `weka_oof_predictions.csv`.

For the metric cross-check, the diagnostic assigns missing outputs a scored value of 0.0. This empirically reproduces Weka's logged MAE/RMSE for all 27 runs with a maximum absolute difference of 0.000072. This is an empirical reconstruction of this Weka output, not a universal claim about Weka's missing-prediction semantics. The increase in missing REPTree rows in the late stage is a real caveat and deserves investigation before deployment or a new Weka-version comparison.

## 6.10 Main findings

1. REPTree minimizes mean absolute grade error at every stage.
2. The best RMSE algorithm depends on prediction stage.
3. RandomForest has the highest correlation but not the lowest errors.
4. Prediction timing changes performance substantially because G1/G2 are highly informative.
5. Error-band analysis shows that aggregate metrics hide harder cases, especially the zero-grade group.
6. REPTree's missing prediction outputs must be disclosed; they are not harmless formatting noise.

## Result artifacts

- `experiments/weka/results_all_seeds.csv`
- `experiments/weka/results_aggregated.csv`
- `experiments/weka/results/tables/weka_oof_predictions.csv`
- `experiments/weka/results/tables/weka_error_by_grade_band.csv`
- `experiments/weka/results/tables/weka_missing_prediction_summary.csv`
- `experiments/weka/results/tables/weka_prediction_metric_crosscheck.csv`
- `experiments/weka/results/tables/weka_prediction_diagnostics.md`


---

## 7. Critical analysis and responsible use

## 7.1 What does a prediction error mean here?

The target is a grade on a 0–20 scale. An absolute error of 1 means the estimate is one grade point away; an error of 6 is a much larger miss. MAE summarizes the average distance, while RMSE gives extra weight to large errors. Neither metric says whether a model is fair or useful for an intervention.

Residuals are defined as predicted minus observed. A positive residual is over-prediction; a negative residual is under-prediction. This sign convention is used in the diagnostic CSV and plots.

## 7.2 Residual plots: what patterns should we inspect?

![Early residuals](figures/weka_residuals_early.png)

![Intermediate residuals](figures/weka_residuals_intermediate.png)

![Late residuals](figures/weka_residuals_late.png)

When reviewing these plots, ask:
- Is the residual distribution centred around zero?
- Does one model have a wider interquartile range?
- Are there long tails or outliers?
- Does error spread change with prediction stage?
- Do the missing REPTree predictions appear in the exported diagnostic?

The later-stage distributions are generally tighter, but the REPTree missing-output issue becomes more frequent in the late stage. An apparently good aggregate MAE should not hide a data-output failure mode.

## 7.3 Error by grade band: aggregate performance hides structure

![MAE by observed grade band](figures/weka_mae_by_grade_band.png)

The zero-grade band is particularly difficult in early prediction. The pooled analysis contains 114 zero-grade prediction rows (38 zero-grade students × 3 seeds). Early LinearRegression's MAE in this band is 9.237 grade points; early REPTree is 6.861; early RandomForest is 8.509. The late-stage errors are lower, but late REPTree's zero-grade band contains 40 missing predictions scored as zero in the reconstruction. Its apparent MAE of 2.851 is therefore not directly comparable to a band with complete predictions.

For high grades (18–20), the pooled group contains only 54 prediction rows. Small sample sizes can produce unstable band-level values. The correct interpretation is not that a model is definitively “fair” or “unfair” to a grade band; it is that overall MAE alone is insufficient and subgroup counts and missing outputs matter.

## 7.4 Weka REPTree missing predictions — an important caveat

Across 10,665 exported out-of-fold predictions, 54 REPTree rows contain a missing prediction marker (`?`). The count rises by stage: 1 early, 8 intermediate, 45 late. LinearRegression and RandomForest have no missing prediction rows in these exports.

The diagnostic preserves raw missingness. To reproduce Weka's canonical logged MAE/RMSE, the parser assigns a score of 0.0 to a missing prediction. This matches all 27 logged runs to within 0.000072. It is an empirical reconstruction based on these logs; it is not evidence that Weka always defines a missing prediction as zero.

**Why it matters:** the late REPTree score may be influenced by missing outputs. Before recommending REPTree for any practical use, investigate the cause, rerun with a verified Weka build/configuration, and report how missing outputs are handled. Do not silently drop them or treat the reconstructed value as an observed model prediction.

## 7.5 Data limitations

### Population and sample size

The sample has 395 Mathematics records from two Portuguese schools. It is not a representative sample of all Portuguese students, and it certainly does not establish performance on Tunisian students. The school distribution is imbalanced (349 GP vs 46 MS), and some category groups are small.

### Observational data

The data records associations; it is not a randomized experiment. For example, a negative association between absences and grades would not by itself prove that absences caused lower grades. Family education, prior achievement, socioeconomic conditions, school policies, and other variables may be related.

### Measurement and coding

Some fields are self-reported or coarse categories. Ordinal scales are treated as numeric in the ARFF, preserving source coding, but equal spacing between codes is not guaranteed. The `failures` attribute has special source coding and should not be casually interpreted as a raw count.

### Target and grade context

The final grade is discrete and bounded. The zero-grade group is non-trivial and was retained. Without more source context, we should not relabel those values as missing or invalid.

## 7.6 Model/evaluation limitations

- Only three baseline algorithms were evaluated.
- Hyperparameters were not tuned.
- There was no nested cross-validation for model selection.
- There was no external school/year test set.
- The three-seed standard deviation is not a confidence interval.
- No controlled learning-curve experiment was run.
- No model-specific permutation importance or ablation study was run.
- No subgroup fairness audit was performed.
- No prediction intervals or calibration analysis were performed.
- No live educational deployment or prospective study was performed.

## 7.7 Leakage and prediction timing

G1 and G2 are strong predictors because they are earlier grades in the same subject. They are legitimate only after the relevant assessment. Using them in an early-year prediction would leak future information. The staged design addresses this by creating separate ARFF feature sets.

However, the early/intermediate/late comparison still changes the prediction task itself. The performance increase cannot be attributed to one causal factor or interpreted as a model becoming inherently better; the input information changed.

## 7.8 Fairness, ethics, and responsible use

Student predictions can have consequences if people treat them as objective labels. This experiment has not established fairness across sex, school, address, family context, or other groups. A model may reproduce historical inequalities or behave differently for underrepresented groups.

A responsible system would need external validation, subgroup error analysis with adequate sample sizes, transparent uncertainty, human oversight, a clear purpose, and a process for correcting data errors. It should never use this prototype to punish, exclude, rank, or permanently label students.

## 7.9 What should be improved next?

| Priority | Improvement | What it would answer |
|---|---|---|
| 1 | Investigate REPTree missing predictions and rerun diagnostics | Are the late-stage missing outputs a model/configuration issue? |
| 2 | Obtain a larger, recent, locally relevant dataset | Does the result transfer beyond two Portuguese schools? |
| 3 | Hold out an entire school/year for external evaluation | Does the model generalize to unseen educational contexts? |
| 4 | Define a real prediction timestamp and feature-availability policy | Are all inputs available at the intended moment? |
| 5 | Tune models within nested CV | Can settings improve performance without optimistic evaluation? |
| 6 | Add a controlled learning curve | Would more training data likely improve the models? |
| 7 | Conduct subgroup error/fairness analysis | Are errors systematically different across groups? |
| 8 | Add uncertainty estimates and prediction intervals | How uncertain is an individual estimate? |

## 7.10 Claims we can and cannot make

**We can say:** on this 395-row Mathematics dataset, under the specified Weka 10-fold CV protocol and baseline settings, REPTree had the lowest mean MAE at all three feature stages.

**We can say:** the later-stage scenarios had lower aggregate errors, and G1/G2 have strong descriptive associations with G3.

**We cannot say:** the model causes better academic outcomes, predicts Tunisian students accurately, is fair, is ready for deployment, or identifies which student needs intervention.

**We cannot say:** RandomForest is best overall merely because it has the highest correlation, or that REPTree's missing outputs are inconsequential.


---

## 8. Conclusion and demonstration

## 8.1 Conclusion

EduTrace is a supervised regression study that estimates the final Mathematics grade G3 using the UCI Student Performance Mathematics subset. The dataset contains 395 records and 33 attributes. We audited the data, preserved nominal field types in ARFF, and created three feature-availability stages to avoid using intermediate grades before they exist.

We compared Weka LinearRegression, REPTree, and RandomForest using 10-fold cross-validation with seeds 1, 7, and 42. This produced 27 model-stage-seed evaluations. REPTree achieved the lowest mean MAE at every stage; the RMSE winner varied by stage; RandomForest had the highest correlation at each stage. Prediction errors decreased as G1 and G2 became available, demonstrating how prediction timing affects the task.

The experiment is limited by the small two-school Portuguese sample, internal validation, untuned baselines, and REPTree's missing prediction outputs. It is a research prototype, not a deployed educational decision tool.

## 8.2 Suggested narrative for the oral explanation

A clear story is:

1. **Problem:** estimate a numeric final grade, so we formulate regression.
2. **Data:** 395 Mathematics students, 33 columns, mixed nominal/numeric/ordinal fields, no missing cells or exact duplicates, and 38 zero final grades retained.
3. **Preparation:** preserve categories as nominal in ARFF; create early/intermediate/late inputs by controlling whether G1/G2 are available.
4. **Methods:** compare a linear model, one pruned tree, and a tree ensemble.
5. **Evaluation:** 10-fold cross-validation repeated with three seeds; report MAE, RMSE, correlation.
6. **Results:** REPTree lowest MAE in every stage, but metric winners differ; later information reduces error.
7. **Critical analysis:** inspect residuals and grade bands, disclose missing REPTree predictions, explain generalization and fairness limits.
8. **Conclusion:** useful experimental comparison, but not evidence for automated student decisions.

## 8.3 Weka demonstration: a short, reliable path

The goal is to show the actual Weka setup and artifacts—not to spend the whole presentation waiting for 27 runs.

### Before the demonstration

- Confirm Weka 3.8.7 and Java 21 are installed.
- Have the prepared stage ARFF files available in `experiments/weka/`.
- Open the aggregate results CSV and one raw Weka log.
- Keep the MAE/RMSE/correlation figures and one prediction/residual plot ready.

### Demonstration sequence

1. Open **Weka Explorer** and load `experiments/weka/student-mat-early.arff`.
2. Show the attribute list and explain that G3 is the numeric class (last attribute).
3. Point out that G1 and G2 are absent from the early file. Load the intermediate and late ARFF files if time permits and show how the attribute availability changes.
4. Open the **Classify** tab and select a regression learner. Show the selected classifier and its options: LinearRegression defaults; REPTree with the run seed; RandomForest with 100 trees and automatic feature count.
5. Select **10-fold cross-validation** and explain that each fold is held out once.
6. If running live, execute one model on one stage only. Do not imply that a single live run reproduces the three-seed aggregate.
7. Show the saved aggregate results and explain the MAE/RMSE ranking differences.
8. Show a residual or observed-vs-predicted figure and explain the residual sign convention.

### If the live Weka run fails or takes too long

Use the saved logs and result CSVs. State honestly that you are showing recorded experiment outputs. The saved evidence is more useful than risking the entire demonstration on a live run.

## 8.4 Figures to select for the team deck

These are the most explanatory visuals; the team should select only what fits the time limit:

- Dataset context: `figures/g3_distribution.png`
- Cohort understanding: `figures/student_cohort_profile.png`
- Feature relationships: `figures/g3_numeric_feature_associations.png`
- Leakage/prediction timing: `figures/grade_correlations.png`
- Preparation: stage-availability table/flowchart in Chapter 3
- Results: `figures/weka_mae.png` and `figures/weka_rmse.png`
- Diagnostics: `figures/weka_predictions_late.png`, `figures/weka_residuals_late.png`, `figures/weka_mae_by_grade_band.png`

## 8.5 Likely questions from the instructor

**Why regression?** G3 is numeric; regression preserves grade-point differences.

**Why Mathematics only?** The experiment uses the Mathematics file as one consistent cohort and target. Portuguese is not mixed into it.

**Why no missing-value treatment?** The audit found zero missing cells in the Mathematics CSV.

**Why retain G3=0?** Those are observed source values; there was no justified cleaning rule to remove them.

**Why use ARFF?** It lets us declare nominal fields as categories and numeric fields as numeric for Weka.

**Why remove G1/G2 in early prediction?** They are not available at that point. Including them would leak future assessment information.

**Why use three seeds?** To see how results vary with randomized fold/model seeds; three seeds are a limited sensitivity check, not external validation.

**What does MAE 1.16 mean?** Average absolute prediction error is about 1.16 grade points for the late-stage REPTree evaluation under this protocol.

**Why is RMSE winner different?** RMSE penalizes large errors more strongly than MAE.

**Does correlation 0.90 mean 90% accuracy?** No. It measures association between predictions and observed grades.

**What is the biggest caveat?** Small Portuguese two-school sample, no external validation, and REPTree missing predictions—especially in the late stage.

**Can we use it in Tunisia?** Not without a locally representative dataset and external validation.

## 8.6 Final message

“EduTrace shows that the prediction moment matters as much as the algorithm. REPTree gives the lowest average absolute error in our baseline comparison, but no model wins every metric. The results are specific to this dataset and should motivate better validation—not automated decisions about students.”

## 8.7 Reproducing the Weka evaluation

Open the prepared stage-specific ARFF file in Weka Explorer. Confirm `G3` is selected as the class attribute, choose the required learner under **Classify**, set the documented classifier options, select **10-fold cross-validation**, and run each of the three seeds (1, 7, and 42). Repeat for the early, intermediate, and late feature snapshots. Record MAE, RMSE, and correlation for each run; compare models within the same prediction stage. The saved experiment records and aggregate tables are retained under `experiments/weka/`.

## 8.8 Team preparation checklist

- [ ] Every member can explain why this is regression.
- [ ] Every member knows what the main dataset fields mean.
- [ ] Every member can explain why no imputation or duplicate removal was applied.
- [ ] Every member can explain the three G1/G2 availability stages.
- [ ] Every member can describe the three algorithms and exact options.
- [ ] Every member can explain 10-fold CV, MAE, RMSE, and correlation.
- [ ] Every member knows the actual metric winners.
- [ ] Every member can explain residuals and grade-band diagnostics.
- [ ] Every member can disclose the 54 missing REPTree predictions.
- [ ] Every member can state the generalization, fairness, and deployment limitations.


---

## 9. Reproducibility and verification

### Environment and Weka setup

The experiments use Weka 3.8.7 with Java 21. The dataset is loaded in Weka Explorer from the prepared ARFF files. For each prediction stage, select `G3` as the class attribute, choose LinearRegression, REPTree, or RandomForest, and apply the classifier options documented in Section 4.

### Evaluation procedure in Weka Explorer

1. Open the relevant stage-specific ARFF file in **Preprocess**.
2. Verify the number of attributes and confirm that `G3` is the class attribute.
3. Open **Classify** and select the learner.
4. Enter the documented model options and select **10-fold cross-validation**.
5. Run the evaluation for seeds 1, 7, and 42, recording MAE, RMSE, and correlation.
6. Repeat for all three feature-availability stages and compare results within each stage.

The saved Weka outputs, prediction records, run metadata, and aggregate tables are retained under `experiments/weka/`. Dataset-profile and diagnostic figures are included in `figures/`.

### Verification boundaries

The reported results are tied to the stated Weka version, learner options, feature snapshots, folds, and seeds. Re-running with a different Weka version or configuration may produce different values. The diagnostic parser's missing-prediction-to-zero scoring is an empirical reconstruction that matches the canonical Weka MAE/RMSE values to the printed precision in these logs; it should not be generalized as a universal Weka rule.

## 10. Complete artifact inventory

### Raw and processed data

- `data/raw/student-mat.csv` — Mathematics source data used for all core results.
- `data/raw/student-por.csv` — Portuguese subject source file retained but not included in the Mathematics experiment.
- `data/raw/student.txt` — source attribute dictionary.
- `data/raw/student-merge.R` and `data/raw/student.zip` — original accompanying source materials.
- `data/processed/student-mat.arff` — common Weka representation.

### Weka experiment outputs

- `experiments/weka/student-mat-early.arff`
- `experiments/weka/student-mat-intermediate.arff`
- `experiments/weka/student-mat-late.arff`
- `experiments/weka/early_*.txt`, `intermediate_*.txt`, `late_*.txt` — seed-1 Weka logs.
- `experiments/weka/repeated/seed_7/` and `seed_42/` — repeated-seed logs, metadata, ARFFs, and run result CSVs.
- `experiments/weka/results_all_seeds.csv` — 27 Weka run rows.
- `experiments/weka/results_aggregated.csv` — nine stage/model aggregates.
- `experiments/weka/predictions/seed_{1,7,42}/` — Weka prediction exports used by the diagnostic parser.

### Tables

- `dataset_audit.json`, `descriptive_statistics.csv`
- `numeric_pearson_correlation_matrix.csv`, `numeric_spearman_correlation_matrix.csv`
- `numeric_feature_associations_with_g3.csv`, `categorical_feature_associations_with_g3.csv`
- `python_reference_baselines.csv` (historical Python baseline; not directly comparable with core Weka CV)
- `weka_oof_predictions.csv`, `weka_prediction_diagnostic_metrics.csv`, `weka_prediction_metric_crosscheck.csv`
- `weka_error_by_grade_band.csv`, `weka_missing_prediction_summary.csv`

### Figures

- Cohort and target: `g3_distribution.png`, `student_cohort_profile.png`, `categorical_cohort_profile.png`
- Exploratory relationships: `grade_correlations.png`, `g2_vs_g3.png`, `numeric_correlation_matrix.png`, `g3_numeric_feature_associations.png`, `g3_categorical_associations.png`
- Model metrics: `weka_mae.png`, `weka_rmse.png`, `weka_correlation.png`
- Prediction diagnostics: `weka_predictions_{early,intermediate,late}.png`, `weka_residuals_{early,intermediate,late}.png`, `weka_mae_by_grade_band.png`
- Earlier Python reference plots: `baseline_test_mae.png`, `baseline_test_rmse.png`; these are not the core Weka comparison.

## 11. References

1. Cortez, P. & Silva, A. M. G. (2008). *Using data mining to predict secondary school student performance.* Proceedings of the 5th Future Business Technology Conference.
2. UCI Machine Learning Repository. *Student Performance* dataset, DOI: 10.24432/C5TG7T. https://archive.ics.uci.edu/dataset/320/student+performance
3. Weka 3: https://www.cs.waikato.ac.nz/ml/weka/

## 12. Final scientific interpretation

The experiment supports a narrow conclusion: for this Mathematics dataset, under this specific Weka 3.8.7 repeated 10-fold cross-validation protocol and these baseline configurations, REPTree has the lowest mean MAE at each feature-availability stage. The best RMSE model differs by stage, while RandomForest has the highest correlation. More grade-history information coincides with lower prediction error, but the late-stage model is not an early-warning model. The small two-school Portuguese sample, lack of external validation, absence of tuning/fairness testing, and REPTree missing outputs prevent claims of deployment readiness or generalization to other educational systems.
