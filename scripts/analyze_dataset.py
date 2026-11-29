#!/usr/bin/env python3
"""Generate descriptive association analysis for the UCI Mathematics dataset.

All associations are exploratory and computed on the full descriptive dataset.
They are not causal estimates or fold-safe feature-selection scores.
"""
from __future__ import annotations

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/raw/student-mat.csv"
FIG = ROOT / "reports/figures"
TABLES = ROOT / "reports/tables"
TARGET = "G3"


def eta_squared(frame: pd.DataFrame, feature: str, target: str) -> float:
    grouped = frame.groupby(feature, observed=True)[target]
    grand_mean = frame[target].mean()
    between = sum(len(values) * (values.mean() - grand_mean) ** 2 for _, values in grouped)
    total = ((frame[target] - grand_mean) ** 2).sum()
    return float(between / total) if total else 0.0


def main() -> None:
    FIG.mkdir(parents=True, exist_ok=True)
    TABLES.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA, sep=";")

    numeric = df.select_dtypes(include="number")
    pearson = numeric.corr(method="pearson")
    spearman = numeric.corr(method="spearman")
    pearson.to_csv(TABLES / "numeric_pearson_correlation_matrix.csv", float_format="%.4f")
    spearman.to_csv(TABLES / "numeric_spearman_correlation_matrix.csv", float_format="%.4f")

    # Full numerical correlation heatmap.
    fig, ax = plt.subplots(figsize=(12, 10))
    image = ax.imshow(pearson, vmin=-1, vmax=1, cmap="coolwarm", aspect="auto")
    ax.set_xticks(range(len(pearson.columns)), pearson.columns, rotation=55, ha="right")
    ax.set_yticks(range(len(pearson.index)), pearson.index)
    for i in range(len(pearson.index)):
        for j in range(len(pearson.columns)):
            ax.text(j, i, f"{pearson.iloc[i, j]:.2f}", ha="center", va="center", fontsize=7)
    ax.set_title("Pearson correlation matrix — numeric and ordinal-coded variables")
    fig.colorbar(image, ax=ax, label="Pearson r", shrink=0.8)
    fig.tight_layout()
    fig.savefig(FIG / "numeric_correlation_matrix.png", dpi=190)
    plt.close(fig)

    # Numeric/ordinal features: Pearson and Spearman association with G3.
    numeric_features = [c for c in numeric.columns if c != TARGET]
    rows = []
    for feature in numeric_features:
        rows.append({
            "feature": feature,
            "pearson_r": df[feature].corr(df[TARGET], method="pearson"),
            "spearman_rho": df[feature].corr(df[TARGET], method="spearman"),
        })
    numeric_assoc = pd.DataFrame(rows)
    numeric_assoc["abs_spearman"] = numeric_assoc["spearman_rho"].abs()
    numeric_assoc = numeric_assoc.sort_values("abs_spearman", ascending=False)
    numeric_assoc.to_csv(TABLES / "numeric_feature_associations_with_g3.csv", index=False, float_format="%.4f")

    plot_data = numeric_assoc.sort_values("spearman_rho")
    fig, ax = plt.subplots(figsize=(9, 7))
    ax.barh(plot_data["feature"], plot_data["spearman_rho"])
    ax.axvline(0, linewidth=0.8)
    ax.set_xlabel("Spearman rank correlation with G3")
    ax.set_title("Numeric / ordinal-coded feature associations with final grade")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(FIG / "g3_numeric_feature_associations.png", dpi=190)
    plt.close(fig)

    # Nominal features: eta-squared measures how much observed G3 variance is
    # associated with group membership. It is descriptive, not causal.
    nominal = [c for c in df.columns if c != TARGET and c not in numeric.columns]
    cat_rows = [{"feature": c, "eta_squared": eta_squared(df, c, TARGET),
                 "groups": int(df[c].nunique())} for c in nominal]
    cat_assoc = pd.DataFrame(cat_rows).sort_values("eta_squared", ascending=False)
    cat_assoc.to_csv(TABLES / "categorical_feature_associations_with_g3.csv", index=False, float_format="%.4f")

    fig, ax = plt.subplots(figsize=(9, 6))
    cat_plot = cat_assoc.sort_values("eta_squared")
    ax.barh(cat_plot["feature"], cat_plot["eta_squared"])
    ax.set_xlabel("Eta-squared (descriptive between-group variance share)")
    ax.set_title("Nominal feature associations with final grade")
    ax.grid(axis="x", alpha=0.25)
    fig.tight_layout()
    fig.savefig(FIG / "g3_categorical_associations.png", dpi=190)
    plt.close(fig)

    top_num = numeric_assoc.head(8)
    top_cat = cat_assoc.head(5)
    lines = [
        "# Exploratory dataset analysis", "",
        "## Scope and interpretation", "",
        f"This report analyzes the {len(df)} Mathematics records in `data/raw/student-mat.csv`. "
        "It is descriptive exploration, not a causal study and not a feature-selection procedure. "
        "All association scores below use the full dataset; they must not be presented as validation-fold model importance.", "",
        "## Correlation matrix", "",
        "The full Pearson matrix is available as `numeric_pearson_correlation_matrix.csv` and "
        "`numeric_correlation_matrix.png`. A Spearman matrix is also provided. The numeric matrix includes "
        "ordinal-coded fields such as studytime, famrel and health; Pearson treats their codes as equally spaced, "
        "so Spearman is included as a rank-based sensitivity view. Nominal categories are intentionally excluded "
        "rather than assigned arbitrary integer codes.", "",
        "## Numeric and ordinal-coded associations with G3", "",
        "| Feature | Pearson r | Spearman rho |", "|---|---:|---:|",
    ]
    for row in top_num.itertuples():
        lines.append(f"| {row.feature} | {row.pearson_r:.3f} | {row.spearman_rho:.3f} |")
    lines += ["", "The grade-history variables dominate the association ranking. This is expected: G1 and G2 are "
              "earlier assessments of the same subject and become available only at later prediction times. "
              "Their high association motivates the three-stage design; it does not justify including them in the early model.", "",
              "## Nominal feature associations", "",
              "For nominal variables, eta-squared summarizes the share of observed G3 variance associated with group membership. "
              "It is a descriptive effect-size summary, not a causal effect and not a substitute for properly validated predictive importance.", "",
              "| Feature | Eta-squared | Groups |", "|---|---:|---:|"]
    for row in top_cat.itertuples():
        lines.append(f"| {row.feature} | {row.eta_squared:.3f} | {row.groups} |")
    lines += ["", "## Generated artifacts", "",
              "- `reports/figures/numeric_correlation_matrix.png` — full Pearson matrix.",
              "- `reports/figures/g3_numeric_feature_associations.png` — numeric/ordinal rank associations with G3.",
              "- `reports/figures/g3_categorical_associations.png` — nominal-feature eta-squared summaries.",
              "- `reports/tables/numeric_pearson_correlation_matrix.csv` and `numeric_spearman_correlation_matrix.csv`.",
              "- `reports/tables/numeric_feature_associations_with_g3.csv` and `categorical_feature_associations_with_g3.csv`.", "",
              "## Cautions", "",
              "- Correlation does not imply causation.",
              "- Correlations among predictors can indicate redundancy or multicollinearity; they do not alone prove harm to a model.",
              "- Ordinal codes are not guaranteed to be interval-scaled.",
              "- Small category groups can produce unstable descriptive summaries.",
              "- These full-data summaries are for understanding the dataset, not selecting features based on cross-validation outcomes.", ""]
    (TABLES / "exploratory_analysis.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated correlation matrices, association tables and figures for {len(df)} records.")


if __name__ == "__main__":
    main()
