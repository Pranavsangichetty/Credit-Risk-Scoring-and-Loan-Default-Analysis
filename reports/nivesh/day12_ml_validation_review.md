# Day 12 — ML Validation Review

**Planned work date:** 27 November 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)  
**Owner:** Nivesh — Machine Learning

## Scope
Review Logistic Regression and Random Forest validation, preprocessing boundaries, feature-selection leakage and required metrics.

## Evidence reviewed
- `src/run_final_evaluation.py`
- `outputs/final_evaluation_metrics.json`
- `outputs/final_model_comparison.csv`
- `outputs/cross_validation_metrics.json`

## Findings
- The canonical evaluator uses a stratified 80/20 split (seed 42), then stratified five-fold CV on the 800-row development partition.
- Median imputation and scaling for numeric features, plus Unknown imputation and one-hot encoding for categorical features, are inside a scikit-learn Pipeline/ColumnTransformer. They are refit within each CV fold.
- The Risk target is mapped to good=0 and bad=1; bad is the positive class.
- The evaluator documents that threshold selection and model selection use development-only predictions/metrics, not the holdout.

## Status
**Source and artifact review complete.** This retrospective record does not claim a new model execution on 27 November. See the final metric comparison in the Day 27 report. No canonical outputs were changed.

## Remaining limitation
Pipeline isolation prevents preprocessing leakage but cannot establish whether a raw field was available at the real credit-decision time. That requires source-level field provenance.
