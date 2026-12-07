# Day 20 - Independent Holdout Consistency and Reproducibility Audit

## 1. Objective

The objective of Day 20 is to verify the consistency of independent holdout predictions, SHAP explanations, and subgroup fairness analysis outputs.

The audit checks row alignment, prediction consistency, subgroup coverage, and SHAP feature importance calculations.

## 2. Holdout Prediction Overview

- Evaluation dataset: Independent holdout dataset
- Total holdout samples: 200
- Selected model: Random Forest
- Classification threshold: 0.5
- Target mapping: Good = 0, Bad = 1

## 3. SHAP Validation

The independent holdout SHAP validation file was reviewed.

| Validation | Result |
|---|---|
| Holdout rows | 200 |
| Selected model | random_forest |
| Selected threshold | 0.5 |
| Row index validation | Passed |
| Duplicate index validation | Passed |
| Actual label validation | Passed |
| Prediction probability validation | Passed |
| SHAP output shape | 200 × 26 |

All recorded SHAP validation checks passed.

## 4. Prediction and SHAP Row Alignment

The current holdout prediction CSV was compared with the SHAP values CSV.

| Check | Result |
|---|---|
| Prediction rows | 200 |
| SHAP rows | 200 |
| Same row indexes | True |
| Duplicate SHAP indexes | 0 |
| Missing SHAP indexes | 0 |

All 200 prediction rows were aligned with their corresponding SHAP explanation rows.

## 5. Prediction and Fairness Input Consistency

The current holdout predictions were compared with the fairness analysis input file.

| Validation | Result |
|---|---|
| Prediction rows | 200 |
| Fairness input rows | 200 |
| Same row indexes | True |
| Same actual labels | True |
| Predicted probabilities | Match |
| Selected model | Match |
| Selected threshold | Match |

The comparison confirmed that the fairness input uses the same holdout predictions.

## 6. Subgroup Coverage Verification

### Sex-Based Groups

| Sex | Samples |
|---|---:|
| Female | 61 |
| Male | 139 |
| Total | 200 |

### Age-Based Groups

| Age Band | Samples |
|---|---:|
| Young (<30) | 79 |
| Middle (30–44) | 73 |
| Older (45+) | 48 |
| Total | 200 |

Both subgroup analyses account for all 200 holdout samples.

## 7. SHAP Feature Importance Verification

The mean absolute SHAP values were independently recalculated from the holdout SHAP values CSV and compared with the saved feature importance file.

| Validation | Result |
|---|---|
| Features compared | 26 |
| Calculated values | Match |
| Saved feature importance | Verified |

All 26 feature importance values matched within the numerical tolerance used in the comparison.

## 8. Key Findings

- Holdout predictions and SHAP explanations have matching row indexes.
- Fairness analysis inputs are consistent with current holdout predictions.
- Age and Sex subgroup counts cover all holdout samples.
- Saved SHAP feature importance values match independently calculated values.
- No mismatch was detected in the completed audit checks.

## 9. Limitations

- This audit verifies consistency of the available output files; it does not independently retrain the model.
- Matching files do not prove model generalization or fairness.
- The holdout dataset contains only 200 samples.
- Reproducibility also depends on the original dataset, preprocessing pipeline, model artifacts, software versions, and random seeds.

## 10. Conclusion

Day 20 completed the independent holdout consistency and reproducibility audit.

All six groups of verification checks passed, including SHAP validation, row alignment, fairness input consistency, subgroup coverage, and feature importance verification.

The results support the internal consistency of the inspected holdout analysis outputs.