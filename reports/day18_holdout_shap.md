# Day 18 — Independent Holdout SHAP Analysis

## 1. Objective

The objective of Day 18 was to perform SHAP explainability analysis using only the independent holdout dataset associated with the selected Random Forest model.

This ensures that the explanations correspond to the same observations used for final holdout evaluation.

## 2. Selected Model

- Selected model: Random Forest
- Selected threshold: 0.5
- Independent holdout observations: 200

## 3. Data Alignment and Validation

The canonical holdout predictions file (`outputs/final_holdout_predictions.csv`) was used to identify the original dataset row indices.

The following validation checks were performed:

- Holdout row count validation
- Row-index validation
- Duplicate-index validation
- Actual target-label validation
- Prediction-probability validation
- SHAP output dimension validation

All validation checks passed successfully.

## 4. SHAP Analysis

SHAP (SHapley Additive exPlanations) was used to explain the feature contributions to the Random Forest model's predictions.

SHAP values were calculated for all 200 independent holdout observations across 26 transformed features.

### Top 10 Features by Mean Absolute SHAP Value

| Feature | Mean Absolute SHAP |
|---|---:|
| Checking account — Unknown | 0.096292 |
| Duration | 0.063675 |
| Checking account — little | 0.047726 |
| Credit amount | 0.034278 |
| Saving accounts — little | 0.030598 |
| Age | 0.019559 |
| Housing — own | 0.018624 |
| Checking account — moderate | 0.018028 |
| Purpose — radio/TV | 0.017984 |
| Saving accounts — Unknown | 0.017828 |

## 5. Key Observations

- Checking account status has the highest average absolute SHAP contribution.
- Duration is the second most influential feature in this holdout analysis.
- Credit amount and saving account categories also contribute to model predictions.
- The results describe model behavior and do not establish causal relationships.

## 6. Generated Outputs

The following files were generated under `outputs/shap_holdout/`:

- `holdout_shap_values.csv`
- `holdout_shap_feature_importance.csv`
- `holdout_shap_summary.png`
- `holdout_shap_validation.json`

## 7. Validation Results

- Holdout rows: 200
- SHAP dimensions: 200 × 26
- Row-index validation: Passed
- Duplicate-index validation: Passed
- Actual-label validation: Passed
- Prediction-probability validation: Passed

## 8. Conclusion

Independent holdout SHAP analysis was completed successfully using the selected Random Forest model.

All validation checks passed, confirming alignment between the canonical holdout predictions, actual labels, model probabilities, and SHAP observations.

The generated outputs provide reproducible explainability results for the independent holdout dataset.