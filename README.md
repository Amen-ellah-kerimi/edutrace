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
- Core models: Linear Regression, REPTree, Random Forest.
- Supporting analysis: descriptive statistics, feature-group ablation, and a carefully validated K-Means experiment.
- Evaluation: MAE, RMSE and R², with identical data partitions for fair comparisons.
- Portuguese dataset and additional algorithms are optional extensions.

## Repository layout
- data/raw/: original downloaded data; never edit these files.
- data/processed/: generated, reproducible derivatives.
- docs/: dataset dictionary, methodology and decisions.
- src/edutrace/: reusable analysis and ML code.
- scripts/: command-line entry points.
- notebooks/: exploratory work only; final results should be reproducible from scripts.
- experiments/: experiment configuration and result records.
- reports/: generated tables, figures and final report material.

## Quick start
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    python scripts/download_data.py
    python scripts/audit_dataset.py
    python scripts/visualize_dataset.py
    python scripts/run_baselines.py
    python scripts/summarize_baselines.py

## Methodological safeguards
- G1 and G2 are not automatically considered leakage. They are unavailable for early prediction, but legitimate predictors for later prediction.
- Any learned preprocessing, feature selection, clustering or dimensionality reduction must be fitted on training data only within each validation fold.
- The held-out test set must not influence feature selection or hyperparameter tuning.
- Associations and feature importance are predictive evidence, not causal explanations.
- Raw source files are immutable; generated outputs belong in data/processed/ or reports/.

## Data source
Cortez and Silva, Using data mining to predict secondary school student performance, 2008. UCI Machine Learning Repository, Student Performance dataset:
https://archive.ics.uci.edu/dataset/320/student+performance
