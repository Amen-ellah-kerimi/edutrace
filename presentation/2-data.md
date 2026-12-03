# 2 — Data understanding and exploratory study

> **Purpose of this chapter:** demonstrate that we understand the source, population, schema, variable types, target distribution, and relationships—not just the fact that a CSV has 395 rows.

## 2.1 Source and provenance

EduTrace uses the **Mathematics subset** (`student-mat.csv`) of the UCI Student Performance dataset by Paulo Cortez and Alice Maria Gonçalves Silva (2008).

- UCI dataset page: https://archive.ics.uci.edu/dataset/320/student+performance
- Source file: `data/raw/student-mat.csv`
- Supporting attribute dictionary: [`data/raw/student.txt`](../data/raw/student.txt)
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

![Selected categorical cohort composition](../figures/categorical_cohort_profile.png)

The Mathematics sample is not evenly balanced across every category. Examples from the audit:

- School GP: 349 students; MS: 46.
- Female: 208; male: 187.
- Urban address: 307; rural: 88.
- Mother is recorded as guardian: 273; father: parents of 90? (see source counts in `descriptive_statistics.csv`); other: remaining records.

The sample is therefore not a balanced national survey. An aggregate metric can hide performance differences across subgroups, and the small MS group is one reason not to overinterpret subgroup patterns.

![Student cohort profile: age, absences, study time, and past failures](../figures/student_cohort_profile.png)

The profile shows several useful properties:
- Ages range from 15 to 22, with mean age 16.696 and median 17.
- Absences are right-skewed: mean 5.709, median 4, standard deviation 8.003, maximum 75. A few high-absence records create a long tail.
- Weekly study-time category 2 (2–5 hours) is the most common (198 students); category 1 is 105, category 3 is 65, category 4 is 27.
- The `failures` field is concentrated at zero (312 records); the observed values are 0, 1, 2, and 3. The source dictionary describes a capped category scheme, so do not interpret it as an unrestricted count of every failure over a student’s full history.

## 2.4 Target: final Mathematics grade G3

![Distribution of final Mathematics grades](../figures/g3_distribution.png)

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

![Numeric and ordinal-coded feature associations with G3](../figures/g3_numeric_feature_associations.png)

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

![Full numeric Pearson correlation matrix](../figures/numeric_correlation_matrix.png)

The matrix includes numeric and ordinal-coded variables. For example, G1 and G2 correlate at 0.852. Predictor intercorrelation can indicate overlapping information, but the matrix alone does not prove multicollinearity has harmed any particular model.

## 2.7 Nominal associations with G3

Nominal fields must not be assigned arbitrary integers and then treated as ordered measurements. Instead, the exploratory script uses **eta-squared**: the between-category share of observed G3 variance for each nominal field.

![Nominal feature associations with G3](../figures/g3_categorical_associations.png)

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
- Dataset audit tables, descriptive statistics, correlation tables, and cohort-profile figures in the repository
