# Day 24 — Evaluation Protocol Reconciliation

**Planned work date:** 9 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## 800/200 canonical evaluation
- Stratified 80/20 split, seed 42.
- 800 development rows; 200 holdout rows.
- Five-fold CV and threshold/model selection on development only.
- Final holdout metrics generated after selection.

## 600/200/200 tuning workflow
The tuning workflow further divides the 800-row development partition into 600 training and 200 validation rows, while retaining a nominal 200-row test partition. Randomized search is performed on the 600-row training portion; validation is used for threshold selection and validation reporting.

## Critical overlap
Both workflows use the same initial stratified 80/20 split, seed and root dataset. With identical data content and row order, the canonical 200-row holdout and the tuning workflow's nominal 200-row test partition are the same records. They are not two independent blind test sets. The tuned workflow's validation metrics are selection-biased because the validation set is used to select the threshold.

## Decision
Keep the workflows and their outputs separate. Do not tune against the shared 200 rows or describe the tuning test partition as a new project-wide blind test.
