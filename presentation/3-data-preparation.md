# 3 — Data preparation and feature construction

> **Purpose of this chapter:** explain the actual transformation pipeline, what changed between raw and Weka-ready data, what was deliberately left unchanged, and how we prevented prediction-time leakage.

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

The source ARFF attribute order places G1 at position 31, G2 at 32, and G3 at 33 (Weka attribute positions are 1-based). In Weka Explorer, apply the `Remove` filter to create the three prediction snapshots:

- **Early:** remove attributes 31 and 32 (`G1`, `G2`). The resulting dataset has 30 predictors + G3.
- **Intermediate:** remove attribute 32 (`G2`). The resulting dataset has 31 predictors + G3.
- **Late:** keep both G1 and G2. The resulting dataset has 32 predictors + G3.

G3 is never an input predictor. Select `G3` as the class attribute in Weka for all three files.

| Stage | Removed | Kept grade-history inputs | Total attributes including G3 |
|---|---|---|---:|
| Early | G1, G2 | None | 31 |
| Intermediate | G2 | G1 | 32 |
| Late | None | G1, G2 | 33 |

![Grade-history relationships motivating staged availability](../figures/grade_correlations.png)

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

## Prepared data and artifacts

The source CSV is represented in ARFF format for Weka Explorer. The three stage-specific ARFF files preserve `G3` as the class attribute and differ only in the availability of G1 and G2.
- Raw input: `data/raw/student-mat.csv`
- Common ARFF: `data/processed/student-mat.arff`
- Stage ARFF files: `experiments/weka/student-mat-early.arff`, `student-mat-intermediate.arff`, `student-mat-late.arff`
- Audit: `experiments/weka/results/tables/dataset_audit.json`
