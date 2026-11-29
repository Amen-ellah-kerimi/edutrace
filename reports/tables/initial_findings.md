# Initial dataset findings

## Dataset integrity
- Mathematics observations: **395**
- Attributes: **33** (32 candidate predictors and G3 target)
- Exact duplicate rows: **0**
- Missing cells: **0**

## Final-grade distribution
- Mean G3: **10.415**
- Median G3: **11.000**
- Standard deviation: **4.581**
- Minimum / maximum: **0 / 20**
- Students with G3 = 0: **38 (9.6%)**

The zero-grade observations are part of the supplied data and must not be discarded merely because they are unusual. We should inspect their profiles and understand the dataset's grading context before deciding how to treat them.

## Intermediate-grade relationships
Pearson correlations calculated on the full dataset (descriptive only):
- G1 vs G3: **0.801**
- G2 vs G3: **0.905**
- G1 vs G2: **0.852**

These strong associations suggest that prior grades are highly informative for later prediction. They do not establish causation, and they do not mean G1/G2 should be included in an early-prediction model. We will quantify their predictive value using identical held-out splits and explicit prediction stages.

## Immediate implications
1. The dataset is small, so model complexity and validation variance matter.
2. There are no missing cells in this initial file, so imputation is not currently justified.
3. G1 and G2 are strongly correlated with G3 and each other; report early, intermediate and late prediction separately.
4. G3 has a noticeable zero-grade group; evaluate errors by grade range as well as overall MAE/RMSE.

## Figures
- reports/figures/g3_distribution.png
- reports/figures/grade_correlations.png
- reports/figures/g2_vs_g3.png

These are descriptive analyses, not final model-performance results.
