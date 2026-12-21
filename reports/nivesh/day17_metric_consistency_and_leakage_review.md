# Day 17 — Metric Consistency and Leakage Review

**Planned work date:** 2 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Findings
- Positive class is consistently documented as `Risk=bad (1)`.
- ROC-AUC and average precision (PR-AUC) are computed from probabilities.
- Bad-risk precision, recall and F1 are computed from thresholded predictions.
- Imputation, scaling and one-hot encoding are fitted inside the pipeline during CV.
- The final holdout is not used to select the model or threshold in `src/run_final_evaluation.py`.

## Leakage boundary
The code-level pipeline checks do not detect semantic leakage. The raw field review and engineered-feature review are documented separately in `day25_semantic_feature_audit.md` and the consolidated final report.

## Status
Source-level consistency review complete. No fresh execution or metric recalculation is claimed.
