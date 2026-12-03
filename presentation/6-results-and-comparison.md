# 6 — Results, model comparison, and interpretation

> **Purpose of this chapter:** show the actual scores, compare all algorithms under every stage and metric, interpret the graphs, and avoid reducing the findings to a single “winner”.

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

![Weka MAE comparison across stages](../figures/weka_mae.png)

**What the graph shows:** all models improve as G1 and then G2 become available. REPTree has the lowest mean MAE at all three stages:
- Early: 3.1153 grade points.
- Intermediate: 1.9707 grade points.
- Late: 1.1647 grade points.

This means REPTree is the best of these baselines when the criterion is average absolute error. It does not mean every individual REPTree prediction is best, nor that the model is ready for real student decisions.

## 6.3 RMSE — sensitivity to large misses

![Weka RMSE comparison across stages](../figures/weka_rmse.png)

The RMSE winner changes:
- Early: RandomForest, 4.1208.
- Intermediate: REPTree, 2.7752.
- Late: LinearRegression, 2.0015.

This differs from MAE because RMSE penalizes large residuals more heavily. The late-stage LinearRegression result has slightly higher MAE than REPTree but lower RMSE, indicating that the distribution of its errors differs—particularly in its larger errors. This is exactly why we report both metrics.

## 6.4 Correlation — trend agreement, not accuracy

![Weka prediction correlation comparison](../figures/weka_correlation.png)

RandomForest has the highest mean correlation at each stage (0.4420, 0.8045, 0.9010). It does **not** have the lowest MAE at any stage in this experiment. High correlation means predictions tend to move with observed grades; it does not guarantee small grade-point errors or calibration.

## 6.5 How much does prediction timing change MAE?

Using the REPTree means as an illustrative within-model comparison:
- Early → Intermediate: MAE decreases from 3.1153 to 1.9707, a reduction of about 36.7%.
- Intermediate → Late: MAE decreases from 1.9707 to 1.1647, a further reduction of about 40.9%.
- Early → Late: MAE decreases by about 62.6%.

These are descriptive differences between the feature-availability scenarios, not causal effects of adding one grade. The later feature sets contain more direct information about the same subject's achievement.

## 6.6 Out-of-fold prediction scatter plots

Each point is an out-of-fold prediction from Weka cross-validation. The dashed diagonal represents perfect agreement (`predicted = observed`). Points farther from the diagonal have larger absolute error.

![Early-stage observed versus predicted](../figures/weka_predictions_early.png)

![Intermediate-stage observed versus predicted](../figures/weka_predictions_intermediate.png)

![Late-stage observed versus predicted](../figures/weka_predictions_late.png)

The early plot has much wider dispersion around the ideal line. Intermediate and late predictions cluster more tightly around it, consistent with the aggregate MAE/RMSE improvements. The figures pool predictions from three repeated seeds on the same 395 students; they are not 10,665 distinct students.

## 6.7 Residual analysis

Residual is defined as:

\[
r_i=\hat y_i-y_i
\]

- Positive residual: model over-predicted the observed final grade.
- Negative residual: model under-predicted the observed final grade.
- Residual near zero: prediction was close to the observed grade.

![Early-stage residual distributions](../figures/weka_residuals_early.png)

![Intermediate-stage residual distributions](../figures/weka_residuals_intermediate.png)

![Late-stage residual distributions](../figures/weka_residuals_late.png)

A residual distribution centred near zero is desirable, but spread and tails matter too. A compact central box with long tails means most errors may be moderate while some students have much larger misses. Compare the stages: the spread contracts as grade-history information becomes available.

## 6.8 Error by observed grade band

![Mean absolute error by observed G3 band](../figures/weka_mae_by_grade_band.png)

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
