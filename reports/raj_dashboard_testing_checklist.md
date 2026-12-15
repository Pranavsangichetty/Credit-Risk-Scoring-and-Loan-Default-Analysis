# Raj — Tableau QA checklist
2026-12-11 | Rishuraj | screenshot-based acceptance

| Test | Expected / observed | Result |
|---|---|---|
| Purpose car | 337, 31.5%, 3768 DM, 20.8 months | Pass |
| Checking little + vacation/others | 4, 25%, 5034 DM, 23 months | Pass combined |
| Savings Missing added | 1, 100%, 1358 DM, 24 months | Pass combined |
| Duration 13–24 months | 411, 29.7%, 2924 DM, 20.4 months | Pass |
| Amount >2000–5000 DM | 380, 26.6%, 3130 DM, 22.1 months | Pass |
| Customer count chart | high/bad segment 41, actual bad rate 100%, visible list bad only | Pass |
| Actual bad-rate chart | high band 81, 50.6%, visible list high only | Pass |
| Reset | 1000, 30%, 3271 DM, 20.9 months | Pass |
| Three dashboards render | Portfolio, Model Comparison, Customer Risk | Pass |
| Full refresh and null handling | Not demonstrated | Not tested |
| Full layout acceptance | Wrapped titles and clipped labels | Limitation |

Independent source recalculation: duration 411 records, 122 bad, mean amount 2923.7056, mean duration 20.3990; amount 380 records, 101 bad, mean amount 3129.6474, mean duration 22.0658. All eight displayed KPI comparisons match rounding. Source: [raw dataset](../german_credit_data.csv). Canonical numerical evidence: [CSV](../dashboard/evidence/canonical_metric_verification.csv). Combined actions do not establish exhaustive standalone behaviour.

## Outstanding reviewer acceptance tests

| Test | Procedure and expected result | Status |
|---|---|---|
| Refresh | Open a copy of canonical workbook, refresh all three data sources, save/reopen; verify 1000 portfolio rows, 200 scored, 800 unscored, 12 comparison rows and 102 threshold rows | Pending Tableau runtime |
| Probability nulls | Inspect every score plot/list; exclude null scores from probability-specific views without removing unscored portfolio counts; never replace null with zero | Pending Tableau runtime |
| Layout | Fit dashboards at intended display size; widen metric table, show both holdout columns, remove clipped/wrapped labels and verify legends | Pending Tableau runtime |
| Standalone filters | Reset before each of five portfolio and two customer actions; verify affected sheets and reset totals; test representative combinations | Pending Tableau runtime |
| Evidence | Capture after-refresh, full model comparison, null handling and standalone filter screenshots; record workbook version and actual results | Pending Tableau runtime |

Existing [screenshot archive](../dashboard/evidence/Raj_dashboard_screenshot_evidence.zip) supports earlier tests only. Do not mark pending tests passed without new evidence.


## 15 December follow-up

See [remaining Tableau QA remediation and evidence](raj_tableau_remaining_qa_2026-12-15.md). Static audit 149/149 passed; 38 filter/reset reference cases computed. Separate QA candidate now excludes unscored rows from the customer list, corrects caption and widens the model table at XML level. Actual Tableau refresh, rendering, independent interactions, new screenshots and final runtime sign-off remain pending. Previous screenshot observations are unchanged.
