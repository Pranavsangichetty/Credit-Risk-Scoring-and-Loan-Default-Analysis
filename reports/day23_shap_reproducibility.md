# Day 23 - SHAP Reproducibility Verification

## Objective
Verify that the Random Forest SHAP feature-importance results can be reproduced with a fresh run.

## Environment
- Python: 3.14.2
- SHAP: 0.54.1
- NumPy: 2.5.5
- Scikit-learn: 1.9.1

## Verification procedure
A separate verification script, `src/shap_analysis_repro_check.py`, was created to run the existing SHAP analysis without overwriting the standard outputs.

The fresh run completed successfully.

## Numerical verification
The existing and freshly generated feature-importance CSV files were compared.

- Feature order matched: True
- Numerical values matched: True
- Maximum absolute difference: 0.0
- Number of features in each file: 26

## Image verification
- Feature-importance bar chart: SHA256 hashes matched exactly.
- Summary plot: Both images had dimensions 2381 x 2218.
- Summary plot pixel comparison showed a small difference (59,928 changed pixels out of 5,281,058; mean absolute pixel difference 0.4865).
- The fresh summary plot was copied into `outputs/shap/shap_summary.png`.

## Previous baseline comparison
The current feature-importance CSV differs from the previously committed version. A fresh run reproduced the current values exactly. The reason for the difference from the older committed baseline has not been established and is not assumed in this report.

## Conclusion
The current Random Forest SHAP feature-importance results were reproduced successfully in the current environment. The numerical CSV and feature-importance chart matched the fresh run exactly. The summary plot was regenerated from that fresh run.

The earlier SHAP C-extension loading issue was not reproduced during this verification.

## Scope and limitations
This verification covers the Random Forest SHAP analysis and its feature-importance outputs. It does not establish reproducibility of the Logistic Regression SHAP image or explain the difference from the older committed baseline.
