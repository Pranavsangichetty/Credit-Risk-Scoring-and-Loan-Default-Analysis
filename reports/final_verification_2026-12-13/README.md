# Final SHAP and Fairness Verification — 13 December 2026

## Purpose
Freshly rerun the SHAP and fairness workflows using the dependencies specified in the project requirements.txt, as requested by the team lead.

## Environment
Python environment: .venv_clean_check

Verified installed versions:
- scikit-learn: 1.9.0
- SHAP: 0.54.1
- pandas: 3.1.2
- numpy: 2.5.5
- joblib: 1.6.0
- matplotlib: 3.11.2
- tabulate: 0.10.0

All installed versions satisfy requirements.txt. scikit-learn matches the exact pin: 1.9.0.

## Execution commands

SHAP:
python src/shap_holdout_analysis.py --output-dir outputs_clean

Fairness:
python src/fairness_holdout_analysis.py --output-dir outputs_clean

Fresh execution logs are included in the logs folder.

## SHAP execution results
- Execution completed successfully.
- Validated canonical holdout rows: 200.
- Transformed features: 26.
- Top features by mean absolute SHAP value:
  1. Checking account Unknown: 0.095205
  2. Duration: 0.063170
  3. Checking account little: 0.048262
  4. Credit amount: 0.034687
  5. Saving accounts little: 0.030042

## Fairness execution results
- Execution completed successfully.
- Canonical holdout validation passed.
- Holdout rows: 200.
- Row-index order, actual-label alignment, probability validation, selected model and threshold, and prediction-threshold consistency checks passed.
- Selected model: Random Forest.
- Selected threshold: 0.45.

### Sex subgroup counts
- Female: 61
- Male: 139

### Age subgroup counts
- Young (<30): 79
- Middle (30–44): 73
- Older (45+): 48

## Evidence files

### SHAP
- shap/holdout_shap_feature_importance.csv
- shap/holdout_shap_summary.png
- shap/holdout_shap_validation.json
- shap/holdout_shap_values.csv

### Fairness
- fairness/age_fairness_holdout_results.csv
- fairness/final_holdout_fairness_input.csv
- fairness/sex_fairness_holdout_results.csv

### Execution logs
- logs/day25_26_shap_rerun.log
- logs/day25_26_fairness_rerun.log

## Limitations
Fairness results are diagnostic subgroup comparisons on the available holdout dataset. They do not establish legal fairness, prove the absence of bias, or establish suitability for real-world lending decisions.

## Status
Fresh SHAP and fairness reruns completed successfully using the verified dependency environment. Execution logs and regenerated outputs are included for final review.
