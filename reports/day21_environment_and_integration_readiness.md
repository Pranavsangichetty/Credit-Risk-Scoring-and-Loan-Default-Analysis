# Day 21 – Environment and Integration Readiness Review

**Project:** Credit Risk Scoring and Loan Default Analysis
**Contributor:** Lav Kumar
**Branch:** lav-kumar
**Date:** 7 December 2026
**Focus:** Environment reproducibility, pipeline verification, model compatibility and integration readiness

## 1. Objective

Day 21 was used to verify whether the project's data engineering, EDA, model evaluation and explainability workflows could run in an isolated Python environment.

This was an additional integration-readiness review. It does not replace the earlier project plan or indicate that the complete team integration has been approved.

## 2. Environment Setup

- Python version: 3.13.9
- Environment: project-local `.venv`
- Package manager: pip 26.3
- Environment isolation: verified through installation and execution inside `.venv`

The project dependencies were installed using:

    python -m pip install -r requirements.txt

The scikit-learn dependency was pinned to version 1.9.0 because the previously saved tuned Random Forest model was serialized using that version.

## 3. Dependency Verification

Verified package versions:

| Package | Version |
|---|---:|
| pandas | 3.1.2 |
| numpy | 2.5.5 |
| scikit-learn | 1.9.0 |
| joblib | 1.6.0 |
| shap | 0.54.1 |
| matplotlib | 3.11.2 |
| tabulate | 0.10.0 |

The following command completed successfully:

    python -m pip check

Result:

    No broken requirements found.

Matplotlib and tabulate were included in requirements.txt because the EDA and reporting scripts use them.

## 4. Data Cleaning Verification

Executed:

    python src/clean_data.py

Verified results:

| Check | Result |
|---|---:|
| Raw dataset shape | 1000 × 11 |
| Working dataset shape | 1000 × 10 |
| Remaining missing values | 0 |
| Duplicate rows | 0 |
| Good-risk records | 700 |
| Bad-risk records | 300 |
| Quality checks | Passed |

The raw schema check was retained in the cleaning pipeline.

Categorical dtype detection was updated to avoid the pandas warning encountered during the initial Day 21 run.

Generated outputs:

- data/interim/german_credit_cleaned.csv
- reports/day3_transformation_log.md

## 5. Exploratory Data Analysis Verification

Executed:

    python src/eda.py

The EDA script completed successfully in the isolated environment.

Numeric summary:

| Feature | Mean | Standard deviation | Skewness |
|---|---:|---:|---:|
| Age | 35.55 | 11.38 | 1.02 |
| Credit amount | 3271.26 | 2822.74 | 1.95 |
| Duration | 20.90 | 12.06 | 1.09 |

Potential IQR outlier counts:

- Age: 23
- Credit amount: 72
- Duration: 70

These are statistical flags for review, not proof of invalid records.

Generated outputs:

- reports/figures/
- reports/day4_eda_summary.md

The regenerated tracked figures were restored after verification to avoid unnecessary binary changes in this contribution.

## 6. Tuned Model Compatibility and Reproducibility

The saved model was tested using the isolated environment.

Model:

    outputs/day13_tuning/tuned_random_forest.joblib

Evaluation command:

    python src/evaluate_tuned_model.py --data data/german_credit_data.csv --model outputs/day13_tuning/tuned_random_forest.joblib --output outputs/day21_venv_check

An initial test using scikit-learn 1.9.1 produced InconsistentVersionWarning messages because the model had been serialized using scikit-learn 1.9.0.

The environment was aligned to scikit-learn 1.9.0, and the evaluation was rerun successfully without those warnings.

Validation results:

| Metric | Result |
|---|---:|
| Training records | 600 |
| Validation records | 200 |
| Reserved test records | 200 |
| Selected threshold | 0.55 |
| Accuracy | 0.705 |
| Balanced accuracy | 0.675 |
| Bad-class precision | 0.5070 |
| Bad-class recall | 0.6000 |
| Bad-class F1 | 0.5496 |
| ROC-AUC | 0.7233 |
| Average Precision | 0.5180 |

Confusion matrix:

| | Predicted good | Predicted bad |
|---|---:|---:|
| Actual good | 105 | 35 |
| Actual bad | 24 | 36 |

The validation results matched the previously verified Day 14 metrics.

The reserved test partition was not evaluated or used for threshold selection.

## 7. SHAP Compatibility Verification

The global SHAP script was tested using a temporary copy with a separate output directory.

The original Day 16 script and evidence were not overwritten.

Execution used:

    PYTHONPATH=src python /tmp/day21_explain_global_shap.py

Results:

- Training records: 600
- Validation records: 200
- Reserved test records: 200
- Reserved test partition used: No
- Positive class: 1 (bad)
- SHAP matrix shape: 200 × 26

The global feature importance calculation, bar plot and beeswarm plot were generated successfully.

Top features by mean absolute SHAP value:

| Feature | Mean absolute SHAP |
|---|---:|
| Checking account – Unknown | 0.095156 |
| Duration | 0.056379 |
| Checking account – little | 0.056274 |
| Credit amount | 0.027759 |
| Saving accounts – little | 0.026035 |

SHAP values describe model contributions, not causal effects.

Temporary outputs were saved under:

    outputs/day21_shap_check/

## 8. Documentation and Dependency Changes

Updated:

- requirements.txt
  - Added matplotlib and tabulate.
  - Pinned scikit-learn to 1.9.0.

- README.md
  - Added isolated environment creation and activation instructions.
  - Documented dependency installation and verification.
  - Standardized pipeline commands to use python after environment activation.
  - Retained dataset and responsible-use limitations.

- src/clean_data.py
  - Updated categorical dtype detection to avoid the pandas warning encountered during environment verification.

## 9. Temporary and Excluded Files

The following local files and directories were used for verification and are not intended for this commit:

- data/german_credit_data.csv
- outputs/day19_repro_check/
- outputs/day21_shap_check/
- outputs/day21_venv_check/
- src/__pycache__/
- `.venv/`

The raw dataset must not be committed.

## 10. Team Integration Readiness and Pending Work

This review verifies Lav Kumar's data engineering and EDA environment work. It does not independently certify every contributor's deliverables.

The following responsibilities remain subject to team review and confirmation:

| Member | Responsibility | Integration status |
|---|---|---|
| Pranav Kumar | Team coordination, repository review and final integration | Pending team-level acceptance |
| Lav Kumar | Data engineering, EDA and environment reproducibility | Day 21 checks completed |
| Divya | Statistical analysis and feature engineering | Requires final review |
| Nivesh | ML model development and validation | Requires final review |
| Sirisha | Explainability and documentation | Requires final review |
| Raj | BI dashboard and visualization | Actual dashboard handoff requires confirmation |

The Day 18 dashboard data handoff should not be treated as proof that the complete BI dashboard has been delivered.

## 11. Limitations and Responsible Use

- The dataset contains a historical good/bad risk label, not a directly observed future default event with a defined prediction horizon.
- Model results are exploratory and based on a small dataset.
- The selected threshold of 0.55 is a validation-set result, not an independently validated lending decision threshold.
- The reserved test partition remains untouched in the reported Day 21 evaluation.
- SHAP explanations do not establish causality.
- Subgroup analysis does not by itself establish fairness.
- This educational project is not approved for real credit approval or denial decisions.

## 12. Day 21 Conclusion

The isolated environment successfully executed the cleaning pipeline, EDA pipeline, tuned-model validation and global SHAP explanation workflow.

The saved model loaded without version warnings after scikit-learn was aligned to 1.9.0. Validation metrics matched the previously verified Day 14 results, and the dependency check reported no broken requirements.

Day 21 therefore establishes successful environment-level reproducibility for the tested workflows. Final team integration, dashboard acceptance and project-level approval remain separate activities.
