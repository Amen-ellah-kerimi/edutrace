# EduTrace — presenter notes for the eight required sections

**Target duration:** 10–12 minutes.  
**Suggested slide timing:** 1:10–1:20 per slide, with slides 6 and 7 allowed extra time.  
**Team:** Amen Ellah Kerimi, Med Amine Trabelsi, Jaouher Hajri.

**Suggested split:** Amen — slides 1–3; Med Amine — slides 4–5; Jaouher — slides 6–8. Adjust by agreement, but everyone should be ready for questions on all sections.

This is a speaking guide, not text to paste wholesale onto slides. Keep slides concise and explain the reasoning verbally.

## Slide 1 — Problem and objective (about 1:10)

**Show:** EduTrace title, the research question, G3 as a 0–20 regression target, and a simple input → model → predicted grade diagram.

**Say:** “We investigate whether we can estimate a student's final Mathematics grade from information available during the school year. We formulate this as supervised regression because the final grade is numeric. Regression preserves the distance between predictions: an error of one grade point is smaller than an error of eight points. A pass/fail classifier would require a threshold and discard information.”

**Justify:** Project 4 explicitly permits regression of G3. We chose a numeric target and did not invent a pass threshold.

**Transition:** “To answer this question, we selected a documented student-performance dataset.”

## Slide 2 — Data (about 1:15)

**Show:** UCI source, Mathematics subset, 395 records, 33 columns, 32 candidate predictors, target G3; target distribution chart.

**Say:** “We use the Mathematics file from the UCI Student Performance dataset by Cortez and Silva. It contains 395 observations and 33 attributes. G3 is the final grade from 0 to 20. The dataset describes students from two Portuguese secondary schools. We found no missing cells and no exact duplicate rows. There are 38 zero-grade records, which we retained.”

**Explain:** 17 attributes are nominal and other attributes are numeric or ordinal-coded. The codes for study time or family relationships are ordered categories, not necessarily equal-interval measurements.

**Caution:** Do not imply the dataset represents Tunisian students.

## Slide 3 — Data preparation (about 1:20)

**Show:** pipeline: semicolon CSV → audit → ARFF → stage-specific attributes. Include a compact table of Early 30, Intermediate 31, Late 32 predictors.

**Say:** “We audited the original CSV before transforming it. Since there are no missing values, imputation was unnecessary. We found no exact duplicate rows, and we kept all 38 G3=0 records. We converted the semicolon-separated CSV into ARFF, explicitly preserving nominal attributes as nominal and grade columns as numeric. We did not normalize, scale or perform learned feature selection in the core experiment.”

**Explain stages:** Early removes G1 and G2; intermediate removes G2 only; late keeps both. G3 remains the class attribute in every file.

**Caution:** G1 and G2 are valid only after those assessments are available. The late scenario is not early warning.

## Slide 4 — Methods (about 1:20)

**Show:** three algorithm cards with simple model diagrams/phrases and configuration.

**Say:** “We compare three regression algorithms suggested by the project brief. LinearRegression provides a simple linear baseline. REPTree builds a single decision tree and can capture nonlinear splits. RandomForest averages many randomized trees and can reduce variance. We used Weka defaults for LinearRegression and REPTree, and 100 trees with automatic feature count for RandomForest. We did not tune hyperparameters.”

**Justify:** These models are appropriate for a numeric target and represent different model families and complexity.

**Caution:** Do not say RandomForest is necessarily best because it is more complex.

## Slide 5 — Experimental protocol (about 1:20)

**Show:** 10-fold CV diagram; seeds 1, 7, 42; 3 stages × 3 models × 3 seeds = 27 runs; define MAE and RMSE.

**Say:** “We used Weka 3.8.7 and 10-fold cross-validation. Each run trains on nine folds and evaluates on the remaining fold, repeating until every fold has been held out. We repeated the evaluation using seeds 1, 7 and 42. Within each stage and seed, the classifiers use the same fold seed, making their comparison more controlled. This gives 27 evaluations.”

**Explain metrics:** MAE is average absolute grade-point error. RMSE penalizes larger errors more strongly. Correlation is supplementary and is not an accuracy percentage.

**Caution:** Standard deviation across three seeds is not a confidence interval or external validation.

## Slide 6 — Results and comparison (about 1:40)

**Show:** Weka MAE and RMSE charts, plus correlation or prediction scatter only if readable. Put the winners in a small table.

**Say:** “REPTree has the lowest mean MAE at all three stages: 3.115 early, 1.971 intermediate and 1.165 late. RMSE gives a different ranking: RandomForest is best early, REPTree intermediate and LinearRegression late. RandomForest has the highest correlation in each stage, but correlation does not mean the smallest grade-point error.”

**Interpret:** “The large improvement from early to late is mainly explained by the availability of G1 and G2, which are strongly associated with G3.”

**Caution:** Do not say one model wins every metric. Do not call correlation an accuracy percentage.

## Slide 7 — Critical analysis (about 1:30)

**Show:** actual-vs-predicted and residual plots if the diagnostic run is complete; otherwise use the existing metric comparison and a limitations panel.

**Say:** “The experiment has important limitations. The dataset is small and comes from two Portuguese schools. We have no independent Tunisian or later-year test set. The data is observational, so associations are not causes. The late model uses grades that are already available later in the year, so it cannot be presented as an early-warning system. We also did not tune hyperparameters or perform a subgroup fairness audit.”

**Explain residuals:** residual = prediction minus observed grade. Positive means over-prediction; negative means under-prediction. A perfect prediction lies on the diagonal in the observed-vs-predicted plot.

**Caution:** Grade-band error comparisons with small group counts must be described as exploratory.

## Slide 8 — Conclusion and demonstration (about 1:10)

**Show:** three takeaways and a short Weka reproducibility/demo plan.

**Say:** “EduTrace shows that the prediction moment matters: access to intermediate grades greatly improves estimates of the final grade. REPTree is strongest by MAE in our baseline comparison, while the best RMSE model depends on the stage. These results are internal to this dataset and do not establish generalization or causation.”

**Demo suggestion:** Open the Mathematics ARFF in Weka, identify G3 as the class attribute, show one stage-specific dataset and a saved classifier/evaluation result. If time is limited, show the results table and raw Weka log rather than launching a full run.

**Finish:** “Future work should validate on larger, more recent and locally representative school data, with a fixed prediction date and external evaluation.”

## Q&A — everyone must know

1. Why regression instead of classification? Numeric grade preserves grade-point distances; classification needs a threshold.
2. What are G1, G2 and G3? First-period, second-period and final subject grades.
3. Why three stages? They represent different information available at prediction time.
4. Is G1/G2 leakage? Not if the prediction is explicitly made after those grades are known; it is invalid for an earlier prediction.
5. Why these algorithms? Linear baseline, single nonlinear tree, randomized tree ensemble.
6. What is 10-fold cross-validation? Repeated holdout of each of ten folds, training on the other nine.
7. Why three seeds? To check sensitivity to fold randomization; not to create independent cohorts.
8. MAE vs RMSE? Both are grade-point errors; RMSE penalizes large errors more.
9. Which model wins? REPTree by MAE at every stage; RMSE winner varies by stage.
10. Why does late prediction improve? G1 and G2 are strongly associated with G3.
11. Can this predict Tunisian student outcomes? Not established; local external validation is required.
12. Is this causal or an intervention system? No; it is an offline predictive comparison, not a causal study or deployed decision system.
