# Day 22 — SHAP Reproducibility Verification and Environment Blocker

## 1. Objective

The objective was to verify whether the independent holdout SHAP analysis could be reproduced by rerunning the existing analysis script without modifying the original saved outputs.

## 2. Existing Validation Results

The previously generated holdout SHAP artifacts were audited successfully.

- Holdout prediction rows: 200
- Holdout SHAP rows: 200
- Transformed feature count: 26
- Row-index alignment: Passed
- Duplicate-row validation: Passed
- Actual-label consistency: Passed
- Predicted-probability consistency: Passed
- Saved SHAP feature-importance recalculation: Passed

These checks establish consistency among the saved artifacts, but do not independently establish fresh SHAP reproducibility.

## 3. Fresh Reproduction Attempt

A temporary copy of `src/shap_holdout_analysis.py` was created with a separate output directory:

`outputs/shap_holdout_repro_check`

This protected the original SHAP outputs from being overwritten.

The reproduction attempt successfully passed the earlier data-loading, row-alignment, model-loading, transformed-input and prediction-probability validation steps.

It failed when initializing `shap.TreeExplainer(classifier)`.

## 4. Environment Findings

### Project virtual environment

- Python: 3.14.2
- SHAP: 0.54.1
- NumPy: 2.5.5
- Scikit-learn: 1.9.1

SHAP's compiled `_cext.pyd` extension exists, but Windows Application Control blocked its loading.

### Alternative Conda environment

- Environment: `tf_cpu11`
- Python: 3.10.21
- NumPy: 1.23.5
- Scikit-learn: 1.2.2
- Joblib: 1.3.2
- Pandas: 1.5.3

SHAP 0.54.1 was not available as a compatible binary distribution in this Python 3.10 environment. The available version listing ended at SHAP 0.49.1.

The alternative environment was not modified.

## 5. Safety and Reproducibility Decision

- The project dependency pin `shap==0.54.1` was not changed.
- No Windows Application Control restrictions were bypassed.
- Existing SHAP outputs were preserved.
- The temporary reproduction script was removed after testing.
- No fresh SHAP values were generated during this attempt.

## 6. Conclusion and Next Steps

The saved holdout SHAP artifacts passed consistency checks. However, fresh SHAP recalculation could not be completed because the installed compiled extension was blocked by Windows Application Control.

Fresh reproducibility remains unverified.

An approved Python environment compatible with the project's pinned dependencies, or an IT-approved resolution for the blocked extension, is required before repeating the test.

This report documents an environment blocker and does not claim successful fresh SHAP reproducibility or fairness certification.