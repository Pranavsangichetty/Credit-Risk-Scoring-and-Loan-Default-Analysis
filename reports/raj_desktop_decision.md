# Tableau Desktop QA decision | 15 December 2026

Rishuraj (raj4089) branch · Tableau Desktop 2026.3 · **Release approval withheld**

[Desktop candidate](../dashboard/credit_risk_dashboard_desktop_candidate.twbx) SHA-256 `9e7f05cfb40fccab7f7783615ee388ddc728b8c468afde6dfb057d157abb3c86`. Original QA candidate preserved. Run `python dashboard/audit_qa_candidate.py --workbook dashboard/credit_risk_dashboard_desktop_candidate.twbx` with the tracked LF source bytes. 149/149 checks passed and 38/38 reference aggregates matched. Those 38 are recalculations. The audit script has no Desktop instrumentation.

## Desktop findings

* Original failed to open with D2E8DA72. Moved computed-sort before slices. Desktop opened the repaired TWBX. The [first repaired worksheet](../dashboard/evidence/raj_list_count.jpg) showed 200 marks. Scored rows cover the holdout only. Static checks preserve 800 unscored records, 183 missing savings and 394 missing checking values.
* Filtering directly on risk band let [development rows leak into the list](../dashboard/evidence/raj_unscored.jpg). Added a separate eligibility calculation based on non-null RF probability. The development/good segment then cleared the list. On the final candidate, the [whole development band](../dashboard/evidence/raj_development.jpg) also left it empty. [Clearing](../dashboard/evidence/raj_restore.jpg) restored scored customers and all four bands.
* Changed the canvas to 1400 x 780, adjusted containers, captions and KPI labels. [Portfolio baseline](../dashboard/evidence/raj_portfolio_rc.jpg) shows all four KPIs. The [earlier table](../dashboard/evidence/raj_models3.jpg) only displayed CV with holdout in a tooltip. The [revised table](../dashboard/evidence/raj_table_rc.jpg) shows 12 rows, CV followed by holdout. The right column lacks its own header. Some chart and customer headers truncate. Full layout acceptance remains open.
* Issued F5 on Portfolio, Model Comparison and Customer Risk. No error observed. No source-specific completion confirmation for Customer risk scores, Model comparison or Threshold analysis. Packaged CSV reconciliation passed. A Desktop save/reopen cycle remains unverified.

## Independent interaction observations

Screenshots are cropped Desktop captures. The seven tests below used the intermediate desktop_review build (SHA-256 d00224d32bbb75249d60b88139e98092016ac219bd260b910fe1f4cebafafd8a), before model table and KPI caption edits. The final candidate retains these actions. Each selection began at baseline. All five portfolio resets returned 1,000 / 30.0% / 3,271 DM / 20.9 months.

|Action and selection|Observed count / rate / mean DM / months, or chart response|Evidence|Clear|
|---|---|---|---|
|1 Car|337 / 31.5% / 3,768 / 20.8|[Selected](../dashboard/evidence/raj_purpose.jpg)|[Reset](../dashboard/evidence/raj_reset_1.jpg)|
|2 Checking little|274 / 49.3% / 3,175 / 21.3|[Selected](../dashboard/evidence/raj_checking.jpg)|[Reset](../dashboard/evidence/raj_reset_2.jpg)|
|3 Savings Missing|183 / 17.5% / 3,906 / 22.7|[Selected](../dashboard/evidence/raj_savings.jpg)|[Reset](../dashboard/evidence/raj_reset_3.jpg)|
|4 Duration 13–24|411 / 29.7% / 2,924 / 20.4|[Selected](../dashboard/evidence/raj_months.jpg)|[Reset](../dashboard/evidence/raj_reset_4.jpg)|
|5 Amount 2k–5k|380 / 26.6% / 3,130 / 22.1|[Selected](../dashboard/evidence/raj_amount.jpg)|[Reset](../dashboard/evidence/raj_reset_5.jpg)|
|6 High / bad|41 selected, rate chart narrowed to High. All bands restored|[Selected](../dashboard/evidence/raj_highbad.jpg)|[Reset](../dashboard/evidence/raj_reset_6.jpg)|
|7 High rate|Count chart narrowed to High. All bands restored|[Selected](../dashboard/evidence/raj_highband.jpg)|[Reset](../dashboard/evidence/raj_reset_7.jpg)|

[Segment exclusion](../dashboard/evidence/raj_nulltest.jpg) and [clear](../dashboard/evidence/raj_nullreset.jpg) were also captured on desktop_review. Exact list counts of 41 and 81 and every affected sheet were not independently counted. Cross-filter behavior warrants review because customer actions also changed the companion chart. No blanket pass for the 38 interactive cases, combined selections, source refreshes or final layout. No production lending approval.
