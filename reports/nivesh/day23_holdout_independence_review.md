# Day 23 — Holdout Independence Review

**Planned work date:** 8 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Canonical protocol
The canonical evaluator makes one stratified 80/20 split with random_state=42: 800 development rows and 200 final holdout rows. Five-fold CV, model selection and threshold selection are performed on the 800 development rows.

## Independence rule
The final 200 rows must not be used for model selection, threshold tuning, feature selection or repeated experimentation. Their metrics are reported only after the development choices are frozen.

## Status
The tracked canonical evaluator implements this separation. This report does not claim that the dataset was independently re-sampled or that the final holdout is unused by every other project workflow.
