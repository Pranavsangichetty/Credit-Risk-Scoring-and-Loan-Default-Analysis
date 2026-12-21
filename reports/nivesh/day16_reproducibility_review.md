# Day 16 — Reproducibility Review

**Planned work date:** 1 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Reproducibility controls found
- Dataset path defaults to the repository-root `german_credit_data.csv`.
- Random seed is fixed at 42 for the split and CV shuffling.
- Model estimators and preprocessing are defined in tracked source.
- Dataset SHA-256, row counts, feature list, class counts and runtime package versions are written to the evaluation JSON.
- Evaluation outputs are written to the configured output directory.

## Reproduction command
```bash
python -m pip install -r requirements.txt
python src/run_final_evaluation.py --data german_credit_data.csv --output outputs/nivesh_reproduction --reports reports/nivesh/reproduction
```

## Acceptance note
A clean-checkout rerun and output hash comparison are required before describing the current branch state as freshly reproduced. This retrospective document does not claim that such a rerun was performed during this work.
