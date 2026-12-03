# EduTrace — presentation and team handoff

> Purpose: this document is the presentation team's technical source of truth. It explains what was implemented, how to reproduce it, what the results mean, and what must not be claimed. The editable eight-slide PowerPoint is at [presentation/EduTrace_8_Slide_Presentation.pptx](../presentation/EduTrace_8_Slide_Presentation.pptx); use the [presentation brief](PRESENTATION_BRIEF.md) and [presenter notes](PRESENTER_NOTES.md) to prepare and rehearse.

## 1. Project at a glance

**Title:** EduTrace — Student Academic Performance Prediction and Analysis  
**Assigned topic:** Project 4 — Prédiction de la réussite ou de l’échec scolaire  
**Course:** Introduction to Artificial Intelligence  
**Primary task:** Predict the final Mathematics grade (G3) as a numeric value from 0 to 20.  
**Dataset:** UCI Student Performance — Mathematics subset (395 students, 33 columns).  
**Required tool:** Weka.  
**Presentation requirement:** 10–12 minutes, followed by 5 minutes of questions. Every team member must speak and be able to explain the complete project.

The assignment allows predicting a final grade or identifying students at risk. We chose **regression** because it preserves the original grade information instead of converting it into a pass/fail label with an arbitrary threshold.

## 2. Problem formulation

Given information available about a student at a particular point in the school year, estimate their final Mathematics grade G3.

This is a supervised regression problem:
- Each row represents one student.
- Input features describe school, demographic, family, study, support, social, lifestyle and academic-history information.
- The target is G3, a numeric grade on a 0–20 scale.
- The model learns relationships between the inputs and G3 from historical examples, then predicts grades for unseen folds.

**Important:** the project estimates grades; it does not diagnose students, prove why a student succeeds or fails, or establish causal relationships.

## 3. Dataset

Source: Cortez and Silva (2008), UCI Student Performance dataset  
https://archive.ics.uci.edu/dataset/320/student+performance

The archive provides Mathematics (395 records) and Portuguese (649 records) subject datasets. This project uses Mathematics only. The source notes that 382 students appear in both subject files, so the two files must not be naively concatenated and treated as independent observations.

### Dataset audit
- 395 observations.
- 33 attributes in total: 32 candidate predictors and target G3.
- 0 missing cells in the Mathematics CSV.
- 0 duplicate rows in the audited data.
- G3 ranges from 0 to 20.
- The 38 observations with G3 = 0 were retained; they are source records and were not silently discarded.

The complete attribute-by-attribute dictionary is in [dataset.md](dataset.md). It groups the variables into:
- School and demographics
- Family context
- School choice and support
- Study and academic history
- Social, lifestyle and health
- Intermediate grades G1 and G2

Some variables are ordinal codes (for example study time and family relationship quality). Their integer codes should not automatically be interpreted as precise continuous measurements.

## 4. Prediction timing: the central experiment

We compare three realistic moments at which a prediction might be made. The only change between stages is whether previous grades are available.

| Stage | Available grade history | Predictors | Meaning |
|---|---|---:|---|
| Early | Neither G1 nor G2 | 30 | Prediction before either intermediate grade is known |
| Intermediate | G1 only | 31 | Prediction after the first-period grade |
| Late | G1 and G2 | 32 | Prediction after the second-period grade |

G1 and G2 are strong indicators of academic progress and are legitimate inputs when the prediction is made after those grades become available. They must be excluded from an early prediction. Including them in the late scenario is **not automatically data leakage**; it reflects a later prediction time.

Do not call the late model an early-warning model. Its information is available only after G2.

## 5. Models implemented in Weka

All three required model families were run in Weka 3.8.7.

### LinearRegression
A linear model that estimates a weighted combination of the input attributes. It is a useful baseline and is relatively interpretable, but it may not capture complex nonlinear relationships.

Configuration: Weka default options.

### REPTree
A regression decision tree. It recursively splits the data into regions and predicts a value for each resulting leaf. Weka's REPTree uses reduced-error pruning to limit unnecessary tree complexity.

Configuration: Weka default options; the tree's random seed was aligned with the cross-validation seed.

### RandomForest
An ensemble of decision trees trained with randomness in the training samples and candidate features. Predictions are combined across trees, often improving robustness and capturing nonlinear patterns.

Configuration: 100 trees (`-I 100`), automatic feature count (`-K 0`), random seed aligned with the cross-validation seed.

No hyperparameter search was performed. These are baseline comparisons, not proven optimal configurations.

## 6. Evaluation method and metrics

We used **10-fold cross-validation**, repeated with random seeds **1, 7 and 42**.

In 10-fold cross-validation, the dataset is divided into ten parts. Each part is held out once for evaluation while the other nine parts are used for training. The process yields predictions for all observations across the ten runs. Repeating the procedure with three seeds checks whether the comparison is sensitive to one particular fold partition.

- 3 prediction stages × 3 models × 3 seeds = **27 Weka evaluations**.
- Within each stage and seed, all three models use the same fold configuration to make the comparison fairer.
- Reported aggregate values are mean ± sample standard deviation across the three 10-fold runs.
- The same three-seed protocol is used for all models and stages.

### Metrics
- **MAE (Mean Absolute Error):** average absolute difference between predicted and actual grades. It is in grade points and is the primary metric. Lower is better.
- **RMSE (Root Mean Squared Error):** square root of the average squared prediction error. It penalizes large mistakes more strongly than MAE. Lower is better.
- **Correlation coefficient:** indicates how closely predicted and actual values vary together. Higher is better, but correlation alone does not mean predictions have small errors.

No hyperparameter tuning was performed. These repeated cross-validation results are not an untouched external test set and do not prove generalization to other schools.

## 7. Results

Values are mean ± sample standard deviation over the three seeds. MAE and RMSE are measured in grade points.

| Stage | Model | MAE ↓ | RMSE ↓ | Correlation ↑ |
|---|---|---:|---:|---:|
| Early | LinearRegression | 3.4191 ± 0.0383 | 4.4717 ± 0.0198 | 0.3041 |
| Early | REPTree | **3.1153 ± 0.0444** | 4.1703 ± 0.0394 | 0.4273 |
| Early | RandomForest | 3.1326 ± 0.0019 | **4.1208 ± 0.0130** | **0.4420** |
| Intermediate | LinearRegression | 2.0745 ± 0.0194 | 2.8207 ± 0.0088 | 0.7890 |
| Intermediate | REPTree | **1.9707 ± 0.0680** | **2.7752 ± 0.0557** | 0.7979 |
| Intermediate | RandomForest | 2.1779 ± 0.0369 | 2.9928 ± 0.0112 | **0.8045** |
| Late | LinearRegression | 1.2856 ± 0.0187 | **2.0015 ± 0.0032** | 0.8995 |
| Late | REPTree | **1.1647 ± 0.0141** | 2.0817 ± 0.1170 | 0.8925 |
| Late | RandomForest | 1.4970 ± 0.0109 | 2.1793 ± 0.0123 | **0.9010** |

### What the results tell us

1. **Prediction timing matters strongly.** Errors fall when G1 and then G2 become available. Previous grades contain substantial information about the final grade.
2. **Early prediction is difficult.** Early MAE is around 3.1–3.4 grade points, and early RMSE is around 4.1–4.5.
3. **REPTree has the lowest MAE in all three stages.** Its MAE is 3.1153 early, 1.9707 intermediate and 1.1647 late.
4. **The best model depends on the metric.** Early: RandomForest has the lowest RMSE. Intermediate: REPTree leads on MAE and RMSE. Late: REPTree has the lowest MAE, while LinearRegression has the lowest RMSE.
5. **A more complex model does not automatically win.** RandomForest does not dominate every stage or metric.
6. The largest standard deviation in the aggregate table is late-stage REPTree RMSE (0.1170), so that result deserves a little extra caution.

### Charts and exploratory analysis

Use these figures where they support the story:
- [Final-grade distribution](../reports/figures/g3_distribution.png)
- [Full numeric correlation matrix](../reports/figures/numeric_correlation_matrix.png)
- [Numeric/ordinal feature associations with G3](../reports/figures/g3_numeric_feature_associations.png)
- [Nominal feature associations with G3](../reports/figures/g3_categorical_associations.png)
- [MAE comparison](../reports/figures/weka_mae.png)
- [RMSE comparison](../reports/figures/weka_rmse.png)
- [Prediction correlation comparison](../reports/figures/weka_correlation.png)

For the full technical narrative, see [the project report](../reports/project_report.md). The detailed correlation methodology and data cautions are in [exploratory analysis](../reports/tables/exploratory_analysis.md).

The charts compare all three models across early, intermediate and late prediction. Explain the axes and remind the audience that lower error is better.

## 8. Limitations and responsible interpretation

- **Small sample:** 395 Mathematics records are not enough to represent every student population.
- **Limited geography:** the data comes from two Portuguese secondary schools. Results cannot be assumed to transfer to Tunisian schools, curricula or grading practices.
- **Observational data:** model associations do not prove that a family, social or lifestyle factor causes academic performance.
- **Prediction timing:** the late-stage result uses G1 and G2 and must not be described as an early-warning result.
- **Validation scope:** repeated cross-validation improves robustness over a single split, but is not external validation on a new school or year.
- **No tuning:** model settings are baseline settings, not optimized settings.
- **Grade-zero records:** 38 G3=0 observations were retained; do not silently remove or reinterpret them.
- **Metric nuance:** MAE, RMSE and correlation answer different questions. Do not select a model from correlation alone.

## 9. Reproduction guide

Repository root: `/home/amen/ws/mp_esrv_ws/ai_ws/edutrace` (Ubuntu/WSL).

### Re-run the experiments
```bash
bash scripts/bootstrap_weka_ubuntu.sh
bash scripts/run_weka_repeated_cv.sh
```

### Run project checks
```bash
.venv/bin/python -m unittest discover -s tests -v
```

### Important artifacts
- `data/raw/student-mat.csv` — source Mathematics CSV.
- `data/processed/student-mat.arff` — Weka-ready dataset.
- `experiments/weka/results_all_seeds.csv` — all 27 evaluation rows.
- `experiments/weka/results_aggregated.csv` — mean and standard deviation summary.
- `experiments/weka/results.csv` — seed 1 results.
- `experiments/weka/repeated/seed_7/` and `seed_42/` — repeat outputs.
- `experiments/weka/*.txt` and repeat folders — raw Weka logs.
- `experiments/weka/run_metadata.txt` — recorded environment and options.
- `reports/tables/weka_results_summary.md` — concise results analysis.
- `reports/figures/` — dataset exploration and Weka MAE/RMSE/correlation charts.
- `reports/project_report.md` — full technical report.
- `reports/tables/exploratory_analysis.md` — correlation and association analysis.

Weka 3.8.7 is installed as a portable user-local distribution at `~/.local/share/weka/weka-3-8-7`; the machine's older system Weka 3.6.14 was not used for the final RandomForest regression experiments. The bootstrap script handles the portable setup and dependencies.

## 10. Presentation preparation checklist

The presentation team should build a 10–12 minute explanation, followed by preparation for 5 minutes of questions. A sensible narrative is:

1. Problem and objective: what is being predicted and why.
2. Dataset and source: what the 395 records and 33 attributes represent.
3. Three prediction timings: why G1/G2 availability changes the problem.
4. Three Weka algorithms: simple explanation of each.
5. Cross-validation and metrics: what 10-fold CV, MAE and RMSE mean.
6. Results: use the MAE and RMSE charts and explain the metric-dependent winners.
7. Interpretation, limitations and conclusion.

Do not spend the presentation reading every table cell. Highlight the trend across prediction stages and explain one or two model comparisons.

### Questions every team member should be ready to answer
- Why did we choose regression instead of pass/fail classification?
- What exactly is G3? What are G1 and G2?
- Why are there three prediction stages?
- Why is G1/G2 not leakage in the later stages?
- What is the difference between LinearRegression, REPTree and RandomForest?
- What does 10-fold cross-validation do?
- What do MAE and RMSE mean, and why can their model rankings differ?
- Which model is best in each stage, and according to which metric?
- Why does late-stage prediction perform better?
- What are the dataset's main limitations?
- Can we claim the model will work for Tunisian students? (No; that needs local data and external validation.)

## 11. Project state and Git

The implementation, 27 Weka evaluations, aggregated results, figures and technical documentation are present in the local repository on branch `main`. No Git remote is configured yet, so the repository has not been published to GitHub.

## 12. Source and supporting documents

- Dataset source and citation: [UCI Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance)
- Dataset dictionary and audit notes: [dataset.md](dataset.md)
- Exact experiment protocol: [experimental_protocol.md](experimental_protocol.md)
- Weka command and output guide: [Weka README](../experiments/weka/README.md)
- Full metric table and interpretation: [Weka result summary](../reports/tables/weka_results_summary.md)
- Project overview: [README](../README.md)

---
**Status:** Weka implementation, repeated evaluation, prediction-level error diagnostics, results aggregation, exploratory correlation analysis, detailed methodology, eight-slide PowerPoint and presenter notes are present. A training-size learning-curve experiment and model-specific feature-importance study have not been run. Team speaking allocation and rehearsal remain to be completed.


## Documentation references

The repository now has a structured ML documentation set. Start with [`docs/README.md`](README.md), then consult the [dataset card](dataset_card.md), [experiment registry](experiments/README.md), [evaluation report](evaluation.md), [model cards](model_cards/README.md), [reproducibility guide](reproducibility.md), and [responsible-use statement](responsible_use.md). The consolidated narrative remains [`reports/project_report.md`](../reports/project_report.md).

Do not describe learning curves, feature importance, feature-group ablation, hyperparameter optimization, K-Means or external validation as completed. They are explicitly registered as future experiments.
