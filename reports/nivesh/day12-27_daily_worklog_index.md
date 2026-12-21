# Nivesh — Day 12–27 ML Deliverables Index

**Prepared:** 21 December 2026  
**Branch:** `nivesh-day12-27-ml-deliverables`

This folder contains one separate report for each Nivesh workday included in the supplied work allocations. The documents are retrospective evidence records prepared from the repository's tracked code, reports and generated outputs. They must not be interpreted as proof that a new execution occurred on the historical planned date.

| Day | Planned date | File | Focus |
|---|---|---|---|
| 12 | 27 Nov 2026 | [Day 12](day12_ml_validation_review.md) | Pipeline and validation review |
| 13 | 28 Nov 2026 | [Day 13](day13_model_metrics_and_threshold_review.md) | Metrics and threshold selection |
| 15 | 30 Nov 2026 | [Day 15](day15_integrated_model_review.md) | Integrated model comparison |
| 16 | 1 Dec 2026 | [Day 16](day16_reproducibility_review.md) | Reproducibility |
| 17 | 2 Dec 2026 | [Day 17](day17_metric_consistency_and_leakage_review.md) | Metric consistency and leakage |
| 18 | 3 Dec 2026 | [Day 18](day18_model_strengths_and_limitations.md) | Strengths and limitations |
| 19 | 4 Dec 2026 | [Day 19](day19_consolidated_evaluation_summary.md) | Consolidated evaluation |
| 20 | 5 Dec 2026 | [Day 20](day20_final_ml_handoff.md) | ML handoff |
| 22 | 7 Dec 2026 | [Day 22](day22_validation_and_leakage_audit.md) | Validation/leakage audit |
| 23 | 8 Dec 2026 | [Day 23](day23_holdout_independence_review.md) | Holdout separation |
| 24 | 9 Dec 2026 | [Day 24](day24_evaluation_protocol_reconciliation.md) | 800/200 vs 600/200/200 |
| 25 | 10 Dec 2026 | [Day 25](day25_semantic_feature_audit.md) | Semantic/post-outcome feature audit |
| 26 | 11 Dec 2026 | [Day 26](day26_prediction_provenance_review.md) | Prediction provenance |
| 27 | 12 Dec 2026 | [Day 27](day27_final_ml_submission.md) | Final ML closure |

## Canonical evidence references
- `src/run_final_evaluation.py`
- `outputs/final_evaluation_metrics.json`
- `outputs/final_model_comparison.csv`
- `outputs/development_oof_threshold_analysis.csv`
- `outputs/final_holdout_predictions.csv`
- `reports/nivesh/Nivesh_Days6-11_Final_Model_Evaluation.md`
- `reports/nivesh/day12-27_semantic_feature_and_protocol_audit.md`

## Acceptance caveats
1. No new model execution was performed while preparing these retrospective documents.
2. A clean-checkout run and comparison against canonical output hashes remain separate reproducibility evidence.
3. Source-field timestamps are unavailable; actual decision-time availability is not certified.
4. The historical Risk label is not a directly observed future-default target.
5. The canonical 200-row holdout and tuning workflow's nominal 200-row test partition overlap under the shared deterministic split.
