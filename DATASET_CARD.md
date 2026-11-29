# EduTrace dataset card

The project uses the Mathematics subset of the UCI Student Performance dataset (`data/raw/student-mat.csv`). The local file contains 395 rows and 33 columns: 32 candidate predictors and numeric final-grade target `G3` (0–20). The audit found zero missing cells and zero exact duplicate rows. All 38 `G3 = 0` records are retained.

The dataset describes secondary students from two Portuguese schools and combines school records with questionnaire data. It is small, observational, historically situated, and not representative of Tunisian students or other populations by default.

The UCI record lists CC BY 4.0 and DOI [10.24432/C5TG7T](https://doi.org/10.24432/C5TG7T). Cite Cortez (2008) and the original Cortez & Silva (2008) paper. See [the full dataset card](docs/dataset_card.md) and [attribute dictionary](docs/dataset.md).
