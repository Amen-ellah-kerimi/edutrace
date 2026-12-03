# 8 — Conclusion, Weka demonstration, and team readiness

> **Purpose of this chapter:** turn the technical study into a coherent explanation and a reproducible demonstration. The team will create its own slides from this briefing; this document is not a slide deck.

## 8.1 Conclusion

EduTrace is a supervised regression study that estimates the final Mathematics grade G3 using the UCI Student Performance Mathematics subset. The dataset contains 395 records and 33 attributes. We audited the data, preserved nominal field types in ARFF, and created three feature-availability stages to avoid using intermediate grades before they exist.

We compared Weka LinearRegression, REPTree, and RandomForest using 10-fold cross-validation with seeds 1, 7, and 42. This produced 27 model-stage-seed evaluations. REPTree achieved the lowest mean MAE at every stage; the RMSE winner varied by stage; RandomForest had the highest correlation at each stage. Prediction errors decreased as G1 and G2 became available, demonstrating how prediction timing affects the task.

The experiment is limited by the small two-school Portuguese sample, internal validation, untuned baselines, and REPTree's missing prediction outputs. It is a research prototype, not a deployed educational decision tool.

## 8.2 Suggested narrative for the oral explanation

A clear story is:

1. **Problem:** estimate a numeric final grade, so we formulate regression.
2. **Data:** 395 Mathematics students, 33 columns, mixed nominal/numeric/ordinal fields, no missing cells or exact duplicates, and 38 zero final grades retained.
3. **Preparation:** preserve categories as nominal in ARFF; create early/intermediate/late inputs by controlling whether G1/G2 are available.
4. **Methods:** compare a linear model, one pruned tree, and a tree ensemble.
5. **Evaluation:** 10-fold cross-validation repeated with three seeds; report MAE, RMSE, correlation.
6. **Results:** REPTree lowest MAE in every stage, but metric winners differ; later information reduces error.
7. **Critical analysis:** inspect residuals and grade bands, disclose missing REPTree predictions, explain generalization and fairness limits.
8. **Conclusion:** useful experimental comparison, but not evidence for automated student decisions.

## 8.3 Weka demonstration: a short, reliable path

The goal is to show the actual Weka setup and artifacts—not to spend the whole presentation waiting for 27 runs.

### Before the demonstration

- Confirm Weka 3.8.7 and Java 21 are installed.
- Have the prepared stage ARFF files available in `experiments/weka/`.
- Open the aggregate results CSV and one raw Weka log.
- Keep the MAE/RMSE/correlation figures and one prediction/residual plot ready.

### Demonstration sequence

1. Open **Weka Explorer** and load `experiments/weka/student-mat-early.arff`.
2. Show the attribute list and explain that G3 is the numeric class (last attribute).
3. Point out that G1 and G2 are absent from the early file. Load the intermediate and late ARFF files if time permits and show how the attribute availability changes.
4. Open the **Classify** tab and select a regression learner. Show the selected classifier and its options: LinearRegression defaults; REPTree with the run seed; RandomForest with 100 trees and automatic feature count.
5. Select **10-fold cross-validation** and explain that each fold is held out once.
6. If running live, execute one model on one stage only. Do not imply that a single live run reproduces the three-seed aggregate.
7. Show the saved aggregate results and explain the MAE/RMSE ranking differences.
8. Show a residual or observed-vs-predicted figure and explain the residual sign convention.

### If the live Weka run fails or takes too long

Use the saved logs and result CSVs. State honestly that you are showing recorded experiment outputs. The saved evidence is more useful than risking the entire demonstration on a live run.

## 8.4 Figures to select for the team deck

These are the most explanatory visuals; the team should select only what fits the time limit:

- Dataset context: `../figures/g3_distribution.png`
- Cohort understanding: `../figures/student_cohort_profile.png`
- Feature relationships: `../figures/g3_numeric_feature_associations.png`
- Leakage/prediction timing: `../figures/grade_correlations.png`
- Preparation: stage-availability table/flowchart in Chapter 3
- Results: `../figures/weka_mae.png` and `../figures/weka_rmse.png`
- Diagnostics: `../figures/weka_predictions_late.png`, `../figures/weka_residuals_late.png`, `../figures/weka_mae_by_grade_band.png`

## 8.5 Likely questions from the instructor

**Why regression?** G3 is numeric; regression preserves grade-point differences.

**Why Mathematics only?** The experiment uses the Mathematics file as one consistent cohort and target. Portuguese is not mixed into it.

**Why no missing-value treatment?** The audit found zero missing cells in the Mathematics CSV.

**Why retain G3=0?** Those are observed source values; there was no justified cleaning rule to remove them.

**Why use ARFF?** It lets us declare nominal fields as categories and numeric fields as numeric for Weka.

**Why remove G1/G2 in early prediction?** They are not available at that point. Including them would leak future assessment information.

**Why use three seeds?** To see how results vary with randomized fold/model seeds; three seeds are a limited sensitivity check, not external validation.

**What does MAE 1.16 mean?** Average absolute prediction error is about 1.16 grade points for the late-stage REPTree evaluation under this protocol.

**Why is RMSE winner different?** RMSE penalizes large errors more strongly than MAE.

**Does correlation 0.90 mean 90% accuracy?** No. It measures association between predictions and observed grades.

**What is the biggest caveat?** Small Portuguese two-school sample, no external validation, and REPTree missing predictions—especially in the late stage.

**Can we use it in Tunisia?** Not without a locally representative dataset and external validation.

## 8.6 Final message

“EduTrace shows that the prediction moment matters as much as the algorithm. REPTree gives the lowest average absolute error in our baseline comparison, but no model wins every metric. The results are specific to this dataset and should motivate better validation—not automated decisions about students.”

## 8.7 Demonstrating the evaluation in Weka

Open a prepared stage-specific ARFF file in Weka Explorer. In **Preprocess**, verify the attributes and select `G3` as the class. In **Classify**, choose the required learner, confirm its documented options, select **10-fold cross-validation**, and run the evaluation for seeds 1, 7, and 42. Repeat for early, intermediate, and late prediction. Show the resulting MAE, RMSE, and correlation values, then compare the three learners within each stage. The saved experiment records and aggregate tables are available under `experiments/weka/`.

## 8.8 Team preparation checklist

- [ ] Every member can explain why this is regression.
- [ ] Every member knows what the main dataset fields mean.
- [ ] Every member can explain why no imputation or duplicate removal was applied.
- [ ] Every member can explain the three G1/G2 availability stages.
- [ ] Every member can describe the three algorithms and exact options.
- [ ] Every member can explain 10-fold CV, MAE, RMSE, and correlation.
- [ ] Every member knows the actual metric winners.
- [ ] Every member can explain residuals and grade-band diagnostics.
- [ ] Every member can disclose the 54 missing REPTree predictions.
- [ ] Every member can state the generalization, fairness, and deployment limitations.
