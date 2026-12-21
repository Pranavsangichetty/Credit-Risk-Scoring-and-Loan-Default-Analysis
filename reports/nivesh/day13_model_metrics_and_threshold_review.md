# Day 13 — Model Metrics and Threshold Review

**Planned work date:** 28 November 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)  
**Owner:** Nivesh — Machine Learning

## Verified development-CV results
| Model | ROC-AUC mean | PR-AUC mean | Balanced accuracy mean | Bad-class F1 mean |
|---|---:|---:|---:|---:|
| Logistic Regression | 0.7453 | 0.5551 | 0.6815 | 0.5625 |
| Random Forest | 0.7569 | 0.5665 | 0.6973 | 0.5788 |

## Threshold method
The canonical script generates development out-of-fold probabilities, evaluates thresholds from 0.10 to 0.90, and selects the threshold maximizing bad-class F1. Ties are resolved by recall, then the higher threshold. Both models selected 0.45.

At threshold 0.45, development OOF Random Forest metrics are precision 0.5000, recall 0.7458 and F1 0.5987. The holdout metrics are reported only after threshold selection.

## Status and limitation
Artifact review complete; no new run is claimed in this retrospective record. The selected threshold is an analytical operating point, not an approved lending policy.
