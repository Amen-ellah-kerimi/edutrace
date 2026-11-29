# EduTrace
**Student Academic Performance Prediction and Analysis**

EduTrace is a reproducible machine-learning study of student academic performance using the UCI Student Performance dataset. The primary task is regression: predict the final Mathematics grade (G3, on a 0–20 scale).

## Research questions
1. How does prediction timing (before intermediate grades, after G1, or after G2) affect predictive accuracy?
2. How do feature groups contribute to prediction, and do their contributions differ by model?
3. Do model choice and hyperparameter configuration materially change performance?
4. Does unsupervised student profiling add predictive value when used as supporting information?

## Current scope
- Primary dataset: Mathematics (student-mat.csv, 395 observations).
- Target: G3 regression.
- Required Weka models: LinearRegression, REPTree, RandomForest.
- Prediction stages: early (no G1/G2), intermediate (+G1), late (+G1/G2).
- Evaluation baseline: 10-fold cross-validation in Weka.
- Supporting analysis: descriptive statistics, feature-group ablation, and a carefully validated K-Means experiment (optional).
- Portuguese dataset and additional algorithms are optional extensions.

## Repository layout
- data/raw/: extracted source data; never edit these files.
- data/processed/: generated, reproducible derivatives.
- docs/: dataset dictionary, methodology and decisions.
- src/edutrace/: reusable analysis and ML code.
- scripts/: command-line entry points, Weka setup and experiment runners.
- notebooks/: exploratory work only; final results should be reproducible from scripts.
- experiments/weka/: Weka stage datasets, raw outputs, metadata and summary CSV.
- reports/: generated tables, figures and final report material.

## Quick start — Python preparation
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    python scripts/audit_dataset.py
    python scripts/visualize_dataset.py
    python scripts/analyze_dataset.py
    python scripts/run_baselines.py
    python scripts/summarize_baselines.py

## Required Weka workflow (Ubuntu/WSL)
    bash scripts/bootstrap_weka_ubuntu.sh
    bash scripts/run_weka_repeated_cv.sh

This runs three 10-fold cross-validation repetitions (seeds 1, 7, 42), aggregates mean ± standard deviation, and regenerates the comparison charts.

See [Weka experiment instructions](experiments/weka/README.md), [Weka result interpretation](reports/tables/weka_results_summary.md), [exploratory analysis](reports/tables/exploratory_analysis.md), and the [full technical report](reports/project_report.md).

## Methodological safeguards
- G1 and G2 are not automatically considered leakage. They are unavailable for early prediction, but legitimate predictors for later prediction.
- Any learned preprocessing, feature selection, clustering or dimensionality reduction must be fitted on training data only within each validation fold.
- The held-out test set must not influence feature selection or hyperparameter tuning.
- Associations and feature importance are predictive evidence, not causal explanations.
- Raw source files are immutable; generated outputs belong in data/processed/ or reports/.

## Data source
Cortez and Silva, Using data mining to predict secondary school student performance, 2008. UCI Machine Learning Repository, Student Performance dataset:
https://archive.ics.uci.edu/dataset/320/student+performance

## Presentation handoff

The presentation team should start with [docs/presentation_handoff.md](docs/presentation_handoff.md). It contains the problem formulation, dataset explanation, prediction stages, model descriptions, evaluation method, full results, interpretation, limitations, reproducibility commands and likely Q&A. The slide deck itself is intentionally not part of this repository yet; it is delegated to the other team members.

The completed core study is the three-model Weka regression comparison across three prediction stages, evaluated with repeated 10-fold cross-validation (seeds 1, 7 and 42). Optional K-Means and other exploratory research questions listed above are not completed deliverables and must not be described as completed experiments.
