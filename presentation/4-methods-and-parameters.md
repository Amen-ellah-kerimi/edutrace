# 4 — Methods, algorithms, and parameters

> **Purpose of this chapter:** explain what each model learns, why the algorithms are suitable for numeric prediction, what exact Weka configuration was used, and what the experiment does not claim.

## 4.1 Why compare multiple model families?

A single model score cannot tell us whether the result depends on a linear relationship, nonlinear thresholds, or an ensemble of trees. We selected three regression learners that represent distinct modelling strategies:

1. **LinearRegression:** parametric linear baseline.
2. **REPTree:** a single pruned decision tree.
3. **RandomForest:** an ensemble of randomized decision trees.

All three are appropriate for a numeric target such as G3. They are also among the methods suggested by the course's Project 4 brief.

## 4.2 LinearRegression — global additive relationship

A linear model predicts a value from a weighted sum of its inputs:

\[
\hat y=\beta_0+\beta_1x_1+\cdots+\beta_px_p
\]

The training procedure estimates coefficients that minimize squared residual error subject to Weka's implementation and options. Each coefficient represents a conditional contribution under the model's assumptions, not a causal effect.

**Strengths:** useful baseline; relatively compact; coefficients can help inspect direction and scale of the fitted relationship.

**Weaknesses:** the form may be too simple when the relationship changes across grade ranges or when attributes interact. Correlated predictors can also make coefficient estimates harder to interpret.

**Why include it?** It tells us how far a straightforward linear approach can go before using nonlinear tree structures.

## 4.3 REPTree — interpretable threshold rules

REPTree builds a decision tree for numeric prediction. Internal nodes split observations according to attribute values; each leaf provides a numeric prediction. The learner uses reduced-error pruning to remove branches that do not help on its pruning procedure.

A simplified example of a tree rule is:

```text
if failures <= threshold:
    if studytime <= threshold:
        predict leaf mean
    else:
        predict another leaf mean
else:
    predict a different leaf mean
```

This is an illustration of the tree concept, not a claim that these exact splits occur in our fitted tree.

**Strengths:** can express nonlinear thresholds and interactions without requiring us to specify them in advance; one tree is easier to explain than an ensemble.

**Weaknesses:** a single tree can be unstable; small changes in the training folds may change its splits; pruning and leaf-size choices influence bias/variance.

**Why include it?** It is a strong, interpretable nonlinear baseline and is explicitly suggested in the assignment.

## 4.4 RandomForest — averaging many randomized trees

RandomForest trains multiple decision trees using randomized training samples and randomized candidate features, then combines their predictions (averaging for regression). Individual trees can vary, while averaging can reduce variance.

**Strengths:** captures nonlinearities and interactions; averaging often makes predictions more stable than a single tree.

**Weaknesses:** the ensemble is less directly interpretable; it can require more computation; more trees do not guarantee lower error on every dataset or metric.

**Why include it?** It tests whether an ensemble improves on one pruned tree and a linear baseline.

## 4.5 Exact Weka settings

| Learner | Weka class | Options used | Notes |
|---|---|---|---|
| LinearRegression | `weka.classifiers.functions.LinearRegression` | Weka defaults | No explicit options supplied |
| REPTree | `weka.classifiers.trees.REPTree` | `-S <seed>` | Other settings are Weka defaults; seed matches evaluation seed |
| RandomForest | `weka.classifiers.trees.RandomForest` | `-I 100 -K 0 -S <seed>` | 100 trees; automatic feature count; seed matches evaluation seed |

The seeds are 1, 7, and 42. `-K 0` delegates feature-count selection to Weka's automatic setting. The model settings were **not tuned** by grid search, random search, or nested validation. These are baseline configurations, not proven optimal hyperparameters.

## 4.6 Why the same protocol matters

The comparison is meaningful only if each algorithm sees the same stage-specific input and is evaluated under the same fold-seed setup. The experiment runner sets the same number of folds and seed for the three models in a given run. REPTree and RandomForest internal random seeds are aligned to that run seed.

The data stage is intentionally different across early/intermediate/late; within a stage, the comparison is controlled.

## 4.7 Complexity versus performance: what the results show

The model with the most trees is not the automatic winner. REPTree has the lowest mean MAE at all three stages. RandomForest has the highest correlation at all three stages, but not the lowest MAE or RMSE in every stage. LinearRegression achieves the lowest late-stage RMSE.

This is a useful finding: the relationship between features and G3 is not summarized by “more complex is always better”. The best choice depends on the error measure and the prediction time.

![Mean MAE by stage and model](../figures/weka_mae.png)

## 4.8 What was not done

- No hyperparameter search.
- No feature-selection method.
- No manual one-hot encoding pipeline.
- No normalization/standardization experiment.
- No ensemble stacking or boosting.
- No claim of causal interpretation from model coefficients or tree splits.

These are possible extensions, not hidden steps in the current work.

## Reproduction references

- Weka version: 3.8.7
- Evaluation interface: Weka Explorer, Classify panel
- Saved configurations and run outputs: `experiments/weka/`
- Per-run logs: `experiments/weka/` and `experiments/weka/repeated/`
- Run metadata: `experiments/weka/run_metadata.txt`
- Aggregate metrics: `experiments/weka/results_aggregated.csv`
