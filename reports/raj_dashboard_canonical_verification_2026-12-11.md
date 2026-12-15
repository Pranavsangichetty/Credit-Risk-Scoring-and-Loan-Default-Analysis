# BI Dashboard Canonical Verification — Raj / Rishuraj

**Date:** 2026-12-11  
**Owner:** Rishuraj (GitHub: `raj4089`; contributor branch: `Rishuraj`)  
**Repository baseline:** `main` at `6f20b8915968fb025d36424af5a319100f4bccb3`  
**Scope:** Read-only GitHub-source audit of dashboard files, source CSVs, model-evaluation JSON, and documentation.  
**Decision:** **NOT SIGNED OFF / CHANGES REQUIRED**. This is an evidence-backed partial verification, not a final Tableau workbook approval.

## 1. Relevant assets

- Existing Tableau packaged workbook: `dashboard/credit_risk_dashboard.twbx` (303,940 bytes). This binary workbook was **not opened or rendered in Tableau** during this audit; internal data-source connections, worksheet visuals, interactive filters and screenshots remain unverified.
- Original BI narrative: `reports/raj_bi_dashboard_insights.md` (dated 2026-11-22), reporting an older baseline model-comparison workflow.
- Newer data handoff: `outputs/dashboard/README.md` and extracts in `outputs/dashboard/`.
- Canonical final-evaluation evidence: `outputs/final_evaluation_metrics.json` and `outputs/final_holdout_predictions.csv`.
- Separate tuned-model validation evidence: `outputs/day13_tuning/tuning_summary.json` and `outputs/day14_validation/validation_summary.json`.

## 2. The two protocols are NOT interchangeable

| Element | Canonical final evaluation | Separate tuned-model workflow |
|---|---|---|
| Training/development | 800 | 600 |
| Validation | Development-only 5-fold CV (800) | 200 |
| Final holdout/test | 200 evaluated holdout | 200 reserved test, NOT evaluated in Day 14 |
| Model | Logistic Regression and Random Forest; RF selected by development CV PR-AUC | Tuned Random Forest |
| Selection | Model by development CV PR-AUC; thresholds by development OOF F1 | Hyperparameters by training CV AP; threshold by validation balanced accuracy |
| RF ROC-AUC | 0.7854761904761904 on 200 holdout | 0.7233333333333334 on 200 validation |
| RF AP/PR-AUC | 0.6475471373483427 on 200 holdout | 0.5179730236327388 on 200 validation |
| Classification threshold | 0.45 selected on development OOF | 0.55 selected on validation |

At the canonical RF threshold of 0.45, holdout confusion counts are **TN 90, FP 50, FN 14, TP 46**, balanced accuracy **0.7047619047619048**, bad-class precision **0.4791666666666667**, recall **0.7666666666666667**, and F1 **0.5897435897435898**. At its default threshold of 0.50, canonical RF counts are **TN 100, FP 40, FN 19, TP 41**. State the threshold beside any metric or confusion matrix.

The tuned-model threshold 0.55 produces **TN 105, FP 35, FN 24, TP 36**, accuracy **0.705**, balanced accuracy **0.675**, precision **0.5070422535211268**, recall **0.60** and F1 **0.549618320610687**. These must not be labelled canonical final-holdout results.

## 3. Completed source-file checks

| Check | Result | Evidence |
|---|---|---|
| Dataset overview | **PASS for counts only** | 1,000 rows, 700 good/300 bad; saving account missing=183, checking account missing=394; the canonical evaluation records 9 predictors after excluding target/index. |
| Dashboard CSV provenance | **PASS for declared tuned sources** | Five exact Git blob matches: `validation_predictions.csv` ↔ Day 14 validation predictions (`3c8bc0a6...`), `model_performance.csv` ↔ Day 14 threshold metrics (`5fd0bdb3...`), `confusion_matrices.csv` ↔ Day 14 confusion matrices (`55bde2c0...`), `global_shap_importance.csv` ↔ Day 16 SHAP source (`a7ad5ac6...`), `individual_explanations.csv` ↔ Day 17 summary (`27428dc8...`). Matching hashes establish copying, not canonical protocol correctness. |
| Validation prediction extract | **PASS internal consistency** | Exactly 200 records (140 good, 60 bad); each saved prediction agrees with probability ≥ 0.55; recomputed TN=105, FP=35, FN=24, TP=36. |
| Threshold table | **PASS internal consistency** | All 10 threshold rows reconcile arithmetically with confusion-matrix rows for accuracy, balanced accuracy, bad precision, recall and F1. |
| Protocol separation in data package | **FAIL for canonical sign-off** | `outputs/dashboard/README.md` explicitly sources the 600/200/200 Day 14 validation and 0.55 threshold, rather than `outputs/final_evaluation_metrics.json` and canonical holdout. |
| Dataset source path | **FAIL metadata reference** | `outputs/dashboard/dataset_overview.json` says `data/german_credit_data.csv`, whereas tracked raw CSV is `german_credit_data.csv` at repository root. |
| Existing BI insight numbers | **NEEDS RECONCILIATION** | The Nov 22 narrative uses earlier full-1,000-row CV and a 200-row holdout; the canonical Nov 28 final workflow uses CV confined to 800 development records. Similar-looking holdout values are not a provenance guarantee. |
| Tableau workbook sources | **NOT TESTED** | The `.twbx` is binary and was not unpacked or rendered in Tableau. Current packaging and actual connections remain unknown. |
| Visual marks and filters | **NOT TESTED** | The old narrative describes 3 dashboards, 17 sheets and 7 click-to-filter actions, but these are historical author claims, not verified interaction tests. |
| Screenshots | **NOT PROVIDED** | No newly captured Tableau screenshots; do not substitute CSV files for visual evidence. |

**Additional source separation:** `outputs/final_holdout_predictions.csv` has 400 data rows: 200 per model, over the same 200-record holdout. It is not a 400-person holdout. The Day 14 validation prediction file has 200 rows from a *different* split. Avoid a concatenated 600-row count or aggregating models together as distinct people.

## 4. Required fixes before final sign-off

1. Choose and document the dashboard's primary protocol as the **canonical 800/200 final evaluation**. Source model comparison, final metrics, holdout predictions and selected thresholds from `outputs/final_evaluation_metrics.json`, `outputs/final_holdout_predictions.csv` and the corresponding development CV evidence. If tuned validation is shown, place it on a distinctly labeled **Experimental Tuning — 600/200/200** page, with no shared model/threshold filters or unqualified cross-protocol KPI aggregations.
2. Update extract lineage and the incorrect dataset path. Ensure refresh scripts reproduce every displayed table from tracked root-level inputs, with clean-checkout execution logs and input/output hashes.
3. Reconcile or remove the older Nov 22 baseline values and risk-band claims wherever the Tableau workbook uses them. Explicitly distinguish `N=1,000` portfolio summaries, `N=800` development CV, and `N=200` final holdout.
4. Open `dashboard/credit_risk_dashboard.twbx` in Tableau Desktop/Public; inspect each actual data source, packaged extract and calculated field; compare displayed KPI/model metrics/confusion values against the canonical source. Verify all dashboard sheets, mark counts, risk-label mapping, axis scales, labels, missing categories, filters, clearing actions and cross-filter propagation.
5. Capture **real screenshots**: dashboard overview with source/row counts; model comparison at selected canonical threshold; canonical confusion matrix; all filter states before/after clicking and after clearing; workbook data-source/connection view; and separate tuned page (if retained). Record Tableau version and the revision/commit used.
6. Re-export, repackage and publish the corrected workbook with the exact source files and a concise refresh README, then attach screenshots and a final owner sign-off. The current source-only report is not that sign-off.

## 5. Proposed sign-off block (do not check until verified)

- [ ] Canonical model metrics and displayed Tableau KPIs independently reconciled
- [ ] Dataset path and lineage repaired, clean-checkout regeneration verified
- [ ] Canonical 800/200 and tuned 600/200/200 sections visually and logically isolated
- [ ] All worksheets and seven claimed filter interactions actually retested
- [ ] Screenshots attached and reviewed
- [ ] Corrected packaged workbook saved and independently reopened

**Owner verdict:** BLOCKED — no final dashboard approval until the above evidence exists.

**No scripts, models, metrics, data, dashboard binary or canonical README were modified as part of this audit.**
