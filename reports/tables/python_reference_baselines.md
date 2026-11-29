# First Python reference baseline results

## Experimental setup
- Dataset: UCI Mathematics, 395 rows.
- Split: fixed 80/20 train/test split, random seed 42.
- Model selection estimate: 5-fold shuffled CV on the training partition.
- Same split and folds reused for all models and prediction stages.
- Categorical predictors one-hot encoded inside each pipeline; numeric/ordinal attributes passed through.
- Models: LinearRegression, DecisionTreeRegressor (tree-family proxy only), RandomForestRegressor (100 trees).

**Important:** scikit-learn DecisionTreeRegressor is not Weka REPTree. These results are exploratory Python reference baselines, not the final Weka comparison.

## Test-set results

| Stage | Model | MAE | RMSE | R² |
|---|---|---:|---:|---:|
| early | LinearRegression | 3.395 | 4.196 | 0.141 |
| early | DecisionTree_proxy_not_REPTree | 3.595 | 4.784 | -0.116 |
| early | RandomForest_100 | 2.998 | 3.795 | 0.298 |
| intermediate | LinearRegression | 2.272 | 2.898 | 0.591 |
| intermediate | DecisionTree_proxy_not_REPTree | 2.215 | 3.343 | 0.455 |
| intermediate | RandomForest_100 | 1.633 | 2.378 | 0.724 |
| late | LinearRegression | 1.647 | 2.378 | 0.724 |
| late | DecisionTree_proxy_not_REPTree | 1.278 | 2.341 | 0.733 |
| late | RandomForest_100 | 1.192 | 1.996 | 0.806 |

## Initial interpretation

1. All three model families improve substantially as intermediate grades become available. This is expected because G1/G2 directly summarize prior academic performance.
2. On the early-prediction scenario, Random Forest is the strongest of these initial Python references by test MAE. The task is materially harder without G1/G2.
3. On the intermediate and late scenarios, the tree-based references outperform the linear baseline on this one split, but this is not yet enough evidence to declare a universally best model.
4. The late scenario has the lowest errors, but it answers a different practical question: prediction after both intermediate grades are known.
5. These are one-split test estimates. Treat them as preliminary until exact Weka models are evaluated and robustness is checked.

## Next experiments
- Run the required Weka LinearRegression, REPTree and RandomForest models with the same prediction stages.
- Compare CV variability and inspect errors for the G3 = 0 group.
- Perform feature-group ablation on the early scenario.
- Only then tune a small number of model-specific hyperparameters.

Figures: baseline_test_mae.png and baseline_test_rmse.png.
