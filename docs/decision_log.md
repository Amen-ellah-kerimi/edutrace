# Decision log

| ID | Decision | Reason | Status |
|---|---|---|---|
| D-001 | Name the project EduTrace | Short name reflecting student-profile analysis and performance prediction | Accepted |
| D-002 | Use Mathematics as the primary dataset | Focused initial scope; Portuguese remains an optional replication | Accepted |
| D-003 | Predict G3 as regression | Preserves the original 0–20 grade information | Accepted |
| D-004 | Separate early/intermediate/late feature availability | Makes the role of G1 and G2 explicit and avoids misleading leakage claims | Accepted |
| D-005 | Compare Linear Regression, REPTree and Random Forest | Three complementary model families required by the assignment | Proposed |
| D-006 | Treat K-Means as supporting analysis, not the main predictor | Adds profile discovery without displacing the supervised prediction task | Proposed |
| D-007 | Keep a Python reference baseline separate from Weka results | Allows reproducible diagnostics without misrepresenting sklearn DecisionTree as Weka REPTree | Accepted |\n| D-008 | Preserve all 38 observations with G3 = 0 | They are valid source records and require investigation, not automatic deletion | Accepted |\n