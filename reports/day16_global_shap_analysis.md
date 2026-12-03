# Day 16 — Global SHAP Explainability Analysis

## 1. Objective
Generate global SHAP explanations for the frozen Tuned Random Forest model to understand which transformed features influence its predictions of the historical bad-risk class.

## 2. Methodology
- Loaded the frozen model from `outputs/day13_tuning/tuned_random_forest.joblib`.
- Reproduced the original stratified data split using random state 42.
- Training partition: 600 records.
- Validation partition: 200 records.
- Reserved test partition: 200 records.
- Used only the validation partition for SHAP explanations.
- Applied the saved preprocessing pipeline to transform the validation records into 26 features.
- Used SHAP TreeExplainer with the underlying Random Forest.
- Explained class 1 (`bad`).
- Calculated mean absolute SHAP values across validation records.

## 3. Global Feature Importance

| Rank | Feature | Mean Absolute SHAP |
|---:|---|---:|
| 1 | Checking account — Unknown | 0.095156 |
| 2 | Duration | 0.056379 |
| 3 | Checking account — little | 0.056274 |
| 4 | Credit amount | 0.027759 |
| 5 | Saving accounts — little | 0.026035 |
| 6 | Checking account — moderate | 0.018025 |
| 7 | Age | 0.017123 |
| 8 | Saving accounts — Unknown | 0.013810 |
| 9 | Job | 0.012192 |
| 10 | Purpose — radio/TV | 0.011237 |

## 4. Interpretation
Checking-account categories and loan duration have the highest average absolute SHAP contributions in the validation explanations. Credit amount and saving-account categories also contribute to the model's predictions.

The `Unknown` checking-account category has the highest global importance. This category represents missing account information handled by the preprocessing pipeline. Its importance indicates that the model uses the missingness category when producing predictions; it does not establish that missing information causes credit risk.

Mean absolute SHAP values measure contribution magnitude, not direction. The global bar ranking alone does not show whether a feature increases or decreases a particular prediction.

## 5. Generated Artifacts
- `outputs/day16_shap/global_shap_importance.csv`
- `outputs/day16_shap/global_shap_bar.png`
- `outputs/day16_shap/global_shap_summary.png`
- `outputs/day16_shap/validation_bad_class_shap_values.npy`
- `outputs/day16_shap/validation_records.csv`

## 6. Data Protection and Validation Boundary
The reserved 200-record test partition was not used for SHAP calculation. The analysis used only the 200-record validation partition.

## 7. Limitations
- SHAP explains model behaviour, not causal relationships.
- The analysis concerns historical good/bad labels, not independently observed future defaults over a defined horizon.
- The dataset has missing account information and limited borrower financial attributes.
- These explanations do not establish fairness or justify automated lending decisions.
- Findings are exploratory and specific to this fitted model and validation sample.

## 8. Day 16 Status
Global SHAP explanations and plots generated successfully. Individual explanations and comparison with statistical/WoE findings remain separate tasks.
