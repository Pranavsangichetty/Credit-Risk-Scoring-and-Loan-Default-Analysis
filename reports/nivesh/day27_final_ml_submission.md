# Day 27 — Final ML Submission and Closure Review

**Planned work date:** 12 December 2026  
**Prepared:** 21 December 2026  
**Owner:** Nivesh — Machine Learning / Model Development

## Deliverables in this submission
- Day-by-day retrospective evidence records for each supplied Nivesh workday.
- Consolidated model comparison, threshold rationale and final holdout summary.
- Semantic and post-outcome feature audit.
- Explicit 800/200 versus 600/200/200 protocol reconciliation.
- Prediction-file provenance review and canonical-output preservation.

## Final model comparison
Random Forest is the development-CV model-selection choice (mean PR-AUC 0.5665 vs 0.5551). Its holdout ROC-AUC/PR-AUC are 0.7855/0.6475. At the development-selected threshold 0.45, holdout bad precision/recall/F1 are 0.4792/0.7667/0.5897. Logistic Regression at 0.45 has holdout bad precision/recall/F1 of 0.4796/0.7833/0.5949. The holdout is not used to choose between models.

## Final status
**Documentation and source-evidence review: complete.**  
**Fresh clean-checkout execution in this submission: not performed.**  
**Source feature availability at real decision time: not fully verifiable.**  
**New independent test set for tuned workflow: not available.**

The model is an educational classifier for the historical good/bad label, not a validated future-loan-default model. It must not be used for real credit approval or denial.
