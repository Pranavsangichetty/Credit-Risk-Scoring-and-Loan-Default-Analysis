# Independent Tableau QA | Rishuraj (raj4089)

**Date:** 2026-12-15
**Status:** Static checks passed. Tableau Desktop acceptance is **blocked and not signed off**.

Audited `dashboard/credit_risk_dashboard_qa_candidate.twbx` from branch `Rishuraj`, commit `c9a5e00579d05aaa942479bb214e929dd0ba5dde`. Candidate SHA-256: `3955dc9e8f25211283c7dd8ff6d319e8cf2bdae8baf19ac3d031a4933e3b1735`. The workbook was not modified or resaved.

| Gate | What was verified | Desktop status |
|---|---|---|
| Data refresh | Three CSV connections resolve inside the package: Customer risk scores (1,000 rows), Model comparison (12 rows) and Threshold analysis (102 rows). ZIP integrity passed. | Not run. Refresh each source, save locally as a separate TWBX, reopen and re-audit. |
| Null handling | 183 Missing savings and 394 Missing checking categories. Both scores present on 200 holdout rows and blank on 800 development rows; no blank scores were counted as zero. | Not run. Confirm Missing is selectable; at reset the portfolio shows 1,000 and the customer list 200. Select the unscored band from each action source, confirm the list is empty, then clear and confirm 200 again. |
| Layout | The three dashboards are configured for a fixed 1,400 × 900 size. XML and packaged data cannot verify rendered text, clipping or spacing. | Not run. Inspect all three dashboards at the configured size, including headers, axis labels, legends, customer footer and the model table's CV and holdout columns. Fix and recheck in Desktop before capture. |
| Filters and resets | Seven action definitions use on-select and auto-clear. Recomputed all 38 tabulated reference cases from the packaged rows. | **0/7 interactions observed.** Run each action independently and clear it before the next. Confirm affected sheets and that Model Comparison is unchanged. |
| Screenshots | No new screenshots. The earlier archive is not evidence for this candidate. | Capture the three refreshed overview screens and selection/clear evidence for each action. |

## Runtime test notes

- The [runtime register](../dashboard/evidence/raj_filter_runtime_register_2026-12-15.csv) distinguishes recomputed reference values from Tableau observations, which are blank. For actions 6 and 7, `applications` is the historical cohort count; `scored_count` is the expected number eligible for the scored-only list.
- Actions 1–5 operate on Portfolio Risk Overview. Reset after each and verify 1,000 applications, a 30.0% historical bad rate, DM 3,271.258 mean amount and 20.903 months mean duration (subject to displayed rounding).
- On Customer Risk, action 6 starts from the stacked count chart (band and historical risk label); action 7 starts from the bad-rate chart (band). The XML target for each is the dashboard with only its source sheet excluded. Verify actual propagation to the sibling chart rather than assuming only the list changes. Check high/bad (41 scored rows), high band (81 scored rows) and unscored selections (zero eligible rows).
- Check at least one combined selection and clear each controlling mark individually. If the observed behavior differs, record the exact sequence and affected sheets before changing the configuration.
- Record Tableau version, run date, actual values, evidence filenames and final workbook hash. Do not sign off until all runtime gates pass.

## Reproduce the offline checks

```sh
python dashboard/audit_qa_candidate.py
```

Result: **149/149 static checks passed; 38/38 reference aggregates matched.** The audit compares packaged rows and metrics with the tracked dataset, evaluation JSON, holdout predictions and development threshold analysis. It does not exercise Tableau's runtime.

**Sign-off decision:** Hold Desktop acceptance. The available execution environment was Linux with no connected Windows or macOS Tableau Desktop session. No runtime evidence or personal approval from Rishuraj is asserted.
