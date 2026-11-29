# Model cards

These cards describe the three completed Weka model families. All are evaluated for the same target and feature-availability stages. They are offline research baselines, not deployable artifacts.

## Shared context

- Dataset: UCI Mathematics subset, 395 observations.
- Target: numeric G3 grade, 0–20.
- Validation: 10-fold CV, seeds 1, 7 and 42.
- Metrics: MAE, RMSE, correlation coefficient.
- No hyperparameter tuning; no external test set.
- No saved deployable model artifact is currently provided.

## LinearRegression

**Implementation:** `weka.classifiers.functions.LinearRegression`  
**Configuration:** Weka defaults.  
**Learning behavior:** estimates a linear combination of predictors, minimizing squared error under the implementation's regression procedure. Weka handles nominal attributes through its internal representation.  
**Strengths:** compact baseline, coefficients can be inspected, relatively simple.  
**Limitations:** linear functional form may not capture thresholds and interactions; coefficients are not causal effects and may be sensitive to correlated predictors.  
**Results:** see [evaluation table](../evaluation.md).

## REPTree

**Implementation:** `weka.classifiers.trees.REPTree`  
**Configuration:** Weka defaults; random seed set to the corresponding experiment seed (`-S`).  
**Learning behavior:** builds a regression decision tree by recursively selecting splits that reduce prediction error, then uses reduced-error pruning to control tree complexity.  
**Strengths:** can represent nonlinear thresholds and interactions; individual tree structure can be inspected.  
**Limitations:** a single tree can be unstable; pruning and split decisions depend on the data and randomization; a tree is not a causal explanation.  
**Results:** lowest mean MAE in all three stages in this experiment; RMSE winner depends on stage.

## RandomForest

**Implementation:** `weka.classifiers.trees.RandomForest`  
**Configuration:** 100 trees (`-I 100`), automatic feature count (`-K 0`), random seed set to corresponding experiment seed (`-S`).  
**Learning behavior:** trains an ensemble of randomized decision trees and averages their numeric predictions.  
**Strengths:** can capture nonlinear patterns and interactions; averaging can reduce variance relative to a single tree.  
**Limitations:** less transparent than a single tree; more computation; no guarantee of best performance on a small dataset.  
**Results:** best mean RMSE in the early stage and highest correlation in each stage, but does not minimize MAE/RMSE in every stage.

## Performance summary

| Stage | Model | MAE | RMSE | Correlation |
|---|---|---:|---:|---:|
| Early | LinearRegression | 3.4191 | 4.4717 | 0.3041 |
| Early | REPTree | 3.1153 | 4.1703 | 0.4273 |
| Early | RandomForest | 3.1326 | 4.1208 | 0.4420 |
| Intermediate | LinearRegression | 2.0745 | 2.8207 | 0.7890 |
| Intermediate | REPTree | 1.9707 | 2.7752 | 0.7979 |
| Intermediate | RandomForest | 2.1779 | 2.9928 | 0.8045 |
| Late | LinearRegression | 1.2856 | 2.0015 | 0.8995 |
| Late | REPTree | 1.1647 | 2.0817 | 0.8925 |
| Late | RandomForest | 1.4970 | 2.1793 | 0.9010 |

Values are means across three seeds; standard deviations are in [the full evaluation report](../evaluation.md).

## Intended use / prohibited use

Intended: compare model families in a reproducible course exercise.  
Not intended: individual student decisions, risk scoring, admissions, discipline, or intervention allocation.  
Known gap: no external validation, calibration, subgroup fairness audit, learning curve, feature-importance study or tuned configuration.
