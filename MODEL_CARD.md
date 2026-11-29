# EduTrace model card

## Model family

A comparative study of three Weka regression algorithms: LinearRegression, REPTree and RandomForest. This repository does not currently distribute a single production model or inference service.

## Intended purpose

Estimate the final Mathematics grade (`G3`, 0–20) in an academic benchmark using the UCI Student Performance Mathematics subset. Compare performance when only background attributes, background plus G1, or background plus G1 and G2 are available.

## Intended users

Course instructors, students and reviewers examining the methodology and reproducibility of a small supervised-learning experiment.

## Not intended users or uses

No use for real student ranking, admission, grading, discipline, resource allocation, or automated intervention. No claim of deployment readiness.

## Training / evaluation data

UCI Student Performance, Mathematics subset; 395 rows; 32 candidate predictors; numeric G3 target. Dataset provenance, license, limitations and checksum are in [the dataset card](docs/dataset_card.md).

## Evaluation

10-fold Weka cross-validation repeated with seeds 1, 7 and 42. Primary metric MAE; RMSE and correlation coefficient are supplementary. Complete values and interpretation are in [evaluation.md](docs/evaluation.md).

## Performance headline

REPTree has the lowest mean MAE across all three stages. The RMSE winner varies by stage. Errors decrease as G1/G2 become available; late-stage results are not early-warning performance.

## Known limitations

Small, historical sample from two Portuguese schools; observational and questionnaire-based features; no independent external validation; no fairness audit; no calibration or prediction intervals; no learning curves; no validated feature importance; no hyperparameter optimization.

## Ethical considerations

The model must not be used to label or make consequential decisions about individual students. Descriptive associations are not causal explanations. See [responsible use](docs/responsible_use.md).

## Maintenance

This card describes the experiments committed in the repository. Any new model, data source, preprocessing, validation scheme or performance claim requires an updated experiment record and model card.
