# Raj — Remaining Tableau QA remediation and evidence
Date: 2026-12-15 | Owner: Rishuraj | Branch: Rishuraj

**Verdict: STATIC QA PASS (149/149); TABLEAU DESKTOP RUNTIME ACCEPTANCE PENDING.** This is not a final runtime sign-off. No fresh Tableau screenshots or interactive test results are asserted.

## Scope and provenance
- Synced with main at a8dba37f840533afdc4bcfb7782ed45569cfc05c, retaining the branch's original verification report.
- Original canonical workbook retained unchanged (Git blob 9db054024408c513e68dcf133e89d0c4501abf39). Source: root german_credit_data.csv, final_evaluation_metrics.json, final_holdout_predictions.csv and development_oof_threshold_analysis.csv under outputs.
- New [QA candidate](../dashboard/credit_risk_dashboard_qa_candidate.twbx), blob 289229b5f5c58100f73c3f073db6cba1c5ac6e5b, produced by scoped edits to the packaged workbook XML. It is not yet saved/reopened in Tableau Desktop.
- [149 static checks](../dashboard/evidence/raj_static_workbook_checks_2026-12-15.csv) were executed by independently reading the actual GitHub workbook ZIP and comparing its embedded CSVs with tracked sources. All passed after correcting the audit parser to interpret the raw CSV's literal NA as missing (not a data change). Checks include 24 comparison values, 102 development threshold values, row-level consistency, source connections and action configuration. These checks supplement, rather than replace, the previous 122 metric checks.
- [38 expected filter/reset cases](../dashboard/evidence/raj_expected_filter_results_2026-12-15.csv) calculated from workbook rows; these are reference expectations, not observed clicks.

## Remediation
| Item | Completed offline | Remaining runtime gate |
|---|---|---|
| Data refresh | All three text connections resolve to included CSVs; 1000 portfolio, 12 comparison and 102 threshold rows checked against canonical sources. Package entry CRCs verified. | Refresh all three connections in Tableau Desktop, save and reopen; no refresh invocation was performed offline. |
| Null handling | RF and LR scores present for exactly 200 holdout customers; 800 development rows have blank scores/flag and explicit unscored band. 183 savings and 394 checking missing values preserved. Candidate adds a scored-band inclusion filter to Customer Risk List only. | Verify that the list contains 200 at reset, zero unscored rows, and that summary charts still include 1000. Click unscored and clear; expected list empty and then 200. |
| Layout | Candidate widens model metrics table from 21.571% to 45% of dashboard width, adjusts threshold pane to 55%, replaces obsolete OOF customer caption with holdout/unscored description and educational-use warning. | Render at intended display size; verify labels, titles, legends, axes and both holdout columns. No visual acceptance is claimed. |
| Filters/reset | All seven XML actions use on-select with auto-clear; all action definitions unchanged in candidate. 38 expected cases calculated, including every portfolio category, band/risk segment and full reset. | Test each action independently on candidate, inspect all affected sheets and clear after each. Verify combined filters and no unintended cross-propagation. |
| Screenshots | Original archive independently matched repository Git blob 60576cb1887560cd956a3379341d0674007d2ea2; 12 WebP files, ZIP integrity passed. | Capture fresh screenshots of candidate after refresh and each interaction/reset. Existing archive is dated 11 December, not new evidence. |

Independent post-upload re-fetch of candidate verified every ZIP entry CRC, byte-for-byte identity of all three embedded CSVs with original, all seven action definitions unchanged, 17 worksheets and 3 dashboards retained, scored-list filter present, caption updated and table width adjusted. XML edits use the existing workbook's filter convention; Tableau's interpretation remains unverified.

## Runtime reference checklist
Reset before each case. Values below are expected from underlying rows (rounded for UI), not newly observed.
| Action | Selection | Applications | Bad rate | Mean amount DM | Mean duration months |
|---|---|---:|---:|---:|---:|
| Reset portfolio | All | 1000 | 30.0% | 3271 | 20.9 |
| 1 | Car | 337 | 31.5% | 3768 | 20.8 |
| 2 | Checking little | 274 | 49.3% | 3175 | 21.3 |
| 3 | Savings Missing | 183 | 17.5% | 3906 | 22.7 |
| 4 | Duration 13–24 m | 411 | 29.7% | 2924 | 20.4 |
| 5 | Amount 2k–5k DM | 380 | 26.6% | 3130 | 22.1 |
| 6 | High / bad | 41 | 100% | 4675 | 30.3 |
| 7 | High band | 81 | 50.6% | 4407 | 27.1 |

For actions 6 and 7, the counts refer to selected customer records, not portfolio KPI cards. Customer list at cleared state is expected to contain 200 scored rows; band charts at reset should still account for 1000 historical records, including 800 unscored. Each selection, reset and affected view must be confirmed in Tableau.

## Evidence handoff
- Open candidate, refresh each data source, save a separate final .twbx, close/reopen. Capture connection view and refreshed dashboard overviews.
- Capture before/after/clear screenshots for all seven actions, null handling and full model table. Record actual values, Tableau version, saved workbook hash and test date. Compare against the reference CSV.
- Retain the earlier [screenshot archive](../dashboard/evidence/Raj_dashboard_screenshot_evidence.zip) as historical evidence only.
- Final approval remains blocked on actual Tableau runtime checks; no synthetic or reconstructed screenshots supplied. No production lending approval implied.
