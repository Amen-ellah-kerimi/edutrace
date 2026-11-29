#!/usr/bin/env python3
"""Create first descriptive plots and a concise data-profile report."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "raw" / "student-mat.csv"
FIG = ROOT / "reports" / "figures"
TABLES = ROOT / "reports" / "tables"
FIG.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)

def main() -> None:
    df = pd.read_csv(DATA, sep=";")
    sns.set_theme(style="whitegrid")

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.countplot(data=df, x="G3", color="#4776A8", ax=ax)
    ax.set(title="Final Mathematics grade distribution (G3)", xlabel="Final grade", ylabel="Number of students")
    fig.tight_layout()
    fig.savefig(FIG / "g3_distribution.png", dpi=180)
    plt.close(fig)

    corr = df[["G1", "G2", "G3"]].corr()
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(corr, annot=True, fmt=".3f", cmap="vlag", center=0, square=True, ax=ax)
    ax.set_title("Correlation among period and final grades")
    fig.tight_layout()
    fig.savefig(FIG / "grade_correlations.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 5))
    sns.regplot(data=df, x="G2", y="G3", x_jitter=0.12, y_jitter=0.12,
                scatter_kws={"alpha": 0.55, "s": 28}, line_kws={"color": "#B44A4A"}, ax=ax)
    ax.set(title="Second-period grade (G2) vs final grade (G3)",
           xlabel="Second-period grade (G2)", ylabel="Final grade (G3)")
    fig.tight_layout()
    fig.savefig(FIG / "g2_vs_g3.png", dpi=180)
    plt.close(fig)

    zeros = int((df["G3"] == 0).sum())
    report = f"""# Initial dataset findings

## Dataset integrity
- Mathematics observations: **{len(df)}**
- Attributes: **{df.shape[1]}** (32 candidate predictors and G3 target)
- Exact duplicate rows: **{int(df.duplicated().sum())}**
- Missing cells: **{int(df.isna().sum().sum())}**

## Final-grade distribution
- Mean G3: **{df.G3.mean():.3f}**
- Median G3: **{df.G3.median():.3f}**
- Standard deviation: **{df.G3.std():.3f}**
- Minimum / maximum: **{df.G3.min()} / {df.G3.max()}**
- Students with G3 = 0: **{zeros} ({zeros / len(df):.1%})**

The zero-grade observations are part of the supplied data and must not be discarded merely because they are unusual. We should inspect their profiles and understand the dataset's grading context before deciding how to treat them.

## Intermediate-grade relationships
Pearson correlations calculated on the full dataset (descriptive only):
- G1 vs G3: **{df.G1.corr(df.G3):.3f}**
- G2 vs G3: **{df.G2.corr(df.G3):.3f}**
- G1 vs G2: **{df.G1.corr(df.G2):.3f}**

These strong associations suggest that prior grades are highly informative for later prediction. They do not establish causation, and they do not mean G1/G2 should be included in an early-prediction model. We will quantify their predictive value using identical held-out splits and explicit prediction stages.

## Immediate implications
1. The dataset is small, so model complexity and validation variance matter.
2. There are no missing cells in this initial file, so imputation is not currently justified.
3. G1 and G2 are strongly correlated with G3 and each other; report early, intermediate and late prediction separately.
4. G3 has a noticeable zero-grade group; evaluate errors by grade range as well as overall MAE/RMSE.

## Figures
- reports/figures/g3_distribution.png
- reports/figures/grade_correlations.png
- reports/figures/g2_vs_g3.png

These are descriptive analyses, not final model-performance results.
"""
    (TABLES / "initial_findings.md").write_text(report, encoding="utf-8")
    print(report)

if __name__ == "__main__":
    main()
