# Decision log

| ID | Decision | Reason | Status |
|---|---|---|---|
| D-001 | Name the project EduTrace | Short name reflecting student-profile analysis and performance prediction | Accepted |
| D-002 | Use Mathematics as the primary dataset | Focused initial scope; Portuguese remains an optional replication | Accepted |
| D-003 | Predict G3 as regression | Preserves the original 0–20 grade information | Accepted |
| D-004 | Separate early/intermediate/late feature availability | Makes the role of G1 and G2 explicit and avoids misleading leakage claims | Accepted |
| D-005 | Compare LinearRegression, REPTree and RandomForest in Weka | Three complementary model families form the supervised baseline | Accepted |
| D-006 | Treat K-Means as supporting analysis, not the main predictor | Adds profile discovery without displacing the supervised prediction task | Proposed |
| D-007 | Keep Python reference baselines separate from Weka results | Prevents sklearn DecisionTree from being misrepresented as Weka REPTree | Accepted |
| D-008 | Preserve all 38 observations with G3 = 0 | They are valid source records and require investigation, not automatic deletion | Accepted |
| D-009 | Use Weka 3.8.7 for the regression experiments | Weka 3.6.14 RandomForest cannot handle a numeric class; 3.8.7 passed a numeric-target regression smoke test | Accepted |
| D-010 | Use 10-fold cross-validation with seed 1 for the baseline | Same fold configuration for the three models; reproducible initial comparison | Accepted |

| D-011 | Repeat 10-fold cross-validation with seeds 1, 7 and 42 and report mean ± sample standard deviation | Reduce dependence on one fold partition and provide a more stable baseline comparison | Accepted |
| D-012 | Treat the presentation handoff as the canonical source for slide preparation | Give teammates a complete explanation of implemented work without creating the slide deck on their behalf | Accepted |

| D-013 | Establish a documentation index, dataset card, model cards, experiment registry, reproducibility guide and responsible-use statement | Make the study auditable and distinguish completed evidence from planned work | Accepted |
| D-014 | Keep learning curves, feature importance, ablation, tuning and K-Means marked as not run until evidence exists | Prevent documentation and presentation from overstating the completed work | Accepted |
