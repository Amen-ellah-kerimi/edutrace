# 7 — Critical analysis, error patterns, limitations, and responsible use

> **Purpose of this chapter:** go beyond the leaderboard. Explain where the models struggle, what the dataset cannot tell us, which claims would be overreach, and what a stronger next experiment should look like.

## 7.1 What does a prediction error mean here?

The target is a grade on a 0–20 scale. An absolute error of 1 means the estimate is one grade point away; an error of 6 is a much larger miss. MAE summarizes the average distance, while RMSE gives extra weight to large errors. Neither metric says whether a model is fair or useful for an intervention.

Residuals are defined as predicted minus observed. A positive residual is over-prediction; a negative residual is under-prediction. This sign convention is used in the diagnostic CSV and plots.

## 7.2 Residual plots: what patterns should we inspect?

![Early residuals](../figures/weka_residuals_early.png)

![Intermediate residuals](../figures/weka_residuals_intermediate.png)

![Late residuals](../figures/weka_residuals_late.png)

When reviewing these plots, ask:
- Is the residual distribution centred around zero?
- Does one model have a wider interquartile range?
- Are there long tails or outliers?
- Does error spread change with prediction stage?
- Do the missing REPTree predictions appear in the exported diagnostic?

The later-stage distributions are generally tighter, but the REPTree missing-output issue becomes more frequent in the late stage. An apparently good aggregate MAE should not hide a data-output failure mode.

## 7.3 Error by grade band: aggregate performance hides structure

![MAE by observed grade band](../figures/weka_mae_by_grade_band.png)

The zero-grade band is particularly difficult in early prediction. The pooled analysis contains 114 zero-grade prediction rows (38 zero-grade students × 3 seeds). Early LinearRegression's MAE in this band is 9.237 grade points; early REPTree is 6.861; early RandomForest is 8.509. The late-stage errors are lower, but late REPTree's zero-grade band contains 40 missing predictions scored as zero in the reconstruction. Its apparent MAE of 2.851 is therefore not directly comparable to a band with complete predictions.

For high grades (18–20), the pooled group contains only 54 prediction rows. Small sample sizes can produce unstable band-level values. The correct interpretation is not that a model is definitively “fair” or “unfair” to a grade band; it is that overall MAE alone is insufficient and subgroup counts and missing outputs matter.

## 7.4 Weka REPTree missing predictions — an important caveat

Across 10,665 exported out-of-fold predictions, 54 REPTree rows contain a missing prediction marker (`?`). The count rises by stage: 1 early, 8 intermediate, 45 late. LinearRegression and RandomForest have no missing prediction rows in these exports.

The diagnostic preserves raw missingness. To reproduce Weka's canonical logged MAE/RMSE, the parser assigns a score of 0.0 to a missing prediction. This matches all 27 logged runs to within 0.000072. It is an empirical reconstruction based on these logs; it is not evidence that Weka always defines a missing prediction as zero.

**Why it matters:** the late REPTree score may be influenced by missing outputs. Before recommending REPTree for any practical use, investigate the cause, rerun with a verified Weka build/configuration, and report how missing outputs are handled. Do not silently drop them or treat the reconstructed value as an observed model prediction.

## 7.5 Data limitations

### Population and sample size

The sample has 395 Mathematics records from two Portuguese schools. It is not a representative sample of all Portuguese students, and it certainly does not establish performance on Tunisian students. The school distribution is imbalanced (349 GP vs 46 MS), and some category groups are small.

### Observational data

The data records associations; it is not a randomized experiment. For example, a negative association between absences and grades would not by itself prove that absences caused lower grades. Family education, prior achievement, socioeconomic conditions, school policies, and other variables may be related.

### Measurement and coding

Some fields are self-reported or coarse categories. Ordinal scales are treated as numeric in the ARFF, preserving source coding, but equal spacing between codes is not guaranteed. The `failures` attribute has special source coding and should not be casually interpreted as a raw count.

### Target and grade context

The final grade is discrete and bounded. The zero-grade group is non-trivial and was retained. Without more source context, we should not relabel those values as missing or invalid.

## 7.6 Model/evaluation limitations

- Only three baseline algorithms were evaluated.
- Hyperparameters were not tuned.
- There was no nested cross-validation for model selection.
- There was no external school/year test set.
- The three-seed standard deviation is not a confidence interval.
- No controlled learning-curve experiment was run.
- No model-specific permutation importance or ablation study was run.
- No subgroup fairness audit was performed.
- No prediction intervals or calibration analysis were performed.
- No live educational deployment or prospective study was performed.

## 7.7 Leakage and prediction timing

G1 and G2 are strong predictors because they are earlier grades in the same subject. They are legitimate only after the relevant assessment. Using them in an early-year prediction would leak future information. The staged design addresses this by creating separate ARFF feature sets.

However, the early/intermediate/late comparison still changes the prediction task itself. The performance increase cannot be attributed to one causal factor or interpreted as a model becoming inherently better; the input information changed.

## 7.8 Fairness, ethics, and responsible use

Student predictions can have consequences if people treat them as objective labels. This experiment has not established fairness across sex, school, address, family context, or other groups. A model may reproduce historical inequalities or behave differently for underrepresented groups.

A responsible system would need external validation, subgroup error analysis with adequate sample sizes, transparent uncertainty, human oversight, a clear purpose, and a process for correcting data errors. It should never use this prototype to punish, exclude, rank, or permanently label students.

## 7.9 What should be improved next?

| Priority | Improvement | What it would answer |
|---|---|---|
| 1 | Investigate REPTree missing predictions and rerun diagnostics | Are the late-stage missing outputs a model/configuration issue? |
| 2 | Obtain a larger, recent, locally relevant dataset | Does the result transfer beyond two Portuguese schools? |
| 3 | Hold out an entire school/year for external evaluation | Does the model generalize to unseen educational contexts? |
| 4 | Define a real prediction timestamp and feature-availability policy | Are all inputs available at the intended moment? |
| 5 | Tune models within nested CV | Can settings improve performance without optimistic evaluation? |
| 6 | Add a controlled learning curve | Would more training data likely improve the models? |
| 7 | Conduct subgroup error/fairness analysis | Are errors systematically different across groups? |
| 8 | Add uncertainty estimates and prediction intervals | How uncertain is an individual estimate? |

## 7.10 Claims we can and cannot make

**We can say:** on this 395-row Mathematics dataset, under the specified Weka 10-fold CV protocol and baseline settings, REPTree had the lowest mean MAE at all three feature stages.

**We can say:** the later-stage scenarios had lower aggregate errors, and G1/G2 have strong descriptive associations with G3.

**We cannot say:** the model causes better academic outcomes, predicts Tunisian students accurately, is fair, is ready for deployment, or identifies which student needs intervention.

**We cannot say:** RandomForest is best overall merely because it has the highest correlation, or that REPTree's missing outputs are inconsequential.
