# Day 20 — Final ML Handoff

**Planned work date:** 5 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Handoff inventory
- Training and final evaluation source: `src/run_final_evaluation.py`
- Reproducible baseline source: `src/train_baseline.py`
- Development validation source: `src/validate_baseline.py`
- Final metrics: `outputs/final_evaluation_metrics.json`
- Model comparison: `outputs/final_model_comparison.csv`
- Threshold analysis: `outputs/development_oof_threshold_analysis.csv`
- Canonical holdout predictions: `outputs/final_holdout_predictions.csv`

## Handoff rule
The canonical evaluation outputs remain authoritative. Do not replace predictions, metrics, models or thresholds based on a different split without a reviewed and reproducible comparison.

## Pending
A clean environment rerun and hash-level comparison should be attached as execution evidence if a fresh reproducibility sign-off is required. This file is a documentation handoff, not evidence of a new execution.
