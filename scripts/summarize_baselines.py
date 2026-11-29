#!/usr/bin/env python3
"""Summarize and visualize the first Python reference baseline results."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "reports" / "tables" / "python_reference_baselines.csv"
TABLES = ROOT / "reports" / "tables"
FIG = ROOT / "reports" / "figures"

def main() -> None:
    df = pd.read_csv(RESULTS)
    sns.set_theme(style="whitegrid")
    fig, ax = plt.subplots(figsize=(10, 5.5))
    sns.barplot(data=df, x="stage", y="test_mae", hue="model", ax=ax)
    ax.set(title="Python reference baseline: test MAE by prediction stage",
           xlabel="Prediction stage", ylabel="Test MAE (grade points)")
    fig.tight_layout()
    fig.savefig(FIG / "baseline_test_mae.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 5.5))
    sns.barplot(data=df, x="stage", y="test_rmse", hue="model", ax=ax)
    ax.set(title="Python reference baseline: test RMSE by prediction stage",
           xlabel="Prediction stage", ylabel="Test RMSE (grade points)")
    fig.tight_layout()
    fig.savefig(FIG / "baseline_test_rmse.png", dpi=180)
    plt.close(fig)

    lines = [
        "# First Python reference baseline results",
        "",
        "## Experimental setup",
        "- Dataset: UCI Mathematics, 395 rows.",
        "- Split: fixed 80/20 train/test split, random seed 42.",
        "- Model selection estimate: 5-fold shuffled CV on the training partition.",
        "- Same split and folds reused for all models and prediction stages.",
        "- Categorical predictors one-hot encoded inside each pipeline; numeric/ordinal attributes passed through.",
        "- Models: LinearRegression, DecisionTreeRegressor (tree-family proxy only), RandomForestRegressor (100 trees).",
        "",
        "**Important:** scikit-learn DecisionTreeRegressor is not Weka REPTree. These results are exploratory Python reference baselines, not the final Weka comparison.",
        "",
        "## Test-set results",
        "",
        "| Stage | Model | MAE | RMSE | R² |",
        "|---|---|---:|---:|---:|",
    ]
    for row in df.itertuples(index=False):
        lines.append(f"| {row.stage} | {row.model} | {row.test_mae:.3f} | {row.test_rmse:.3f} | {row.test_r2:.3f} |")
    lines += [
        "",
        "## Initial interpretation",
        "",
        "1. All three model families improve substantially as intermediate grades become available. This is expected because G1/G2 directly summarize prior academic performance.",
        "2. On the early-prediction scenario, Random Forest is the strongest of these initial Python references by test MAE. The task is materially harder without G1/G2.",
        "3. On the intermediate and late scenarios, the tree-based references outperform the linear baseline on this one split, but this is not yet enough evidence to declare a universally best model.",
        "4. The late scenario has the lowest errors, but it answers a different practical question: prediction after both intermediate grades are known.",
        "5. These are one-split test estimates. Treat them as preliminary until exact Weka models are evaluated and robustness is checked.",
        "",
        "## Next experiments",
        "- Run the required Weka LinearRegression, REPTree and RandomForest models with the same prediction stages.",
        "- Compare CV variability and inspect errors for the G3 = 0 group.",
        "- Perform feature-group ablation on the early scenario.",
        "- Only then tune a small number of model-specific hyperparameters.",
        "",
        "Figures: baseline_test_mae.png and baseline_test_rmse.png.",
    ]
    (TABLES / "python_reference_baselines.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))

if __name__ == "__main__":
    main()
