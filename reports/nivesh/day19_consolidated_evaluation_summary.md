# Day 19 — Consolidated Model Evaluation Summary

**Planned work date:** 4 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Selected model
Random Forest is selected by mean development-fold PR-AUC: 0.5665 (SD 0.0683), compared with Logistic Regression 0.5551 (SD 0.0751).

## Threshold
Both models select 0.45 by maximizing bad-class F1 on development OOF probabilities. For Random Forest, development OOF precision/recall/F1 are 0.5000/0.7458/0.5987.

## Holdout result
Random Forest: ROC-AUC 0.7855, PR-AUC 0.6475; at 0.45, bad precision 0.4792, recall 0.7667 and F1 0.5897.

## Decision discipline
The model is selected using development CV only. Holdout metrics are reported as final estimates and are not used to change the model or threshold. Do not describe this historical holdout as fresh evidence for later tuning.

## Status
Consolidated from committed outputs; not a new model run.
