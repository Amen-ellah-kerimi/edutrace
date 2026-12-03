# EduTrace documentation

This directory is the canonical technical documentation for the project. Start here if you need to understand, reproduce, audit, or extend the study.

## Reading paths

| If you are... | Read these first |
|---|---|
| New contributor / reviewer | [Project overview](../README.md) → [Architecture](architecture.md) → [Reproducibility](reproducibility.md) |
| Studying the data | [Dataset card](dataset_card.md) → [Data dictionary](dataset.md) → [Exploratory analysis](../reports/tables/exploratory_analysis.md) |
| Reproducing experiments | [Experimental protocol](experimental_protocol.md) → [Experiment registry](experiments/README.md) → [Weka guide](../experiments/weka/README.md) |
| Evaluating model claims | [Model cards](model_cards/README.md) → [Results and evaluation](evaluation.md) → [Responsible use](responsible_use.md) |
| Preparing the oral presentation | [Slide-building brief](PRESENTATION_BRIEF.md) → [Presentation handoff](presentation_handoff.md) → [Full project report](../reports/project_report.md) |

## Documentation inventory

- [Architecture and data flow](architecture.md)
- [Dataset card](dataset_card.md)
- [Dataset dictionary](dataset.md)
- [Experimental protocol](experimental_protocol.md)
- [Experiment registry](experiments/README.md)
- [Results and evaluation](evaluation.md)
- [Model cards](model_cards/README.md)
- [Reproducibility and environment](reproducibility.md)
- [Responsible use, risks and limitations](responsible_use.md)
- [Decision log](decision_log.md)
- [Complete step-by-step methodology](STEP_BY_STEP_METHOD.md)
- [Slide-building brief and eight-slide deck](PRESENTATION_BRIEF.md)
- [Presenter notes and Q&A](PRESENTER_NOTES.md)
- [Weka prediction diagnostics](WEKA_PREDICTION_DIAGNOSTICS.md)
- [Presentation handoff](presentation_handoff.md)
- [Full technical report](../reports/project_report.md)

## Scope labels

- **Completed:** implemented and supported by repository artifacts/results.
- **Exploratory:** descriptive analysis or preliminary Python reference experiment; not the core Weka result.
- **Planned:** a proposed extension that has not been executed.

Do not promote an exploratory or planned item to a completed finding without running and recording the corresponding experiment.
