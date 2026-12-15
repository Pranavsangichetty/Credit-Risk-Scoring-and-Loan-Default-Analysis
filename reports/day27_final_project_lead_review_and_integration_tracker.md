# Day 27 Final Project Lead Review and Integration Tracker

**Work day:** 12 December 2026 (Day 27, final day)  
**Audit completed:** 13 December 2026  
**Team lead:** Pranav  
**Repository:** `Pranavsangichetty/Credit-Risk-Scoring-and-Loan-Default-Analysis`

## Day 27 objective

Complete the team-lead's final-day repository audit, reconcile the work delivered by each owner, document unfinished tasks with evidence-based reasons, synchronize the team-lead branch and leave `main` curated. This tracker distinguishes submitted work from work that has passed reproducibility and acceptance review.

## Repository state

- `main` was at `cf4b9862e17160e3e9099c7dcca5e90a93c6e59c` (PR #61 merged).
- `Pranavsangichetty` was at `6f20b8915968fb025d36424af5a319100f4bccb3`, with 0 unique commits ahead and 18 commits behind `main`. It was fast-forwarded to the current `main` baseline without force before this Day 27 documentation update.
- `lav-kumar`: 0 ahead / 40 behind.
- `Divya-Akbari`: 12 ahead / 236 behind; PR #64 open.
- `Nivesh243`: 1 ahead / 70 behind.
- `Sirisha`: 12 ahead / 27 behind. A focused branch, `sirisha-shap-fairness-reproduction`, is 1 ahead / 0 behind with PR #63 open.
- `Rishuraj`: 2 ahead / 1 behind. PR #62 is merged into `Rishuraj`, not into `main`.

Branch ahead/behind counts are relative to the live `main` head at this audit. A branch being behind is not by itself proof that its owner has done no work.

## Pull-request decisions

| PR | Owner / scope | State | Decision |
|---|---|---|---|
| #61 | Rishuraj — canonical BI dashboard, evidence and reviewer corrections | Merged into `main` | Merge accepted; Tableau runtime QA still has explicit outstanding tests. |
| #62 | Rishuraj — canonical dashboard provenance audit | Merged into `Rishuraj` | Preserved on contributor branch; not part of `main`. The report blocks final dashboard approval. |
| #63 | Sirisha — reproducible holdout SHAP and fairness validation | Open | Keep under review pending exact-dependency clean run and source/artifact verification. |
| #64 | Divya — WoE/IV, leakage and fold-isolated feature-selection evidence | Open | Keep under review; missing source dependency and dataset-path mismatch prevent clean reproduction. |

## Owner-wise final status

### Lav Kumar — Data Engineering / EDA
Earlier cleaning, data-quality and dashboard-data contributions remain integrated through prior accepted PRs, including PR #55. The current `lav-kumar` branch has no unique commits ahead of `main`; no final-day contributor commit or clean-checkout execution evidence was found.

**Status: NOT COMPLETE for final handoff.** Still required:
- Reconcile the branch with current `main`.
- Run the complete tracked cleaning and dashboard-data workflow from a clean checkout.
- Submit exact commands, Python/package versions, logs, row counts, schemas and source-to-output validation.

### Divya Akbari — Statistical Analysis / Feature Engineering
PR #64 adds notebooks 07–12, reports and final feature-list outputs. Notebook 12's saved outputs report 25 folds, 275 audited calls, 100 fit calls, zero test rows seen by fit and repeated-fold ROC-AUC of 0.7669. This is useful submitted evidence, but it is not independently reproducible from the PR as submitted:
- Notebook 11/12 import `src.woe_encoder`, but `src/woe_encoder.py` is not present in the branch or PR changed-file list.
- The notebooks read `data/german_credit_data.csv`, which is absent; the canonical tracked dataset is `german_credit_data.csv` at repository root.
- PR #64 remains open and the branch is 236 commits behind `main`.

**Status: SUBMITTED, NOT ACCEPTED.** Still required: rebase, include the actual transformer source, correct the dataset path and rerun the notebooks/checks from a clean checkout with regenerated outputs.

### Nivesh — Machine Learning
Earlier baseline training and leakage-aware final evaluation contributions remain integrated through prior accepted PRs. The current `Nivesh243` branch is 1 ahead / 70 behind, but its only unique commit is a GitHub Actions bot commit from 30 November that changes `outputs/final_holdout_predictions.csv`. No new contributor-authored final-day update or PR was found.

**Status: NOT COMPLETE.** Still required:
- Submit a feature-by-feature semantic and post-outcome leakage audit, explaining whether each feature is available at the intended prediction time.
- Explicitly reconcile the canonical stratified 800/200 final-evaluation workflow with the separate 600/200/200 tuning workflow.
- Provide row-index, label, probability, model and threshold provenance for any proposed prediction-file change. Preserve the canonical `main` output unless a change is justified and reviewed.

### Sirisha — Explainability / Fairness
PR #63 is a focused submission containing selected-holdout preparation, SHAP and fairness scripts, and a reproduction report. The report records a 400-row canonical prediction comparison with no differences on six fields, a selected 200-row holdout, SHAP validation and fairness subgroup totals.

The remaining reproducibility issue is material: the report's local run used scikit-learn 1.9.1, while `requirements.txt` pins scikit-learn 1.9.0. The report explicitly leaves a fresh exact-dependency installation and final source review pending. PR #63 remains open.

**Status: PARTIALLY COMPLETE, NOT ACCEPTED.** Still required: fresh clean-environment install using the exact declared dependencies, rerun all four documented commands, inspect the generated outputs and complete focused PR review. Subgroup metrics remain descriptive diagnostics, not fairness certification.

### Raj / Rishuraj — BI / Dashboard
PR #61 is merged into `main`. The dashboard branch has additional provenance-audit work, and PR #62 was merged into `Rishuraj`. The audit report explicitly records **BLOCKED** final approval until the following are evidenced:
- Correct dataset-path metadata and reproducible source-to-extract lineage.
- Inspection of the actual Tableau workbook data sources, packaged extracts and calculated fields.
- Full refresh and checks for 1,000 portfolio rows, 200 scored and 800 unscored records, 12 comparison rows and 102 threshold rows.
- Null-score handling in every probability-specific view without dropping unscored portfolio records or replacing null with zero.
- Full layout/legend review and standalone testing of all five portfolio and two customer filter actions plus resets.
- Fresh after-refresh screenshots, corrected packaged workbook, reopen/refresh verification and final owner sign-off.

Earlier screenshot tests support selected KPIs and filters, but do not cover all of these outstanding acceptance tests.

**Status: NOT COMPLETE.** PR #61 merge and PR #62 branch merge do not equal final dashboard sign-off.

### Pranav — Team Lead / Integration
- [x] Audited live branch heads and PR states.
- [x] Reviewed the actual Divya and Sirisha submissions and recorded their reproducibility blockers.
- [x] Reviewed the dashboard audit and remaining Tableau QA gates.
- [x] Fast-forwarded `Pranavsangichetty` to the current `main` baseline without force.
- [x] Prepared this Day 27 tracker and updated the README, integration checklist and team-lead worklog.
- [x] Kept unverified contributor changes out of `main`.

**Status: DAY 27 TEAM-LEAD WORK COMPLETE.**

## Historical day-by-day documentation check

The current `main` tree contains the team-lead trackers for Days 1–20 (with some days grouped), and Days 23–26. Days 21–22 do not have a standalone team-lead tracker file in the current tree; this review does not invent missing daily activity. The README progress index is updated to link all available later trackers and this Day 27 report.

## Final release decision

- Keep PR #63 and PR #64 open until their source/dependency and clean-reproduction requirements are met.
- Do not merge the whole Divya, Sirisha, Lav, Nivesh or Rishuraj branches wholesale.
- Keep PR #62's dashboard audit report on `Rishuraj` until a separately reviewed main integration is justified.
- Preserve the canonical 800/200 final evaluation and its tracked holdout outputs. Keep 600/200/200 tuning results separate.
- Keep the historical `good` / `bad` target caveat and educational-use limitation in all reporting.

**Conclusion:** The Day 27 team-lead audit and documentation are complete. The overall project is **not technically complete** because Lav, Divya, Nivesh, Sirisha and Raj/Rishuraj still have the acceptance work listed above. No new model metrics, clean-checkout runs, SHAP values, fairness certification or Tableau runtime results were generated by this GitHub-only review.

## Post-Day 27 update — 14 December 2026

This addendum updates the historical Day 27 snapshot using the subsequent merged pull requests. It does not rewrite what was known during the 13 December audit.

### Pull-request changes since the Day 27 audit

| PR | Scope | Current result |
|---|---|---|
| #63 | Sirisha — canonical holdout SHAP and fairness scripts | Merged into `main` on 13 December 2026. |
| #64 | Divya — WoE/IV and fold-validation notebooks | Merged into `main` on 13 December 2026; the missing `src/woe_encoder.py` dependency and dataset-path issue still require correction before clean reproduction. |
| #66 | Sirisha — fresh Day 25/26 SHAP and fairness verification evidence | Merged into `main` on 14 December 2026. Adds the environment report, execution logs and regenerated SHAP/fairness outputs; it does not change analysis source code. |

### Sirisha — updated acceptance evidence

PR #66 reports a fresh run using scikit-learn 1.9.0, matching the exact project pin, plus SHAP 0.54.1, pandas 3.1.2, NumPy 2.5.5, joblib 1.6.0, matplotlib 3.11.2 and tabulate 0.10.0. The submitted logs record successful SHAP and fairness execution on the canonical 200-row holdout. SHAP produced 26 transformed features. Fairness validation records row-index order, actual-label alignment, probability validation, selected model/threshold and prediction-threshold consistency as passed; selected model is Random Forest at threshold 0.45.

Sex subgroup counts: female 61, male 139. Age-band counts: young 79, middle 73, older 48. These are descriptive subgroup diagnostics only; they are not fairness certification or evidence of lending suitability.

**Updated status: SHAP/fairness reproduction evidence submitted and integrated.** The specific exact-version rerun blocker recorded on Day 27 is addressed by the PR #66 report and logs. Preserve the limitations above; do not describe this as fairness certification.

### Nivesh — last recorded work and outstanding assignment

The latest Nivesh-authored commit in the reviewed PR #32 history is dated **26 November 2026** and is part of his Day 6–11 final-evaluation work. The final-evaluation package was selectively integrated through PR #37 on 28 November. No later Nivesh-authored semantic/post-outcome feature-audit submission was found in the reviewed repository history. The audit assigned during Days 25–27 therefore remains outstanding unless Nivesh supplies separate evidence outside GitHub.

**Last recorded Nivesh work day: Day 11 (26 November 2026).** This is distinct from the later team-lead assignment, which was not submitted in the repository.

### Updated project position

- Sirisha's fresh SHAP/fairness reproduction evidence is now integrated through PR #66.
- Divya's PR #64 is merged, but clean reproduction remains blocked by the missing transformer source and dataset path.
- Nivesh's semantic/post-outcome feature audit and explicit 800/200 versus 600/200/200 protocol reconciliation remain outstanding.
- Lav's clean-checkout pipeline evidence and Raj/Rishuraj's full Tableau runtime QA/sign-off remain outstanding.

The overall project is **not technically complete**. PR merge status is recorded separately from each remaining technical acceptance gate.

## Nivesh audit completion — 14 December 2026

The outstanding Nivesh assignment first recorded on 27 November (Day 12–13), and repeated in later project reviews, has now been completed as a team-lead repository/source audit. See [Nivesh Day 12–27 Semantic Feature and Evaluation-Protocol Audit](nivesh/day12-27_semantic_feature_and_protocol_audit.md).

### Findings and disposition

- Reviewed all nine raw predictors, the Risk target and the exported row index. No explicit post-outcome field was identified from the tracked schema/code. Source capture timestamps are absent, so availability at the actual credit-decision time cannot be certified.
- Flagged two semantic inconsistencies for future model review: Job is documented as categorical but treated as numeric by the canonical pipeline; missing Checking account values are described inconsistently as unknown/missing versus no account.
- Reviewed derived bins, account-status fields, monthly-payment proxy and target-informed WoE/IV features. WoE, IV and feature selection must remain fitted within training folds; Divya's clean reproduction remains a separate unresolved gate.
- Reconciled the canonical 800/200 and tuned 600/200/200 workflows. Both use the same deterministic first-stage stratified 80/20 split with random_state=42 on the same root dataset. Assuming unchanged dataset content and row order, the canonical 200-row holdout and the tuned workflow's nominal 200-row test partition are the same records. The canonical workflow has already reported on those records, so they are not a second project-wide blind test set.
- The 600-row training / 200-row validation / 200-row nominal test workflow tunes only on the 600 training rows; its 200 validation rows are used to select the threshold and report validation metrics, making those metrics exploratory/selection-biased. Its nominal test was not used by that script, but overlaps the already-reported canonical holdout.
- Re-reviewed the Nivesh branch's prediction-file change: only floating-point probability values changed at approximately 5e-14 maximum absolute difference; row indices, labels and binary predictions remained unchanged. Canonical `main` predictions remain authoritative.

**Status:** Nivesh's assigned semantic/protocol review is complete as a team-lead audit. It is not a contributor-authored submission, does not certify missing source metadata, and does not constitute a model rerun. No source code, metrics or canonical prediction files were modified. Divya's WoE/IV clean reproduction and the other owners' technical acceptance gates remain open.
