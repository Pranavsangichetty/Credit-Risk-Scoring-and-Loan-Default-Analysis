# Day 19 - SHAP Interpretation and Subgroup Fairness Diagnostics

## 1. Objective

The objective of Day 19 is to interpret the independent holdout SHAP results and review model performance across different customer subgroups based on Sex and Age.

This analysis helps understand which features contribute most to model predictions and whether prediction performance varies across demographic groups.

## 2. Model and Evaluation Setup

- Selected model: Random Forest
- Evaluation dataset: Independent holdout dataset
- Holdout samples: 200
- Selected classification threshold: 0.5
- SHAP transformed features: 26
- Target mapping: Good = 0, Bad = 1

## 3. Independent Holdout SHAP Interpretation

Mean absolute SHAP values were used to identify the features with the greatest average contribution magnitude to model predictions.

### Top 10 Important Features

| Feature | Mean Absolute SHAP |
|---|---:|
| Checking account — Unknown | 0.096292 |
| Duration | 0.063675 |
| Checking account — little | 0.047726 |
| Credit amount | 0.034278 |
| Saving accounts — little | 0.030598 |
| Age | 0.019560 |
| Housing — own | 0.018624 |
| Checking account — moderate | 0.018028 |
| Purpose — radio/TV | 0.017984 |
| Saving accounts — Unknown | 0.017828 |

### Interpretation

- Checking account status (Unknown) has the highest mean absolute SHAP value.
- Duration is the second most influential feature.
- Credit amount and saving account information also contribute to predictions.
- Age appears among the important features.
- These values represent average contribution magnitude, not whether a feature increases or decreases predicted risk.

## 4. Sex-Based Fairness Diagnostics

The holdout dataset was evaluated separately for female and male customer groups.

| Metric | Female | Male |
|---|---:|---:|
| Samples | 61 | 139 |
| Actual Bad Rate | 32.79% | 28.78% |
| Predicted Bad Rate | 54.10% | 35.25% |
| Mean Predicted Probability | 48.41% | 40.92% |
| Accuracy | 62.30% | 73.38% |
| Precision | 45.45% | 53.06% |
| Recall | 75.00% | 65.00% |
| F1 Score | 56.60% | 58.43% |

### Interpretation

- The female subgroup has a higher predicted bad rate than the male subgroup.
- Female recall is higher, while male accuracy and precision are higher.
- The subgroup sample sizes are unequal.
- These differences require further investigation and do not independently establish discrimination or its cause.

## 5. Age-Based Fairness Diagnostics

Customers were divided into three age groups.

| Metric | Young (<30) | Middle (30–44) | Older (45+) |
|---|---:|---:|---:|
| Samples | 79 | 73 | 48 |
| Actual Bad Rate | 43.04% | 24.66% | 16.67% |
| Predicted Bad Rate | 54.43% | 31.51% | 33.33% |
| Mean Predicted Probability | 50.28% | 37.55% | 40.14% |
| Accuracy | 63.29% | 76.71% | 70.83% |
| Precision | 55.81% | 52.17% | 31.25% |
| Recall | 70.59% | 66.67% | 62.50% |
| F1 Score | 62.34% | 58.54% | 41.67% |

### Interpretation

- The young subgroup has the highest actual and predicted bad rates.
- The middle-age subgroup has the highest accuracy.
- The older subgroup has the lowest precision and F1 score.
- The older subgroup contains 48 samples, so its results should be interpreted cautiously.

## 6. Combined SHAP and Fairness Interpretation

The SHAP analysis identifies checking account status, loan duration, and credit amount as important contributors to model predictions.

The subgroup analysis shows that model performance differs across Sex and Age groups.

Feature importance and subgroup fairness diagnostics answer different questions. SHAP explains model prediction contributions, while subgroup metrics compare performance across groups.

The presence of demographic features or differences in subgroup metrics requires careful review. These results alone do not establish whether the model is fair or unfair.

## 7. Limitations

- The independent holdout dataset contains only 200 samples.
- Subgroup sample sizes are unequal.
- Performance metrics depend on the selected classification threshold of 0.5.
- SHAP values indicate contribution magnitude and do not establish causality.
- The dataset contains historical good/bad labels, not directly observed future loan defaults.
- These descriptive subgroup metrics do not constitute a complete fairness or regulatory compliance assessment.

## 8. Recommendations

- Continue monitoring model performance across demographic subgroups.
- Investigate differences in precision, recall, and predicted bad rates.
- Evaluate additional fairness measures in future work.
- Avoid making lending decisions based only on model predictions.
- Document model limitations and maintain human oversight.

## 9. Conclusion

Day 19 completed the interpretation of independent holdout SHAP results and subgroup fairness diagnostics.

The analysis identified important model features and observed performance differences across Sex and Age groups. These findings provide useful information for explainability, responsible model evaluation, and future fairness improvements.