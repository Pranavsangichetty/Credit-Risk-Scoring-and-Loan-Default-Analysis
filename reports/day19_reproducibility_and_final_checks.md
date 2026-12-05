# Day 19 — Reproducibility and Final Checks

## 1. Objective

Reproduce the project pipeline from the raw German Credit dataset, verify model evaluation outputs, check script paths and dependencies, and document the project handoff.

## 2. Environment

- Python: 3.13.9
- pandas: 2.3.3
- numpy: 2.5.1
- scikit-learn: 1.9.0
- joblib: 1.5.3
- SHAP: 0.54.1

The SHAP dependency was added to requirements.txt.

## 3. Data Cleaning Reproduction

Executed:

    python3 src/clean_data.py

Results:
- Raw shape: 1,000 rows × 11 columns
- Cleaned shape: 1,000 rows × 10 columns
- Remaining missing values: 0
- Duplicate rows: 0
- Good records: 700
- Bad records: 300
- Quality checks: passed

The raw dataset path in src/clean_data.py was corrected to data/german_credit_data.csv.

## 4. EDA Reproduction

Executed:

    python3 src/eda.py

Results:
- EDA figures regenerated in reports/figures/
- Summary regenerated in reports/day4_eda_summary.md
- Age mean: 35.55
- Credit amount mean: 3,271.26
- Duration mean: 20.90
- Potential IQR outlier counts: Age 23, Credit amount 72, Duration 70

The pandas groupby observed parameter was explicitly set to false to preserve existing behavior and remove the FutureWarning. The rerun completed without warnings.

## 5. Tuned Model Validation Reproduction

Executed the frozen model evaluation using:

    python3 src/evaluate_tuned_model.py --data data/german_credit_data.csv --model outputs/day13_tuning/tuned_random_forest.joblib --output outputs/day19_repro_check

Partition sizes:
- Training: 600
- Validation: 200
- Reserved test: 200

Selected validation threshold: 0.55

Validation metrics:
- Accuracy: 0.705
- Balanced accuracy: 0.675
- Bad-class precision: 0.507042
- Bad-class recall: 0.600000
- Bad-class F1: 0.549618
- ROC-AUC: 0.723333
- Average precision: 0.517973

Confusion matrix:
- True negatives: 105
- False positives: 35
- False negatives: 24
- True positives: 36

## 6. Exact Output Comparison

The following reproduced CSV files were compared with their original Day 14 counterparts using pandas DataFrame equality:

| File | Result |
|---|---|
| validation_predictions.csv | Exact match |
| threshold_metrics.csv | Exact match |
| confusion_matrices.csv | Exact match |

The reproduced files are stored separately in outputs/day19_repro_check/. Original Day 14 outputs were preserved.

## 7. Documentation and Dashboard Handoff

- README.md updated with dataset location, environment setup, pipeline commands, model output locations, dashboard handoff and reproducibility results.
- outputs/dashboard/ contains seven data extracts and its README.
- Dashboard extracts retain source mappings and validation limitations.

## 8. Limitations and Outstanding Integration

- The reserved final test partition was not evaluated.
- Threshold 0.55 and reported metrics are exploratory validation results.
- The target is the historical good/bad category, not a directly observed future default over a defined horizon.
- SHAP explains model behavior, not causality.
- Feature importance does not establish fairness.
- This project is an educational prototype and is not approved for real lending decisions.
- Dashboard integration and review by the relevant team members remain separate handoff activities.

## 9. Day 19 Conclusion

The cleaning and EDA scripts were rerun successfully. The tuned-model validation outputs matched the original Day 14 predictions, threshold metrics and confusion matrices exactly. Dataset paths, dependencies and README instructions were updated.

These checks establish reproducibility in the current environment; they do not constitute independent external validation or production approval.
