# EduTrace

**Student Academic Performance Prediction and Analysis**
*A reproducible Weka regression study using the UCI Student Performance Mathematics dataset.*

EduTrace studies how well a student's final Mathematics grade (`G3`, 0–20) can be estimated from school, demographic, family, study, lifestyle and academic-history attributes. The central experiment compares three Weka regression algorithms at three points in the school year, according to whether intermediate grades `G1` and `G2` are available.

> **Research prototype only.** This is an academic experiment, not a deployed student assessment system. Do not use its predictions to rank, label, grade, admit, discipline or allocate resources to individual students.

## Results at a glance

- Dataset: 395 Mathematics records, 33 columns (32 candidate predictors + G3).
- Models: Weka LinearRegression, REPTree and RandomForest.
- Prediction stages: early (no G1/G2), intermediate (+G1), late (+G1/G2).
- Evaluation: 10-fold cross-validation, repeated with seeds 1, 7 and 42.
- Experiment count: 3 stages × 3 models × 3 seeds = 27 evaluations.
- Main finding: REPTree has the lowest mean MAE in all three stages; the best RMSE model varies by stage.
- Prediction errors decrease when G1 and G2 become available. Late-stage results are not early-warning performance.

| Stage | Model with lowest mean MAE | MAE | Model with lowest mean RMSE | RMSE |
|---|---|---:|---|---:|
| Early | REPTree | 3.1153 | RandomForest | 4.1208 |
| Intermediate | REPTree | 1.9707 | REPTree | 2.7752 |
| Late | REPTree | 1.1647 | LinearRegression | 2.0015 |

These are averages across three CV seeds, not external-test results. Full mean ± sample standard deviation values are in [evaluation.md](docs/evaluation.md).

## Project status

| Component | Status |
|---|---|
| Dataset acquisition, audit and ARFF preparation | Completed |
| Exploratory statistics and association analysis | Completed (descriptive only) |
| Three Weka regression models × three prediction stages | Completed |
| Repeated 10-fold CV across three seeds | Completed |
| Results aggregation, tables and comparison plots | Completed |
| Weka out-of-fold residual and grade-band diagnostics | Completed |
| Eight-slide PowerPoint and presenter notes | Completed |
| Full technical report, step-by-step method, dataset/model cards and reproducibility docs | Completed |
| Training-size learning curves | Not run |
| Feature-group ablation / validated feature importance | Not run |
| Hyperparameter optimization | Not run |
| K-Means student profiling | Not run |
| Independent external validation | Not available |
| Production inference service / deployment | Not in scope |

## Quick start

### 1. Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 2. Audit and exploratory analysis

The raw Mathematics CSV is included at `data/raw/student-mat.csv`. If it is absent, download the official UCI archive:

```bash
python scripts/download_data.py
```

Generate the audit, descriptive plots, and correlation/association analysis:

```bash
.venv/bin/python scripts/audit_dataset.py
.venv/bin/python scripts/visualize_dataset.py
.venv/bin/python scripts/analyze_dataset.py
```

### 3. Required Weka experiment (Ubuntu / WSL)

Install the portable Weka 3.8.7 distribution and its numerical dependencies:

```bash
bash scripts/bootstrap_weka_ubuntu.sh
```

Run all three seeds and regenerate the aggregate tables and figures:

```bash
bash scripts/run_weka_repeated_cv.sh
```

### 4. Generate prediction diagnostics and the presentation

```bash
bash scripts/run_weka_prediction_diagnostics.sh
.venv/bin/python scripts/build_presentation.py
```

The first command creates Weka out-of-fold residual/grade-band evidence; the second rebuilds the eight-slide deck.

### 5. Validate the repository

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m compileall -q scripts
bash -n scripts/*.sh
git diff --check
```

See [Reproducibility](docs/reproducibility.md) for tested versions, environment variables, outputs and caveats.

## Documentation map

Start with **[the documentation index](docs/README.md)**. If you are preparing the oral presentation, begin with the **[slide-building brief](docs/PRESENTATION_BRIEF.md)** and then use the [detailed presentation handoff](docs/presentation_handoff.md).

- [Architecture and data flow](docs/architecture.md)
- [Dataset card](docs/dataset_card.md) and [full data dictionary](docs/dataset.md)
- [Experimental protocol](docs/experimental_protocol.md)
- [Experiment registry](docs/experiments/README.md)
- [Evaluation and complete results](docs/evaluation.md)
- [Model cards](docs/model_cards/README.md) and [root model card](MODEL_CARD.md)
- [Responsible use and limitations](docs/responsible_use.md)
- [Reproducibility](docs/reproducibility.md)
- [Full technical report](reports/project_report.md)
- [Complete step-by-step methodology](docs/STEP_BY_STEP_METHOD.md)
- [Eight-slide PowerPoint and build guide](docs/PRESENTATION_BRIEF.md)
- [Presenter notes and Q&A](docs/PRESENTER_NOTES.md)
- [Weka prediction diagnostics](docs/WEKA_PREDICTION_DIAGNOSTICS.md)
- [Presentation handoff](docs/presentation_handoff.md)

## Repository structure

```text
.
├── data/
│   ├── raw/                 # UCI source CSVs and attribute description
│   └── processed/           # Weka ARFF derivative
├── docs/                    # Methodology, data/model cards, governance, reproducibility
│   ├── experiments/         # Experiment registry
│   └── model_cards/         # Model-family documentation
├── experiments/weka/        # Weka logs, per-seed outputs, metadata and result CSVs
├── presentation/            # Eight-slide course presentation (PPTX)
├── reports/
│   ├── figures/              # Dataset, model comparison and residual diagnostic plots
│   ├── tables/               # Audit, statistics, associations, Weka predictions and result tables
│   └── project_report.md     # Consolidated technical report
├── scripts/                  # Data, analysis, Weka orchestration and reporting scripts
├── src/edutrace/             # Package namespace placeholder (not pipeline entry point)
└── tests/                    # Structural and result-integrity checks
```

## Scope and methodological safeguards

- `G3` is the numeric regression target; it is never a predictor.
- `G1` and `G2` are included only when available at the declared prediction stage.
- Raw data is not edited; transformations are reproducible derivatives.
- Descriptive correlations are not causal effects or model feature importance.
- Any future learned preprocessing, feature selection, clustering or dimensionality reduction must be fitted only on training data within each validation fold.
- The three-seed standard deviation is not a confidence interval or external-generalization estimate.
- Python reference baselines use a different split and a different tree implementation; they are kept separate from the Weka results.

## Data source and citation

Cortez, P. (2008). *Student Performance* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5TG7T.

Cortez, P., & Silva, A. M. G. (2008). *Using data mining to predict secondary school student performance.* Proceedings of the 5th Annual Future Business Technology Conference.

The UCI record lists the dataset under CC BY 4.0. See [Dataset card](docs/dataset_card.md) for attribution and limitations.

## Team presentation

An eight-slide PowerPoint mapped one-to-one to the professor's required sections is available at [presentation/EduTrace_8_Slide_Presentation.pptx](presentation/EduTrace_8_Slide_Presentation.pptx). The build script is scripts/build_presentation.py. Use [the presentation brief](docs/PRESENTATION_BRIEF.md), [presenter notes](docs/PRESENTER_NOTES.md), and [technical handoff](docs/presentation_handoff.md) to prepare the talk and Q&A.
