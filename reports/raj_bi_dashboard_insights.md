# BI Dashboard — Canonical Insight Summary

Owner: Rishuraj (Raj) | Updated: 11 December 2026

Current deliverable: [canonical Tableau workbook](../dashboard/credit_risk_dashboard_canonical.twbx). The original workbook is historical and must not be used for current model metrics. The workbook packages three CSV extracts; the tracked rebuild script is [rebuild_canonical_workbook.py](../dashboard/rebuild_canonical_workbook.py).

## Portfolio overview

The root [dataset](../german_credit_data.csv) contains 1,000 historical risk labels (700 good, 300 bad). Portfolio reset shows 30.0% bad, mean credit amount 3,271 DM and mean duration 20.9 months. These are descriptive statistics, not future default estimates. Missing savings/checking values are explicit categories. Filter evidence is in the [QA checklist](raj_dashboard_testing_checklist.md).

## Model comparison — canonical 800/200 evaluation

Stratified 800-row development partition, development-only five-fold CV, and fixed 200-row holdout. Model selection uses mean development CV average precision; threshold selection uses development OOF bad-class F1. Source: [final evaluation JSON](../outputs/final_evaluation_metrics.json).

| Metric | LR development CV | RF development CV | LR holdout | RF holdout |
|---|---:|---:|---:|---:|
| ROC-AUC | 0.7453 | 0.7569 | 0.7614 | 0.7855 |
| Average precision | 0.5551 | 0.5665 | 0.6132 | 0.6475 |
| Bad F1 @0.50 | 0.5625 | 0.5788 | 0.6122 | 0.5816 |
| Balanced accuracy @0.50 | 0.6815 | 0.6973 | 0.7250 | 0.6988 |

CV precision and recall in the workbook are pooled development OOF values, not fold means. RF was selected by development CV average precision. At the development-selected threshold 0.45, RF holdout accuracy is 0.6800, balanced accuracy 0.7048, precision 0.4792, recall 0.7667 and F1 0.5897 (TN90 FP50 FN14 TP46). At 0.50, RF precision is 0.5062 and recall 0.6833 (TN100 FP40 FN19 TP41). Threshold curves use development OOF data only.

## Customer risk

Only 200 holdout customers have scores; 800 development customers are explicitly unscored. Descriptive bands are not the selected operating threshold.

| RF band | Good | Bad | Total | Historical bad rate |
|---|---:|---:|---:|---:|
| Low (<0.30) | 64 | 5 | 69 | 7.2% |
| Medium (0.30 to <0.50) | 36 | 14 | 50 | 28.0% |
| High (>=0.50) | 40 | 41 | 81 | 50.6% |
| Development — unscored | 560 | 240 | 800 | 30.0% |

Unscored rows must not be interpreted as low risk or assigned zero probability. Historical labels and model scores are not causal or validated lending criteria.

## Separate tuning protocol

The [Day 18 handoff](../outputs/dashboard/README.md) uses the 600/200/200 tuned RF experiment, with Day 14 validation threshold 0.55, ROC-AUC 0.7233 and AP 0.5180. Its reserved test partition was not evaluated in those extracts. None of these values is a canonical workbook metric.

## Reproduction and QA

Run from repository root: `python dashboard/rebuild_canonical_workbook.py --root . --input dashboard/credit_risk_dashboard_canonical.twbx --output dashboard/rebuilt_canonical.twbx`. Using the corrected workbook as template preserves its caption edits; the script regenerates the embedded data and checks source alignment. Open the result in Tableau Desktop and verify layout, filters, refresh and null handling before acceptance. See [sign-off](raj_dashboard_final_signoff.md), [QA checklist](raj_dashboard_testing_checklist.md), [numerical evidence](../dashboard/evidence/canonical_metric_verification.csv) and [screenshots](../dashboard/evidence/Raj_dashboard_screenshot_evidence.zip). Final reviewer approval remains pending. Educational use only.
