# Raj — BI/dashboard verification and conditional sign-off

Date: 2026-12-11 | Branch: Rishuraj

**Status: numerical QA passed; Tableau runtime acceptance pending.**

Corrected workbook: dashboard/credit_risk_dashboard_canonical.twbx. Original workbook retained. The corrected package was rebuilt from the repository workbook, not the separately uploaded variant. Three embedded CSVs were replaced using canonical final evaluation JSON, development OOF threshold analysis, and final holdout predictions. All 1,000 portfolio rows were retained; 200 holdout rows have canonical probabilities, 800 development rows have blank probabilities and explicit unscored band. Customer row IDs were checked against raw dataset attributes. Model comparison has 12 rows; threshold chart has 102 rows (34 model/threshold combinations x 3 metrics). CV precision/recall are pooled OOF, other CV metrics are fold means. Portfolio and model comparison captions updated. Existing XML structure and seven action definitions retained. No Day14 tuning data used.

## Evidence
- dashboard/evidence/canonical_metric_verification.csv: 122 checks, zero failures; holdout counts, labels, ROC-AUC, AP, confusion-derived metrics, CV means and OOF F1/counts.
- RF selected by development mean AP 0.5664629249; threshold 0.45 selected by development OOF F1. Holdout ROC-AUC 0.7854761905, AP 0.6475471373, F1 0.5897435897 at 0.45; TN 90 FP 50 FN 14 TP 46.
- Customer risk bands and predicted flag retain the original descriptive 0.50 cutoff; not the selected operating threshold. Do not interpret unscored rows as low risk.
- Source protocol: 800 development, 200 holdout; distinct from 600/200/200 tuning.

## Runtime acceptance checklist (not executed)
Open corrected workbook in Tableau Desktop; confirm all three dashboards load, CSV connections refresh, null scores are excluded from probability plots, and legends/titles correctly distinguish 0.50 descriptive bands from selected threshold 0.45. Verify all seven click actions (purpose, checking, savings, duration, amount, risk band, bad rate by band) and clear/reset. Compare visible model metrics with evidence CSV. Capture three dashboard screenshots and filter before/after screenshots. No Tableau runtime or screenshots available in this environment. Do not mark full sign-off until these tests pass.

## Sign-off
Static package generation and numerical evidence complete. Visual acceptance and live filter verification remain blocked; no unconditional sign-off is claimed. Historical Risk is a proxy label, not a validated lending decision.
