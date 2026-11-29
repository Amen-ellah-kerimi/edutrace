# Responsible use, risks and limitations

## Intended role

EduTrace is a course project and retrospective research exercise. It estimates a historical final grade from a small public dataset. It is not a validated student-support product and must not be used to make consequential decisions about real students.

## High-impact context

Academic predictions can affect how students are perceived, supported or treated. A numerical estimate may be mistaken for ability, effort, potential or a fixed future outcome. The model does not measure those constructs.

## Key risks

| Risk | Why it matters | Current mitigation / boundary |
|---|---|---|
| Population shift | Two Portuguese schools do not represent every school or country | State the source population; no Tunisia/general-population claim |
| Historical bias | Past institutional and social patterns can be reproduced | No causal or fairness claim; do not deploy for decisions |
| Proxy attributes | Family, demographic and lifestyle fields may proxy sensitive context | Treat associations descriptively; avoid moralizing interpretations |
| Target leakage / timing error | G1/G2 are unavailable at early prediction time | Explicit early/intermediate/late feature sets |
| Small sample | Metrics and subgroup estimates may be unstable | Repeated CV reported; still no external validation |
| Misinterpretation of scores | Correlation can be mistaken for accuracy or probability | Define MAE/RMSE/correlation separately |
| Overclaiming | Exploratory plots can be mistaken for model importance | Clearly separate descriptive association from predictive evidence |
| Automated harm | Individual predictions could stigmatize students | No deployment or automated action; human support only in any hypothetical future use |

## Sensitive attributes and subgroup fairness

The dataset includes sex, age, family, relationship, health and alcohol-consumption questionnaire variables. Their presence does not justify using them in a real educational decision system. The current project has not completed a fairness audit, subgroup calibration analysis, disparate error analysis, or legal review. Do not claim that the models are fair or unbiased.

## Interpretability

LinearRegression coefficients and REPTree splits can be inspected, but they are not causal explanations. RandomForest is an ensemble and is less directly interpretable. The current project does not report validated model-specific feature importance.

## Individual-level predictions

The study reports aggregate cross-validation metrics. It does not provide calibrated prediction intervals or a validated confidence score for an individual student. A model output must never be presented as certainty.

## Conditions for any future deployment research

At minimum: independent local data; stakeholder and institutional review; lawful data governance; data minimization; explicit purpose limitation; consent/appropriate legal basis; subgroup performance and fairness analysis; calibration and uncertainty; human oversight; appeal/correction pathways; security controls; monitoring for drift; and a documented process to withdraw the system if harm is detected.

## Bottom line

Use EduTrace to learn about regression, evaluation design and responsible ML reporting—not to rank, label, punish, admit, exclude or allocate resources to students.
