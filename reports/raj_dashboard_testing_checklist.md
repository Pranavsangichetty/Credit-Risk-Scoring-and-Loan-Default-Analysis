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
