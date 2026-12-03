# EduTrace — eight-slide presentation package

The professor's page-20 brief requires eight presentation sections. This package maps them one-to-one to **eight slides**, with the detailed explanations kept in separate documents.

## Files

- PowerPoint: presentation/EduTrace_8_Slide_Presentation.pptx
- Build script: scripts/build_presentation.py
- Detailed methodology: docs/STEP_BY_STEP_METHOD.md
- Speaking notes and Q&A: docs/PRESENTER_NOTES.md
- Technical handoff: docs/presentation_handoff.md
- Full report: reports/project_report.md

Rebuild the deck after changing figures or content:

```bash
.venv/bin/python scripts/build_presentation.py
```

## Eight slides — exact mapping to the professor's required sequence

| Slide | Required section | What it covers | Main visual/evidence |
|---:|---|---|---|
| 1 | Problématique et objectif | Research question; numeric G3 regression; why regression rather than pass/fail | G3 target card and prediction framing |
| 2 | Données | UCI source; 395 instances; 33 attributes; target distribution; missing/duplicate audit; retained G3=0 records | G3 distribution |
| 3 | Préparation des données | CSV audit; ARFF conversion; nominal/numeric types; no unjustified imputation/scaling; three feature-availability stages | Pipeline and feature-count table; G1/G2 association chart |
| 4 | Choix des méthodes | LinearRegression, REPTree, RandomForest; rationale and exact baseline configurations | Three model cards |
| 5 | Protocole expérimental | Weka 3.8.7; 10-fold CV; seeds 1/7/42; 27 evaluations; fair comparison; MAE/RMSE/correlation | 10-fold diagram and evaluation summary |
| 6 | Résultats et comparaison | Mean ± sample SD; MAE and RMSE winners; metric-dependent rankings | Weka MAE and RMSE charts; regression does not use a confusion matrix, so use error metrics and prediction plots |
| 7 | Analyse critique | Prediction/residual diagnostics; REPTree missing-output caveat; leakage, dataset scope, external validity and bias limitations | Late-stage observed-vs-predicted chart and limitations |
| 8 | Conclusion et démonstration | Main findings; future validation; short reproducible Weka demo | Three takeaways and demo checklist |

## Timing

Target 10–12 minutes, followed by 5 minutes of questions. Suggested timing:
1. 1:10
2. 1:15
3. 1:20
4. 1:20
5. 1:20
6. 1:40
7. 1:30
8. 1:10

Approximate total: 10 minutes 45 seconds. Each team member must speak and be able to answer questions about the entire project.

### Suggested speaker split

- **Amen Ellah Kerimi:** slides 1–3 — problem, dataset and preparation.
- **Med Amine Trabelsi:** slides 4–5 — models and experimental protocol.
- **Jaouher Hajri:** slides 6–8 — results, critical analysis and conclusion/demo.

This is a suggested split; the team can swap sections. Every member must still understand and rehearse all eight sections.

## Speaker notes

Use docs/PRESENTER_NOTES.md. It contains:
- A short script for each slide.
- What to emphasize and justify.
- Transitions.
- Twelve likely questions with defensible answers.

## Important factual guardrails

- REPTree has the lowest mean MAE at all three stages.
- RMSE winners vary by stage: RandomForest early, REPTree intermediate, LinearRegression late.
- RandomForest has the highest mean correlation at each stage; correlation is not accuracy.
- Late-stage prediction includes G1 and G2 and is not early warning.
- The source contains 395 Mathematics records from two Portuguese schools; no Tunisian external validation exists.
- No hyperparameter tuning, causal analysis, fairness audit or intervention study was completed.
- Prediction-level diagnostics identified 54 missing REPTree outputs among 10,665 exported predictions. They are explicitly flagged in the generated plots/tables; the scoring treatment is documented in docs/WEKA_PREDICTION_DIAGNOSTICS.md.

## Visual assets

Core:
- reports/figures/g3_distribution.png
- reports/figures/g3_numeric_feature_associations.png
- reports/figures/weka_mae.png
- reports/figures/weka_rmse.png

New prediction diagnostics:
- reports/figures/weka_predictions_early.png
- reports/figures/weka_predictions_intermediate.png
- reports/figures/weka_predictions_late.png
- reports/figures/weka_residuals_early.png
- reports/figures/weka_residuals_intermediate.png
- reports/figures/weka_residuals_late.png
- reports/figures/weka_mae_by_grade_band.png

Do not overcrowd slides. Use the presenter notes and report for details rather than pasting paragraphs onto the slides.
