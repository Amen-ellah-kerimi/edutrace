# Dataset card — UCI Student Performance (Mathematics)

## Summary

| Field | Description |
|---|---|
| Dataset | Student Performance |
| Repository | UCI Machine Learning Repository, dataset 320 |
| Creator | Paulo Cortez (dataset record) |
| Original research | Cortez & Silva (2008) |
| Subject subset used | Mathematics (`student-mat.csv`) |
| Local rows / columns | 395 / 33 |
| Predictors / target | 32 candidate predictors / numeric `G3` |
| Target range | 0–20 |
| Missing values in selected file | 0 |
| Exact duplicate rows in selected file | 0 |
| License | CC BY 4.0, per current UCI dataset page |
| DOI | [10.24432/C5TG7T](https://doi.org/10.24432/C5TG7T) |

## Intended use in EduTrace

The dataset is used for an academic, offline comparison of regression models that estimate a final Mathematics grade from demographic, family, school, study, lifestyle and prior-grade attributes. The study compares prediction at three points in the school year, based on whether G1 and G2 have become available.

## Not intended for

- Real admissions, grading, disciplinary, funding or placement decisions.
- Ranking or labeling individual students.
- Inferring causal effects of family, social, health or lifestyle characteristics.
- Claiming validity for Tunisian schools, other countries, other subjects, or present-day cohorts without external validation.
- Making early-warning claims using G1 or G2 before those grades exist.

## Collection context

The UCI description says the data concerns secondary education in two Portuguese schools and combines school records with questionnaire attributes. The selected Mathematics subset has 395 observations. A separate Portuguese-subject file is present in the archive; it is not merged into this experiment. The source notes that 382 students appear in both subject datasets, so naive concatenation would create overlapping student records rather than independent examples.

## Target and prediction timing

`G3` is the final grade in the subject. `G1` and `G2` are first- and second-period grades. They are highly associated with G3, but their availability depends on the prediction date. EduTrace therefore reports:

- Early: exclude G1 and G2.
- Intermediate: include G1, exclude G2.
- Late: include G1 and G2.

## Data quality and transformations

- Source CSV delimiter: semicolon.
- Missing cells: none detected in the selected CSV.
- Exact duplicate rows: none detected.
- All 38 rows with `G3 = 0` are retained.
- The ARFF derivative preserves nominal columns as nominal attributes and numeric/ordinal-coded columns as numeric attributes.
- No imputation, row filtering, normalization, scaling, or learned feature selection is applied in the core Weka workflow.
- Stage-specific files remove only G1/G2 according to prediction-time availability.

## Known limitations and risks

The dataset is small, geographically and institutionally narrow, observational, and partly questionnaire-based. Some attributes are coarse ordinal codes. The target reflects a historical grading context. There may be unobserved confounding and distribution shift. A model can reproduce historical patterns without identifying causes or producing fair outcomes for a new population.

## License and attribution

The current UCI dataset record lists Creative Commons Attribution 4.0 International (CC BY 4.0). Any redistribution or adaptation should preserve attribution and comply with the license. Cite the UCI dataset DOI and the original paper; verify the current license record before external redistribution.

**Dataset citation:** Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T.

**Original paper:** Cortez, P., & Silva, A. M. G. (2008). Using data mining to predict secondary school student performance. In *Proceedings of the 5th Annual Future Business Technology Conference*.

**Source page:** https://archive.ics.uci.edu/dataset/320/student-performance

## Local integrity fingerprint

SHA-256 of the current repository copy of `data/raw/student-mat.csv`:

```text
e47f9ee225e1ee6e69b7564e6dac7123e80b8486677fe111f351964cef5dec80
```

This fingerprint identifies the local file used during this documentation pass. Recompute it after downloading or replacing the source file.
