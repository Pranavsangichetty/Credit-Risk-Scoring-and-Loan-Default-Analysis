# Day 15 — Integrated Model Review

**Planned work date:** 30 November 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Review
Reviewed the integrated canonical model comparison and confirmed that the selected model is Random Forest based on the highest mean development-fold PR-AUC (0.5665 versus 0.5551 for Logistic Regression).

## Final holdout comparison at development-selected threshold 0.45
| Model | Holdout ROC-AUC | Holdout PR-AUC | Bad precision | Bad recall | Bad F1 |
|---|---:|---:|---:|---:|---:|
| Random Forest | 0.7855 | 0.6475 | 0.4792 | 0.7667 | 0.5897 |
| Logistic Regression | 0.7614 | 0.6132 | 0.4796 | 0.7833 | 0.5949 |

## Interpretation
Random Forest is the model-selection choice by development PR-AUC and has stronger holdout ranking metrics in the recorded evaluation. Logistic Regression has a marginally higher holdout bad-class F1 and recall at the selected threshold. The difference does not justify selecting a model using holdout results.

## Status
Existing integrated outputs reviewed. No metrics were recomputed and no canonical files were modified.
