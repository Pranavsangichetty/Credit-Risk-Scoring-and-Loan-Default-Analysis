# Day 4 — Explainability and Fairness Analysis

## 1. Objective

The objective of Day 4 is to explain the credit-risk models using SHAP and evaluate model performance across different customer subgroups based on Sex and Age.

## 2. SHAP Analysis

SHAP (SHapley Additive exPlanations) was used to understand how individual features contribute to the models' bad-risk prediction.

The trained Random Forest and Logistic Regression models were analyzed after applying the same preprocessing pipeline used during model training.

### Random Forest SHAP output files

- `outputs/shap/shap_summary.png`
- `outputs/shap/shap_feature_importance.png`
- `outputs/shap/shap_feature_importance.csv`

### Logistic Regression SHAP output files

- `outputs/shap_logistic/shap_summary_logistic.png`
- `outputs/shap_logistic/shap_feature_importance_logistic.png`
- `outputs/shap_logistic/shap_feature_importance_logistic.csv`

## 3. Important Features from Random Forest SHAP

The main features with the highest mean absolute SHAP values were:

| Feature | Mean Absolute SHAP |
|---|---:|
| Checking account — Unknown | 0.09477 |
| Duration | 0.06270 |
| Checking account — little | 0.04780 |
| Credit amount | 0.03782 |
| Saving accounts — little | 0.03238 |
| Age | 0.02278 |
| Housing — own | 0.01803 |
| Checking account — moderate | 0.01787 |
| Saving accounts — Unknown | 0.01708 |
| Purpose — radio/TV | 0.01505 |

### Feature interpretation

- **Checking account:** Checking-account categories have a strong influence on the model's bad-risk prediction.
- **Duration:** Higher loan duration generally contributes more toward bad-risk prediction.
- **Credit amount:** Higher credit amounts generally show a stronger contribution toward bad-risk prediction.
- **Saving accounts:** The `little` savings category has a relatively strong contribution.
- **Age:** Age has a measurable influence on the prediction. Lower age values tend to contribute more toward bad-risk prediction in the SHAP analysis.
- **Housing:** The `own` housing category has a noticeable contribution, mainly toward lower bad-risk prediction.
- **Purpose:** Some loan-purpose categories, particularly `radio/TV`, have a measurable contribution.

SHAP values represent model contribution and do not prove that a feature causes loan default.

## 4. Logistic Regression SHAP Analysis

SHAP analysis was also performed for the Logistic Regression model to provide an additional model-level explanation.

The main features with the highest mean absolute SHAP values were:

| Feature | Mean Absolute SHAP |
|---|---:|
| Checking account — Unknown | 0.480412 |
| Duration | 0.352372 |
| Checking account — little | 0.265005 |
| Saving accounts — little | 0.233624 |
| Purpose — radio/TV | 0.161494 |
| Checking account — moderate | 0.127467 |
| Saving accounts — Unknown | 0.096983 |
| Sex — male | 0.096614 |
| Housing — own | 0.093940 |
| Saving accounts — moderate | 0.091664 |

### Logistic Regression feature interpretation

The Logistic Regression SHAP results show that checking-account status and loan duration have the strongest contributions among the analyzed features. Saving-account categories, loan purpose, sex, and housing also contribute to the model's predictions.

The Logistic Regression SHAP analysis provides model-specific feature contribution information and should not be interpreted as evidence of causal relationships.

## 5. Sex Subgroup Descriptive Diagnostic (Full Dataset)

The Random Forest model was evaluated separately for female and male customers.

| Sex | Samples | Actual Bad Rate | Predicted Bad Rate | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Female | 310 | 35.16% | 39.68% | 85.16% | 75.61% | 85.32% | 80.17% |
| Male | 690 | 27.68% | 29.13% | 87.54% | 76.12% | 80.10% | 78.06% |

### Observation

The female subgroup has a higher actual bad-risk rate and a higher predicted bad-risk rate than the male subgroup. Model performance is relatively similar across the two groups, although recall is higher for the female subgroup.

## 6. Age Subgroup Descriptive Diagnostic (Full Dataset)

Customers were divided into three age groups:

- Young: `<30`
- Middle: `30–44`
- Older: `45+`

| Age Group | Samples | Actual Bad Rate | Predicted Bad Rate | Accuracy | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Young (<30) | 371 | 36.93% | 42.05% | 83.02% | 73.72% | 83.94% | 78.50% |
| Middle (30–44) | 428 | 26.40% | 25.70% | 89.49% | 80.91% | 78.76% | 79.82% |
| Older (45+) | 201 | 24.88% | 28.86% | 88.06% | 72.41% | 84.00% | 77.78% |

### Observation

The Young subgroup has the highest actual and predicted bad-risk rates. The model performance varies across age groups, with the Middle subgroup having the highest accuracy and the Young subgroup having the lowest accuracy.

## 7. Fairness Summary

The full-dataset subgroup analysis provides descriptive diagnostics showing differences in prediction rates and performance metrics across Sex and Age groups.

An independent 200-row holdout fairness analysis was also completed to provide a separate validation view. The holdout analysis evaluated Sex and Age subgroups and identified differences in predicted bad-risk rates and performance metrics across groups.

For Sex, the holdout results showed a higher predicted bad-risk rate for the female subgroup than for the male subgroup. For Age, the predicted bad-risk rate was highest for the Young subgroup, followed by the Older and Middle subgroups.

These differences are descriptive observations and should not be interpreted as definitive evidence of fairness or unfairness. A complete fairness assessment would require predefined fairness criteria, statistical uncertainty analysis, and additional validation where appropriate.

## 8. Limitations

The full-dataset subgroup analysis was performed on the complete dataset of 1,000 records. Therefore, those results are descriptive and should not be treated as unbiased holdout-set performance estimates.

An independent 200-row holdout fairness analysis was performed separately using the holdout prediction results. Although this provides a separate validation view, the subgroup sample sizes are limited, so the observed differences should be interpreted cautiously.

The SHAP results explain model behavior and feature contributions but do not establish causal relationships between the features and loan default.

The model artifacts were loaded using scikit-learn 1.9.1 while they were originally saved using scikit-learn 1.8.0, which generated an `InconsistentVersionWarning`. The analysis completed successfully despite this warning. For reproducible future runs, the project should use a consistent scikit-learn version.

The SHAP analysis also used SHAP's background-data sampling for the Logistic Regression explanation. This affects the SHAP computation but does not indicate a failure of the analysis.

The fairness analysis is descriptive and does not establish whether the model satisfies any specific legal, policy, or statistical fairness criterion. A more complete assessment would require predefined fairness metrics, uncertainty analysis, and potentially additional validation data.

## 9. Output Files

The following explainability and fairness output files were generated and submitted:

### Random Forest SHAP

- `outputs/shap/shap_summary.png`
- `outputs/shap/shap_feature_importance.png`
- `outputs/shap/shap_feature_importance.csv`

### Logistic Regression SHAP

- `outputs/shap_logistic/shap_summary_logistic.png`
- `outputs/shap_logistic/shap_feature_importance_logistic.png`
- `outputs/shap_logistic/shap_feature_importance_logistic.csv`

### Fairness Analysis

#### Full-Dataset Descriptive Diagnostics

- `outputs/fairness/sex_fairness_results.csv`
- `outputs/fairness/age_fairness_results.csv`

These results were generated previously using the full dataset and are treated as descriptive subgroup diagnostics.

#### Independent Holdout Fairness Analysis

- `outputs/fairness_holdout/sex_fairness_holdout_results.csv`
- `outputs/fairness_holdout/age_fairness_holdout_results.csv`

The independent holdout fairness analysis evaluated model performance across Sex and Age subgroups using 200 holdout samples.

For Sex, the holdout set contained 61 female and 139 male samples. The female subgroup had a predicted bad-risk rate of 54.10%, while the male subgroup had a predicted bad-risk rate of 35.25%.

For Age, the holdout set contained 79 Young (<30), 73 Middle (30-44), and 48 Older (45+) samples. The predicted bad-risk rates were 54.43%, 31.51%, and 33.33%, respectively.

These subgroup differences are descriptive observations and should not be interpreted as definitive evidence of fairness or unfairness. Additional fairness criteria and statistical analysis may be required for a complete fairness assessment.

### Source Scripts

- `src/shap_analysis.py`
- `src/shap_logistic_regression.py`
- `src/fairness_holdout_analysis.py`

The Random Forest and Logistic Regression SHAP analyses are reproducible using the corresponding source scripts and saved model artifacts.

The independent holdout fairness analysis is reproducible using `src/fairness_holdout_analysis.py` together with the original dataset and holdout prediction file.

The older fairness output files under `outputs/fairness/` are retained as full-dataset descriptive subgroup diagnostics.
## 10. Conclusion

SHAP analysis provided model-level explanations of the most influential features in the Random Forest and Logistic Regression credit-risk models. The results identified checking-account status, loan duration, saving-account categories, credit amount, age, housing, and loan purpose among the important contributors to model predictions.

The Random Forest and Logistic Regression SHAP analyses are reproducible using the documented source scripts and saved model artifacts. The current environment produced an `InconsistentVersionWarning` because the model artifacts were originally saved with scikit-learn 1.8.0 and loaded with scikit-learn 1.9.1. Future reproducible runs should use a consistent scikit-learn version.

Fairness analysis was performed using both full-dataset descriptive subgroup diagnostics and an independent 200-row holdout set. The holdout analysis evaluated Sex and Age subgroups and identified differences in prediction rates and performance metrics across groups.

The holdout subgroup results should be interpreted as descriptive observations rather than definitive evidence of fairness or unfairness. A complete fairness assessment would require predefined fairness criteria, statistical uncertainty analysis, and additional validation where appropriate.

Overall, the completed explainability and fairness review provides documented model explanations, reproducible SHAP analysis, independent-holdout subgroup diagnostics, and clearly stated limitations for further model review.