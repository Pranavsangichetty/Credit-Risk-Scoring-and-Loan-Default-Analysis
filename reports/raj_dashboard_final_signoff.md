# Raj — BI/dashboard verification and conditional sign-off

Date: 2026-12-11 | Branch: Rishuraj

**Status: PASS with documented limitations — screenshot-based runtime acceptance completed for the agreed filter checklist.**

Corrected workbook: dashboard/credit_risk_dashboard_canonical.twbx. Original workbook retained. The corrected package was rebuilt from the repository workbook, not the separately uploaded variant. Three embedded CSVs were replaced using canonical final evaluation JSON, development OOF threshold analysis, and final holdout predictions. All 1,000 portfolio rows were retained; 200 holdout rows have canonical probabilities, 800 development rows have blank probabilities and explicit unscored band. Customer row IDs were checked against raw dataset attributes. Model comparison has 12 rows; threshold chart has 102 rows (34 model/threshold combinations x 3 metrics). CV precision/recall are pooled OOF, other CV metrics are fold means. Portfolio and model comparison captions updated. Existing XML structure and seven action definitions retained. No Day14 tuning data used.

## Evidence
- dashboard/evidence/canonical_metric_verification.csv: 122 checks, zero failures; holdout counts, labels, ROC-AUC, AP, confusion-derived metrics, CV means and OOF F1/counts.
- RF selected by development mean AP 0.5664629249; threshold 0.45 selected by development OOF F1. Holdout ROC-AUC 0.7854761905, AP 0.6475471373, F1 0.5897435897 at 0.45; TN 90 FP 50 FN 14 TP 46.
- Customer risk bands and predicted flag retain the original descriptive 0.50 cutoff; not the selected operating threshold. Do not interpret unscored rows as low risk.
- Source protocol: 800 development, 200 holdout; distinct from 600/200/200 tuning.

## Runtime acceptance — 2026-12-11
User operated Tableau Desktop and supplied genuine screenshots of the corrected workbook. Reviewer inspected screenshots, not a remote live session. All three dashboards rendered. Visible CV ROC-AUC LR/RF 0.745/0.757 and PR-AUC 0.555/0.566 match canonical rounded values; RF holdout precision at 0.50 is 0.506. Customer bands: low 64 good/5 bad; medium 36/14; high 40/41; development unscored 560/240. Total 1000.
Seven filter actions and portfolio reset demonstrated; checking and savings tested in combination. See [QA checklist](raj_dashboard_testing_checklist.md) and [evidence register](../dashboard/evidence/raj_runtime_evidence.md).
## Sign-off
PASS with limitations for academic BI dashboard use. Layout wrapping, clipped labels and partial holdout visibility remain. Refresh, null exclusion in every probability plot, exhaustive filter combinations and full legend review were not independently demonstrated. Historical Risk is a proxy, not a validated lending decision. Screenshot archive is now tracked at [dashboard/evidence/Raj_dashboard_screenshot_evidence.zip](../dashboard/evidence/Raj_dashboard_screenshot_evidence.zip). Final reviewer approval remains pending the outstanding runtime QA. No production lending approval is implied.
