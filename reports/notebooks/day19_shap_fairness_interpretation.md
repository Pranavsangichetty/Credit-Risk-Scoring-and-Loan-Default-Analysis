# Day 19 — SHAP Interpretation and Subgroup Fairness Diagnostics

## 1. Objective

The objective of Day 19 is to interpret the independent holdout SHAP results and review subgroup fairness diagnostics for the selected Random Forest model.

The analysis focuses on understanding influential model features and comparing predictive performance across Sex and Age subgroups.

## 2. Model and Evaluation Setup

- Selected model: Random Forest
- Evaluation dataset: Independent holdout dataset
- Holdout observations: 200
- Classification threshold: 0.5
- SHAP observations: 200
- Transformed SHAP features: 26

The analysis uses the previously validated holdout predictions and SHAP outputs.

## 3. SHAP Feature Importance Interpretation

Mean absolute SHAP values were used to identify the features with the largest average contributions to model predictions.

### Top 10 Features

| Rank | Feature | Mean Absolute SHAP |
|---|---|---:|
| 1 | Checking account — Unknown | 0.096292 |
| 2 | Duration | 0.063675 |
| 3 | Checking account — little | 0.047726 |
| 4 | Credit amount | 0.034278 |
| 5 | Saving accounts — little | 0.030598 |
| 6 | Age | 0.019559 |
| 7 | Housing — own | 0.018624 |
| 8 | Checking account — moderate | 0.018028 |
| 9 | Purpose — radio/TV | 0.017984 |
| 10 | Saving accounts — Unknown | 0.017828 |

### Observations

- Checking account status has the highest average absolute SHAP contribution.
- Duration is the second most influential feature.
- Credit amount and saving account categories also contribute to model predictions.
- Age has a measurable contribution to the model predictions.
- Sex-related encoded features have lower mean absolute SHAP values than the leading features.

These values describe average feature contribution magnitude. They do not indicate the direction of impact or establish causal relationships.

## 4. Sex Subgroup Fairness Analysis

The independent holdout dataset was evaluated across female and male subgroups.

| Metric | Female | Male |
|---|---:|---:|
| Samples | 61 | 139 |
| Actual Bad Rate | 32.79% | 28.78% |
| Predicted Bad Rate | 54.10% | 35.25% |
| Mean Predicted Probability | 0.4841 | 0.4092 |
| Accuracy | 62.30% | 73.38% |
| Precision | 45.45% | 53.06% |
| Recall | 75.00% | 65.00% |
| F1 | 0.5660 | 0.5843 |

### Observations

- The female subgroup has a higher predicted bad rate than the male subgroup.
- Female subgroup recall is 75%, compared with 65% for males.
- Male subgroup accuracy and precision are higher in this holdout evaluation.
- The subgroup sample sizes are unequal.

These differences require further investigation and should not independently be interpreted as proof of discrimination.

## 5. Age Subgroup Fairness Analysis

The holdout observations were divided into three predefined age groups.

| Metric | Young (<30) | Middle (30–44) | Older (45+) |
|---|---:|---:|---:|
| Samples | 79 | 73 | 48 |
| Actual Bad Rate | 43.04% | 24.66% | 16.67% |
| Predicted Bad Rate | 54.43% | 31.51% | 33.33% |
| Mean Predicted Probability | 0.5028 | 0.3755 | 0.4014 |
| Accuracy | 63.29% | 76.71% | 70.83% |
| Precision | 55.81% | 52.17% | 31.25% |
| Recall | 70.59% | 66.67% | 62.50% |
| F1 | 0.6234 | 0.5854 | 0.4167 |

### Observations

- The Young subgroup has the highest actual and predicted bad rates.
- The Older subgroup has a lower actual bad rate but a higher predicted bad rate than the Middle subgroup.
- The Older subgroup has the lowest precision and F1-score.
- The Middle subgroup has the highest accuracy.
- The smaller Older subgroup requires cautious interpretation.

## 6. Combined SHAP and Fairness Interpretation

The SHAP analysis identifies checking account status, loan duration and credit amount among the most influential features in model predictions.

The fairness diagnostics show differences in prediction rates and evaluation metrics across Sex and Age subgroups.

Sex-related encoded features have relatively low average absolute SHAP values compared with the leading features. However, this does not establish fairness because feature importance and subgroup fairness measure different aspects of model behavior.

A model may show low average importance for a feature while still producing different outcomes across subgroups due to relationships among multiple features.

Therefore, SHAP and subgroup fairness results should be interpreted together.

## 7. Limitations

- The independent holdout contains only 200 observations.
- Subgroup sample sizes are unequal.
- Small subgroup samples may produce unstable performance estimates.
- Results depend on the selected classification threshold of 0.5.
- The analysis evaluates historical good/bad labels and does not establish actual future loan defaults.
- SHAP values explain model predictions but do not establish causation.
- These diagnostic metrics alone do not establish legal or regulatory fairness.
- Confidence intervals and additional fairness metrics would be useful in future evaluations.

## 8. Responsible-Use Recommendations

- Treat subgroup differences as signals for further investigation.
- Avoid using the model as the sole basis for real-world lending decisions.
- Evaluate model performance on larger and more representative datasets.
- Monitor subgroup metrics when new data becomes available.
- Review data quality, feature relationships and possible historical biases.
- Include appropriate human review and applicable regulatory requirements.

## 9. Conclusion

Day 19 reviewed independent holdout SHAP feature importance and subgroup fairness diagnostics for the selected Random Forest model.

Checking account status, duration and credit amount were among the most influential features. Differences were observed across Sex and Age subgroups in predicted bad rates, accuracy, precision, recall and F1-score.

The results provide useful diagnostic evidence about model behavior. However, the limited holdout sample size and observational nature of the dataset mean that further evaluation is necessary before making fairness or deployment claims.