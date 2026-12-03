# EduTrace — presentation build brief

> For the slide team. Use this as the slide-production checklist; use [the technical handoff](presentation_handoff.md) for the detailed explanations and [the full report](../reports/project_report.md) for supporting detail.

## Presentation constraints

- **Target duration:** 10–12 minutes, followed by 5 minutes of questions.
- **Audience:** Introduction to Artificial Intelligence course.
- **Team:** Amen Ellah Kerimi, Med Amine Trabelsi, Jaouher Hajri.
- **Required story:** problem → data → preparation → methods and parameters → evaluation → results → critical analysis → conclusion.
- Aim for 9–10 slides. Prefer readable charts and short explanations over dense tables.

## Recommended 10-slide structure

| Slide | Time | Required content | Suggested visual |
|---|---:|---|---|
| 1. Title and objective | 0:30 | EduTrace; course/topic; team; estimate final Mathematics grade G3 (0–20). | Clean title slide |
| 2. Problem formulation | 0:55 | Supervised regression; why predict a numeric grade rather than impose a pass/fail threshold. | Input features → regression model → predicted G3 |
| 3. Dataset and preparation | 1:10 | UCI Student Performance Mathematics subset; 395 rows, 33 columns; 0 missing cells; 0 duplicate rows; retain 38 G3=0 records; nominal/numeric ARFF representation. | `g3_distribution.png` plus compact dataset facts |
| 4. Three prediction moments | 1:10 | Early: no G1/G2 (30 predictors); intermediate: G1 only (31); late: G1+G2 (32). Explain why grade availability changes the prediction task. | Three-stage timeline |
| 5. Models and configurations | 1:10 | Weka LinearRegression (defaults), REPTree (defaults), RandomForest (100 trees, K=0); no hyperparameter tuning. | Three concise model descriptions |
| 6. Evaluation protocol | 1:15 | Weka 3.8.7; 10-fold CV; seeds 1, 7, 42; 3 stages × 3 models × 3 seeds = 27 runs. Define MAE, RMSE and correlation. | 10-fold diagram and metric definitions |
| 7. Results — MAE | 1:20 | REPTree has the lowest mean MAE at all stages: 3.1153, 1.9707, 1.1647. Explain that lower is better and values are grade points. | `weka_mae.png` |
| 8. Results — RMSE and correlation | 1:20 | RMSE winner: RandomForest early (4.1208), REPTree intermediate (2.7752), LinearRegression late (2.0015). RandomForest has highest correlation at each stage, but correlation is not an error metric. | `weka_rmse.png`; optionally `weka_correlation.png` |
| 9. Critical analysis and limitations | 1:10 | Performance improves as G1/G2 become available; late stage is not early warning; 395 records from two Portuguese schools; observational data; no external validation; no tuning. | Short strengths/limitations split |
| 10. Conclusion | 0:50 | REPTree is strongest by MAE in this experiment; metric rankings differ; prediction timing is crucial; future work requires local external validation. | Three takeaway statements |

**Total target: 10 minutes 50 seconds.** Leave a little flexibility for transitions and aim to finish within 10–12 minutes.

## Suggested speaking split

Use this as a starting point; adjust to the team's preferences.

- **Speaker 1 — slides 1–3:** problem, objective, dataset and preparation.
- **Speaker 2 — slides 4–6:** prediction stages, algorithms, validation and metrics.
- **Speaker 3 — slides 7–10:** results, interpretation, limitations and conclusion.

All three members must be able to explain the entire project and answer questions beyond their assigned slides.

## Figures to use

All figures are in `reports/figures/`:

- `g3_distribution.png` — target distribution.
- `weka_mae.png` — primary model comparison.
- `weka_rmse.png` — sensitivity to larger errors.
- `weka_correlation.png` — supplementary prediction correlation.
- `numeric_correlation_matrix.png` — optional exploratory context.
- `g3_numeric_feature_associations.png` and `g3_categorical_associations.png` — optional, only if explained carefully as descriptive associations, not feature importance or causality.

For a 10–12 minute talk, prioritize the target distribution and the three Weka comparison charts. Avoid overcrowding slides with every exploratory plot.

## Facts that must remain consistent

- Target: numeric `G3`, range 0–20.
- Dataset: Mathematics subset only, 395 observations, 33 columns.
- Stage predictor counts: 30 / 31 / 32.
- Models: LinearRegression, REPTree, RandomForest.
- Repeated evaluation: 10-fold CV, seeds 1, 7, 42; 27 evaluations.
- REPTree has the lowest mean MAE at all three stages.
- RMSE winners vary by stage: RandomForest / REPTree / LinearRegression.
- The late-stage model uses G1 and G2; it is **not** an early-warning model.
- These results do not establish causation or generalization to Tunisian schools.
- Do not call correlation an accuracy percentage.
- Do not claim learning curves, feature importance, K-Means, hyperparameter optimization or external validation were completed.

## Five-minute Q&A rehearsal

Every member should practise answering:

1. Why regression rather than classification?
2. What do G1, G2 and G3 represent?
3. Why are there three prediction stages?
4. Why is including G1/G2 valid only when those grades are already available?
5. What is the difference between LinearRegression, REPTree and RandomForest?
6. What does 10-fold cross-validation do, and why repeat it with three seeds?
7. What do MAE and RMSE measure? Why can their rankings differ?
8. Which model wins at each stage, and under which metric?
9. Why does performance improve in later stages?
10. What prevents us from claiming the model will work in Tunisia?

## Source files

- [Detailed presentation handoff](presentation_handoff.md)
- [Full technical report](../reports/project_report.md)
- [Evaluation table and interpretation](evaluation.md)
- [Experimental protocol](experimental_protocol.md)
- [Dataset card](dataset_card.md)
- [Weka aggregate results CSV](../experiments/weka/results_aggregated.csv)
- [All 27 run results CSV](../experiments/weka/results_all_seeds.csv)
