# Project architecture and data flow

## System boundary

EduTrace is a reproducible offline ML experiment, not a deployed prediction service. It has no web API, database, user interface, online inference endpoint, automated student intervention, or production monitoring.

## High-level pipeline

```mermaid
flowchart TD
    A[UCI Student Performance archive] --> B[data/raw/student-mat.csv]
    B --> C[Audit and descriptive profiling]
    B --> D[CSV to ARFF conversion]
    D --> E[data/processed/student-mat.arff]
    E --> F[Stage-specific feature availability]
    F --> G[Weka 3.8.7: LinearRegression]
    F --> H[Weka 3.8.7: REPTree]
    F --> I[Weka 3.8.7: RandomForest]
    G --> J[Raw Weka logs]
    H --> J
    I --> J
    J --> K[Metric extraction]
    K --> L[Per-seed results]
    L --> M[Mean and sample SD across seeds]
    M --> N[Tables and MAE/RMSE/correlation figures]
    C --> O[Dataset audit, statistics, correlation analysis]
```

## Repository responsibilities

| Path | Responsibility | Source or generated? |
|---|---|---|
| `data/raw/` | Original UCI CSVs and source description | Source; do not edit |
| `data/processed/` | Weka-compatible ARFF conversion | Generated derivative |
| `scripts/` | Download, audit, conversion, experiments, aggregation and plots | Executable pipeline |
| `experiments/weka/` | Weka commands' logs, stage data, run metadata and result CSVs | Generated evidence |
| `reports/tables/` | Dataset summaries and model result tables | Generated reports |
| `reports/figures/` | Dataset exploration and model comparison figures | Generated reports |
| `reports/project_report.md` | Consolidated technical narrative | Maintained report |
| `docs/` | Dataset, protocol, architecture, governance and reproducibility docs | Maintained docs |
| `src/edutrace/` | Package namespace placeholder; currently no reusable pipeline implementation | Not the execution entry point |

## Data contracts

1. Raw source is `data/raw/student-mat.csv`, semicolon-delimited.
2. The target column is `G3`; it must remain numeric and must be the final ARFF class attribute for the Weka CLI commands (`-c last`).
3. Stage-specific datasets are derived from the same 33-column source table by removing only the unavailable grade columns.
4. Every Weka run must retain its raw text output and record its stage, classifier, seed, fold count, Weka version, Java version and options.
5. `results_all_seeds.csv` is the per-run record; `results_aggregated.csv` is derived from it.
6. Figures and narrative summaries must be regenerated from the machine-readable outputs rather than manually edited to match a preferred conclusion.

## Reproducibility boundary

The project is reproducible from the raw CSV, scripts, Python dependencies, portable Weka distribution and Java runtime. Weka and Java are installed outside the repository under the user's WSL home directory; they are not vendored into Git. See [reproducibility](reproducibility.md).

## Current architecture limitations

- Experiment orchestration is script-based; `src/edutrace/` is not yet a functional reusable package.
- There is no CI workflow or remote Git repository configured.
- The Weka runner uses command-line classifier invocations, not a GUI workflow.
- No model artifact is exported for deployment; the study records evaluation logs and metrics.
