# Day 18 — Model Strengths and Limitations

**Planned work date:** 3 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Strengths evidenced by tracked artifacts
- Both Logistic Regression and Random Forest are evaluated under the same canonical development/holdout protocol.
- Random Forest leads on mean development PR-AUC and holdout ROC-AUC/PR-AUC.
- The threshold is selected from development out-of-fold predictions.
- The pipeline keeps imputation, scaling and encoding within CV folds.

## Limitations
- The dataset contains 1,000 rows and only 300 bad labels; subgroup and holdout estimates have limited sample sizes.
- The target is a historical good/bad risk label, not a directly observed future-default event with a documented observation horizon.
- Field-level capture timestamps are unavailable; application-time availability cannot be certified.
- Results are educational/exploratory and must not be used for real credit decisions.

## Status
Limitations consolidated from the source and recorded outputs; no new experiments claimed.
