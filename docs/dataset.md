# Dataset and target definition

For provenance, intended use, license, checksum and limitations, see the [dataset card](dataset_card.md).

## Source
UCI Student Performance dataset (Cortez & Silva, 2008):
https://archive.ics.uci.edu/dataset/320/student+performance

The archive contains:
- student-mat.csv: Mathematics, 395 records.
- student-por.csv: Portuguese, 649 records.
- student.txt: the source attribute descriptions.

The source notes that 382 students occur in both subject files. Therefore, these files must not be naively concatenated and treated as independent student observations. EduTrace uses Mathematics as its primary dataset; Portuguese is reserved for a separate optional replication.

## Prediction target
G3 is the final subject grade, integer scale 0–20. This is treated as a regression target. A pass/fail classification variant is not part of the primary study and would require an explicitly justified threshold.

## Complete attribute inventory
The dataset has 33 attributes: 32 candidate predictors plus G3.

| Attribute | Meaning | Type / interpretation |
|---|---|---|
| school | Student's school (GP or MS) | Nominal, binary |
| sex | Student's sex (F or M) | Nominal, binary |
| age | Student age | Numeric, 15–22 in source description |
| address | Home address type (urban/rural) | Nominal, binary |
| famsize | Family size (LE3/GT3) | Nominal, binary |
| Pstatus | Parents' cohabitation status | Nominal, binary |
| Medu | Mother's education | Ordinal, 0–4 |
| Fedu | Father's education | Ordinal, 0–4 |
| Mjob | Mother's job | Nominal |
| Fjob | Father's job | Nominal |
| reason | Reason for choosing school | Nominal |
| guardian | Student's guardian | Nominal |
| traveltime | Home-to-school travel time | Ordinal, 1–4 |
| studytime | Weekly study time | Ordinal, 1–4 |
| failures | Past class failures | Numeric-coded count/category |
| schoolsup | Extra educational support | Nominal, yes/no |
| famsup | Family educational support | Nominal, yes/no |
| paid | Extra paid classes in the subject | Nominal, yes/no |
| activities | Extracurricular activities | Nominal, yes/no |
| nursery | Attended nursery school | Nominal, yes/no |
| higher | Wants higher education | Nominal, yes/no |
| internet | Internet access at home | Nominal, yes/no |
| romantic | In a romantic relationship | Nominal, yes/no |
| famrel | Quality of family relationships | Ordinal, 1–5 |
| freetime | Free time after school | Ordinal, 1–5 |
| goout | Going out with friends | Ordinal, 1–5 |
| Dalc | Workday alcohol consumption | Ordinal, 1–5 |
| Walc | Weekend alcohol consumption | Ordinal, 1–5 |
| health | Current health status | Ordinal, 1–5 |
| absences | Number of school absences | Numeric count |
| G1 | First-period grade | Numeric, 0–20 |
| G2 | Second-period grade | Numeric, 0–20 |
| G3 | Final grade (target) | Numeric, 0–20 |

The source's attribute file contains a numbering typo around G1/G2/G3; the CSV header is authoritative for actual column names.

## Prediction timing and feature availability
- **Early prediction:** all candidate predictors except G1 and G2.
- **Intermediate prediction:** early predictors plus G1.
- **Late prediction:** early predictors plus G1 and G2.

G1 and G2 are legitimate for a prediction made after those grades exist, but must be excluded from a genuine early-prediction claim. Their inclusion is not inherently leakage; availability depends on the intended prediction time.

## Initial feature groups
These are working analytical groups; we may revise them after inspecting the data and defending their meaning.

| Group | Attributes | Rationale |
|---|---|---|
| School/demographic | school, sex, age, address | Basic student and institutional context |
| Family | famsize, Pstatus, Medu, Fedu, Mjob, Fjob, guardian, famrel | Household and family context |
| School choice/support | reason, traveltime, schoolsup, famsup, paid, activities, nursery, higher, internet | School access, choices and support |
| Study/academic history | studytime, failures, absences | Study behavior and prior academic difficulty |
| Social/lifestyle/health | romantic, freetime, goout, Dalc, Walc, health | Contextual behavioral indicators |
| Intermediate grades | G1, G2 | Academic progress available at later prediction stages |
| Target | G3 | Final Mathematics grade |

Do not treat ordinal codes as automatically continuous measurements. Their meaning and encoding will be considered when choosing models and preprocessing.

## Data-quality checks
The audit checks dimensions, duplicates, missing values, data types, category cardinalities, numeric ranges, grade distributions and descriptive statistics. Do not silently impute or remove observations: any such choice must be justified and recorded.

## Limitations to discuss
- Small sample size (395 Mathematics observations).
- Data from two Portuguese secondary schools, not a representative sample of all education systems.
- Observational data: associations do not establish causation.
- Some predictors are self-reported or coarse categorical measures.
- Generalization to Tunisian students or other curricula cannot be assumed.
