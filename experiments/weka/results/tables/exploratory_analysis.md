# Exploratory dataset analysis

## Scope and interpretation

This report analyzes the 395 Mathematics records in `data/raw/student-mat.csv`. It is descriptive exploration, not a causal study and not a feature-selection procedure. All association scores below use the full dataset; they must not be presented as validation-fold model importance.

## Correlation matrix

The full Pearson matrix is available as `numeric_pearson_correlation_matrix.csv` and `numeric_correlation_matrix.png`. A Spearman matrix is also provided. The numeric matrix includes ordinal-coded fields such as studytime, famrel and health; Pearson treats their codes as equally spaced, so Spearman is included as a rank-based sensitivity view. Nominal categories are intentionally excluded rather than assigned arbitrary integer codes.

## Numeric and ordinal-coded associations with G3

| Feature | Pearson r | Spearman rho |
|---|---:|---:|
| G2 | 0.905 | 0.957 |
| G1 | 0.801 | 0.878 |
| failures | -0.360 | -0.361 |
| Medu | 0.217 | 0.225 |
| age | -0.162 | -0.173 |
| Fedu | 0.152 | 0.170 |
| goout | -0.133 | -0.166 |
| Dalc | -0.055 | -0.121 |

The grade-history variables dominate the association ranking. This is expected: G1 and G2 are earlier assessments of the same subject and become available only at later prediction times. Their high association motivates the three-stage design; it does not justify including them in the early model.

## Nominal feature associations

For nominal variables, eta-squared summarizes the share of observed G3 variance associated with group membership. It is a descriptive effect-size summary, not a causal effect and not a substitute for properly validated predictive importance.

| Feature | Eta-squared | Groups |
|---|---:|---:|
| Mjob | 0.037 | 5 |
| higher | 0.033 | 2 |
| romantic | 0.017 | 2 |
| reason | 0.016 | 4 |
| Fjob | 0.013 | 5 |

## Generated artifacts

- `figures/numeric_correlation_matrix.png` — full Pearson matrix.
- `figures/g3_numeric_feature_associations.png` — numeric/ordinal rank associations with G3.
- `figures/g3_categorical_associations.png` — nominal-feature eta-squared summaries.
- `experiments/weka/results/tables/numeric_pearson_correlation_matrix.csv` and `numeric_spearman_correlation_matrix.csv`.
- `experiments/weka/results/tables/numeric_feature_associations_with_g3.csv` and `categorical_feature_associations_with_g3.csv`.

## Cautions

- Correlation does not imply causation.
- Correlations among predictors can indicate redundancy or multicollinearity; they do not alone prove harm to a model.
- Ordinal codes are not guaranteed to be interval-scaled.
- Small category groups can produce unstable descriptive summaries.
- These full-data summaries are for understanding the dataset, not selecting features based on cross-validation outcomes.
