# Reproducibility and environment

## Tested environment

The completed experiment was run on the project owner's Ubuntu 24.04 WSL environment.

| Component | Recorded version / configuration |
|---|---|
| Python | 3.12.3 |
| pandas | 3.1.1 |
| NumPy | 2.5.5 |
| scikit-learn | 1.9.1 |
| Matplotlib | 3.11.2 |
| python-pptx | 1.0.2 (presentation build) |
| Weka | 3.8.7 (portable distribution) |
| Java | OpenJDK 21.0.13.1 |
| Weka memory | `-Xmx1g` |
| Java compatibility | `--add-opens java.base/java.lang=ALL-UNNAMED` |

`requirements.txt` specifies minimum versions rather than a fully pinned lockfile. The table above records the environment used for this run; it is not a guarantee that every newer dependency version produces byte-identical output.

## 1. Obtain the data

The selected source file is `data/raw/student-mat.csv`. It is included in the repository working tree. To fetch the official UCI archive if it is absent:

```bash
python3 scripts/download_data.py
```

The downloader does not overwrite an existing Mathematics CSV. Check its integrity and provenance against [the dataset card](dataset_card.md).

## 2. Create the Python environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 3. Audit and generate descriptive artifacts

```bash
.venv/bin/python scripts/audit_dataset.py
.venv/bin/python scripts/visualize_dataset.py
.venv/bin/python scripts/analyze_dataset.py
```

These commands write audit JSON, descriptive tables, correlation tables and figures under `reports/`.

## 4. Prepare Weka

On Ubuntu/WSL:

```bash
bash scripts/bootstrap_weka_ubuntu.sh
```

The script downloads portable Weka 3.8.7 and extracts the numerical Java dependencies into the user's local Weka directory. It does not install Weka into the repository. The tested default locations are:

- `$HOME/.local/share/weka/weka-3-8-7/weka.jar`
- `$HOME/.local/share/weka/deps/extracted/usr/share/java/`

The runner also supports `WEKA_DIR`, `WEKA_JAR`, `WEKA_DEPS`, and `JAVA_BIN` overrides. Inspect the shell scripts before running them in a different environment.

## 5. Run the primary experiment

```bash
bash scripts/run_weka_repeated_cv.sh
```

This invokes the single-seed runner for seeds 1, 7 and 42, then aggregates results and regenerates MAE/RMSE/correlation figures. Expected primary outputs:

- `experiments/weka/results.csv` — seed 1 results.
- `experiments/weka/repeated/seed_7/results.csv`.
- `experiments/weka/repeated/seed_42/results.csv`.
- `experiments/weka/results_all_seeds.csv` — 27 rows.
- `experiments/weka/results_aggregated.csv` — 9 stage/model groups.
- `experiments/weka/run_metadata.txt` and per-seed metadata.
- Raw Weka `.txt` logs and stage ARFF files.
- `reports/figures/weka_mae.png`, `weka_rmse.png`, `weka_correlation.png`.

## 6. Generate prediction-level error diagnostics

This optional extension exports Weka out-of-fold predictions for the same 27 model-stage-seed runs, then generates residual and grade-band analyses:

```bash
bash scripts/run_weka_prediction_diagnostics.sh
```

See [Weka prediction diagnostics](WEKA_PREDICTION_DIAGNOSTICS.md) for the missing-REPTree-output caveat and the metric cross-check.

## 7. Build the eight-slide PowerPoint

```bash
.venv/bin/python scripts/build_presentation.py
```

The output is presentation/EduTrace_8_Slide_Presentation.pptx. The slide order follows the eight required sections on page 20 of the course brief. Speaker notes are maintained in PRESENTER_NOTES.md.

## 8. Run checks

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m compileall -q scripts
bash -n scripts/*.sh
git diff --check
```

## Reproducibility caveats

- Re-running overwrites generated result files and logs in the corresponding output directories. Preserve a copy if you need to compare historical runs.
- The portable Weka installation and extracted Java dependencies live outside Git; the bootstrap script is the setup recipe.
- The current environment is not pinned with a lockfile or container image.
- Floating-point outputs and model behavior can vary across software versions and platforms.
- The project has a local Git history but no configured remote at the time of this documentation pass.
- The Weka experiments are command-line runs. A GUI screenshot is not evidence of the actual evaluation unless it corresponds to the logged configuration.
