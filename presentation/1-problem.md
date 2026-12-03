# 1 — Problem definition and objectives

> **Purpose of this chapter:** establish exactly what is being predicted, why this is a regression problem, what the assignment expects, and what counts as a valid result.

## 1.1 The question we are investigating

The project studies whether information available about a secondary-school student can be used to estimate their **final Mathematics grade, G3**, on the dataset's 0–20 scale.

Formally, each record contains a feature vector \(x_i\) and an observed final grade \(y_i=G3_i\). We want to learn a function \(f\) from historical examples so that:

\[
\widehat{G3}_i=f(x_i),\qquad e_i=\widehat{G3}_i-G3_i
\]

The project is not simply “predict whether a student passes”. It estimates a numerical outcome and measures the size and direction of grade-point errors.

## 1.2 Why this problem matters

A grade estimate can help investigate patterns in academic performance and the information available at different points in a school year. In a real educational setting, an early estimate might be used to prompt a teacher to review a student's situation. That possibility also creates risk: a model can be wrong, can reflect the biases of its training sample, and can be mistaken for an objective judgment.

For that reason, EduTrace is an **offline academic experiment**. It does not recommend interventions, rank students, or make decisions about them. The model output is a prediction to analyse, not a label of a student's ability or potential.

## 1.3 Why regression rather than classification?

The target G3 is already numeric. Regression preserves the difference between grades. A prediction of 12 for an observed grade of 13 is one point away; a prediction of 4 is nine points away. MAE and RMSE retain this information.

A pass/fail classifier would require a threshold and would collapse all grades on either side into the same class. The threshold is a policy decision that is not needed for the chosen task. Project 4 allows numeric grade prediction, so we chose regression and did not invent a pass threshold.

## 1.4 Objectives and measurable outputs

1. **Understand the cohort:** audit the Mathematics dataset, describe the target distribution, inspect attribute types, and quantify descriptive associations.
2. **Prepare valid inputs:** convert the semicolon-separated CSV into ARFF while preserving nominal fields; create feature sets that reflect when G1 and G2 become available.
3. **Compare model families:** evaluate LinearRegression, REPTree, and RandomForest using the same stage/seed/fold protocol.
4. **Measure error:** report MAE and RMSE in grade points and correlation as a supplementary measure.
5. **Inspect failure modes:** analyse out-of-fold predictions, residuals, grade-band errors, and missing Weka predictions.
6. **State limits:** distinguish internal validation from external generalization and prediction from causation.

## 1.5 The central experimental question: when is the prediction made?

G1 and G2 are earlier Mathematics grades. They are powerful predictors of G3, but they do not exist at the beginning of the year. A model that uses them must be described as a later-stage estimate.

We therefore define three distinct information snapshots:

| Scenario | Available grade history | Predictors | Practical interpretation |
|---|---|---:|---|
| Early | Neither G1 nor G2 | 30 | Estimate before either period grade is available |
| Intermediate | G1 only | 31 | Estimate after the first-period grade |
| Late | G1 and G2 | 32 | Estimate after the second-period grade |

![G1 and G2 are strongly associated with the final grade](../figures/grade_correlations.png)

The three scenarios answer different operational questions. Their metrics should not be read as a pure algorithm comparison with identical information: later scenarios are easier partly because they contain more direct academic history.

## 1.6 What success looks like

A successful project is not one that claims “AI predicts students perfectly”. It is one that:

- uses the correct target and valid features for each prediction moment;
- evaluates models consistently;
- explains why metric rankings differ;
- shows actual data and prediction evidence;
- acknowledges missing predictions and dataset limitations;
- avoids claims that the experiment cannot support.

## 1.7 Expected questions and defensible answers

**Why G3?** It is the final Mathematics grade and the numeric outcome selected for Project 4.

**Why not pass/fail?** Regression preserves grade-point differences and avoids an arbitrary threshold.

**Is the late model an early-warning model?** No. It uses G1 and G2, which are only available after those assessments.

**Can a teacher use this to decide a student's future?** No. The study is a small, internally validated prototype using a Portuguese dataset; it is not externally validated or approved for decisions.

**What is the main research question?** How do three regression algorithms behave as more academic-history information becomes available?

## Evidence to show

- Target distribution: `../figures/g3_distribution.png`
- Grade-history relationship: `../figures/grade_correlations.png`
- Full project narrative: [`../report.md`](../report.md)
