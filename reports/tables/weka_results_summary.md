# Weka regression results — repeated baseline comparison

## Experimental setup

- Dataset: UCI Student Performance Mathematics, 395 observations.
- Target: numeric final grade `G3` (0–20).
- Weka: 3.8.7.
- Java: OpenJDK 21.0.13.1.
- Evaluation: 10-fold cross-validation repeated with seeds 1, 7 and 42.
- Each seed uses the same folds for all three classifiers within a prediction stage.
- Models: LinearRegression (defaults), REPTree (seed matches CV seed), RandomForest (100 trees, automatic feature count, seed matches CV seed).
- Metrics: MAE and RMSE in grade points; correlation coefficient is supplementary.
- No hyperparameter tuning was performed.

Values below are mean ± sample standard deviation across the three cross-validation runs.

## Results

| Prediction stage | Model | MAE ↓ | RMSE ↓ | Correlation ↑ |
|---|---|---:|---:|---:|
| Early (no G1/G2) | LinearRegression | 3.4191 ± 0.0383 | 4.4717 ± 0.0198 | 0.3041 |
| Early (no G1/G2) | REPTree | **3.1153 ± 0.0444** | 4.1703 ± 0.0394 | 0.4273 |
| Early (no G1/G2) | RandomForest | 3.1326 ± 0.0019 | **4.1208 ± 0.0130** | **0.4420** |
| Intermediate (+ G1) | LinearRegression | 2.0745 ± 0.0194 | 2.8207 ± 0.0088 | 0.7890 |
| Intermediate (+ G1) | **REPTree** | **1.9707 ± 0.0680** | **2.7752 ± 0.0557** | 0.7979 |
| Intermediate (+ G1) | RandomForest | 2.1779 ± 0.0369 | 2.9928 ± 0.0112 | **0.8045** |
| Late (+ G1, G2) | LinearRegression | 1.2856 ± 0.0187 | **2.0015 ± 0.0032** | 0.8995 |
| Late (+ G1, G2) | **REPTree** | **1.1647 ± 0.0141** | 2.0817 ± 0.1170 | 0.8925 |
| Late (+ G1, G2) | RandomForest | 1.4970 ± 0.0109 | 2.1793 ± 0.0123 | **0.9010** |

Machine-readable outputs:
- [Per-seed results](../../experiments/weka/results_all_seeds.csv)
- [Aggregated results](../../experiments/weka/results_aggregated.csv)
- [Seed 1 raw results](../../experiments/weka/results.csv)
- Full Weka output is stored in the adjacent per-model text files and the repeated/seed folders.

## Interpretation

1. **Prediction timing is the strongest practical factor.** Error decreases as G1 and G2 become available. These grades summarize academic progress and are strongly associated with G3.
2. **Early prediction is harder.** REPTree has the lowest mean MAE (3.1153), while RandomForest has the lowest mean RMSE (4.1208). The model rankings are close, so we should not overstate a winner.
3. **REPTree performs best by MAE after G1 and G2 become available.** Its mean MAE is 1.9707 in the intermediate stage and 1.1647 in the late stage.
4. **The late-stage winner depends on the metric.** REPTree has the lowest MAE, while LinearRegression has the lowest RMSE. RandomForest has the highest correlation but not the lowest errors.
5. **More complex is not automatically better.** RandomForest does not dominate every stage or metric on this small dataset.
6. **Variability is generally modest across the three seeds.** The largest standard deviation in this table is the late-stage REPTree RMSE (0.1170), which deserves cautious interpretation.

## Important interpretation and limitations

- Three repeated 10-fold CV runs are more informative than one seed, but are not an untouched external test set and do not establish generalization to other schools.
- The 38 observations with G3 = 0 were retained.
- The Mathematics dataset has only 395 observations and comes from two Portuguese secondary schools.
- The dataset is observational. Predictive associations do not show that a particular family, social or lifestyle factor causes a grade outcome.
- The late scenario is a prediction made after G2 is known; it should not be described as an early-warning model.
- Do not compare these Weka cross-validation values directly against the earlier Python 80/20 holdout values. The validation protocols differ.

## Next experiments

- Inspect fold-level errors and predictions for the G3 = 0 group.
- If time permits, perform a small, controlled hyperparameter comparison without using evaluation folds as an informal test set.
- Prepare the presentation around the prediction-timing result, model comparison and limitations.
