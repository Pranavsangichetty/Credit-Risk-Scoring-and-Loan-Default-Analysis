# Project Integration Checklist

**Project:** Credit Risk Scoring and Loan Default Analysis  
**Team lead:** Pranav Kumar  
**Shared baseline:** `main`

## Integration policy

The `main` branch is the consolidated, reviewable project workspace. It should contain only canonical project deliverables that are relevant, non-duplicative and sufficiently reviewed for shared use.

Do not merge every file from every member branch by default. A branch may contain drafts, temporary experiments, duplicate reports, personal worklogs or unverified outputs. Keep those in the contributor branch unless they are needed in the shared project.

## Review before integration

- [ ] Confirm the branch is the member's assigned branch and is current with `main`.
- [ ] Inspect the complete file diff, not just the commit message.
- [ ] Check whether the same file or analysis already exists in `main`.
- [ ] Confirm filenames, paths, dependencies and dataset assumptions.
- [ ] Check that code is relevant to the agreed project scope.
- [ ] Verify notebook outputs or script execution where practical.
- [ ] Confirm metrics are actual generated results, not estimates or placeholders.
- [ ] Check that no credentials, private information, unnecessary raw data or large temporary files are included.
- [ ] Open a focused pull request containing only the approved deliverables.
- [ ] Review and merge only after resolving conflicts and recording limitations.

## What belongs in main

| Contribution | Shared integration rule |
|---|---|
| Data cleaning | Integrate the canonical reproducible cleaning workflow and data-quality evidence. Avoid multiple competing cleaned datasets. |
| EDA and statistics | Integrate the final useful notebooks/reports; omit duplicate drafts and temporary exports. |
| Feature engineering | Integrate the selected feature pipeline and its explanation after reviewing calculations. |
| Model development | Integrate reusable training/validation code, dependencies and concise run instructions. |
| Model results | Integrate only verified metrics and outputs with run details. |
| Explainability/fairness | Integrate evidence-based interpretation and limitations. |
| Dashboard | Integrate the agreed final dashboard artifact and documented data source. |
| Daily personal notes | Keep team-lead worklogs in the team-lead branch or the designated tracker; do not copy every personal note into main. |

## Branch responsibilities

- `main`: stable, consolidated project deliverables.
- `Pranavsangichetty`: team-lead coordination, daily worklogs, integration decisions and documentation changes proposed through PRs.
- `lav-kumar`, `Divya-Akbari`, `Nivesh243`, `Sirisha`, and Raj's confirmed branch: member development and evidence before review.

Contributor branches remain useful for attribution and development history. They are not required to be deleted after their accepted files are integrated.

## Current release checks

- [x] Lav: cleaning workflow, cleaned-data checks and Day 8 data-quality validation report (PR #25); obtain separate Day 9 sign-off if further model-input audit was performed.
- [x] Divya: updated WoE/IV tables and feature-importance notebook integrated (PR #26); independently review fold isolation and feature-selection timing.
- [x] Nivesh: leakage-aware Days 6–11 final evaluation, development-only model/threshold selection and generated holdout evidence integrated through curated PR #37. [ ] Manual semantic/post-outcome feature review remains pending.
- [x] Sirisha: global SHAP plots/feature-importance outputs and full-dataset Age/Sex subgroup diagnostics plus documentation integrated through curated PR #28. [ ] Reproducible SHAP pipeline and independent-holdout fairness assessment still pending.
- [ ] Raj: Day 9 dashboard consistency review against current model outputs and updated evidence if changes are required.
- [x] Pranav: audit main and team-lead branch, fast-forward personal branch and prepare Day 9 tracker/documentation PR.

## Model-quality guardrails

The dataset contains 1,000 records and a historical `good` / `bad` label. Report bad-class precision, recall and F1, ROC-AUC, PR-AUC and balanced accuracy; do not rely on accuracy alone. Do not describe the target as a future default outcome with a defined horizon. Do not use this educational project for actual lending decisions.

## Daily review record

| Date | Branch / PR | Files accepted | Files left out and reason | Decision |
|---|---|---|---|---|
| 2026-11-21 | PR #9 and PR #10 | Divya's analysis notebooks/PDF summaries; Nivesh's ML scripts and supporting documentation | Keep future drafts, duplicate copies and unverified metrics out | Merged; continue validation |
| 2026-11-23 | PR #22 | Day 8 tracker, team-lead documentation, selected executed ML outputs/report builder | Excluded Nivesh's README replacement, contributor-only Actions workflow and duplicate validation script | Merged |
| 2026-11-24 | PR #25 | Lav's Day 8 data-quality validation report | No additional Day 9 sign-off evidenced in reviewed PR list | Merged |
| 2026-11-24 | PR #26 | Updated WoE/IV and feature-importance notebooks; engineered and WoE datasets; IV tables | No SHAP plots/fairness report or Day 9 model-validation rerun in this PR | Merged |
| 2026-11-24 | Team-lead Day 9 PR (to be opened) | Day 9 tracker, README progress link and coordination checklist/worklog updates | Keep personal worklog on team-lead branch; no unverified analysis artifacts | Prepared for review |


## Day 10–11 final review — 26 November 2026

- [x] Lav: Day 10 data/feature-output validation report merged through PR #29; report's stated scope and limitations recorded.
- [ ] Divya: review additional branch notebooks and complete fold-isolated WoE/IV and feature-selection validation.
- [x] Nivesh: corrected final evaluation script, 5-fold development metrics, OOF threshold analysis, separate holdout results and run metadata integrated through PR #37. [ ] Manual semantic feature review remains pending.
- [x] Sirisha: curated SHAP outputs, feature documentation and full-dataset subgroup diagnostics merged through PR #28. [ ] Reproducible SHAP generation and independent-holdout Age/Sex fairness assessment remain pending.
- [ ] Raj: provide final dashboard consistency review against the canonical model outputs.
- [x] Pranav: audit live branches/PRs, fast-forward team-lead branch, prepare Day 10–11 tracker and update README/worklog/checklist.

### Day 10–11 integration record

| Date | Branch / PR | Files accepted | Files left out and reason | Decision |
|---|---|---|---|---|
| 2026-11-26 | PR #29 | Lav's Day 10 feature-engineering/data-output validation report | Report does not independently recompute all WoE/IV values or model metrics | Merged; use within its stated scope |
| 2026-11-26 | PR #28 | Explainability documentation, Day 1/2 feature docs, SHAP plots/CSV, Age/Sex descriptive subgroup CSVs and Day 4 report; README conflict resolved using canonical main content | Excluded duplicate raw dataset, scripts requiring absent `outputs/random_forest.joblib`, and duplicate Day 3 feature summary | Merged after curation; fairness figures remain full-dataset descriptive diagnostics |
| 2026-11-26 | Team-lead Day 10–11 review | Final integration tracker, README progress update, worklog and checklist review | No unverified model metrics or incomplete contributor artifacts added | Prepared for focused PR |

**Release gate:** Do not describe the project as technically complete until the outstanding model validation, explainability/fairness and dashboard checks are supported by reproducible evidence.


## Day 12–13 review — 27–28 November 2026

- [x] Pranav: verify `Pranavsangichetty` and `main` are synchronized before starting this review; prepare Day 12–13 tracker and coordination record.
- [ ] Lav: submit fresh Day 12–13 data/feature handoff verification; prior Day 10 report remains within its stated scope.
- [ ] Divya: provide fold-isolated WoE/IV and feature-selection validation.
- [ ] Nivesh: correct and execute the final-evaluation workflow, then submit reproducible CV and separate holdout evidence. PR #32 remains under review; do not treat its existing metrics as a new Day 10/11 run.
- [ ] Sirisha: provide reproducible SHAP generation and independent-holdout fairness assessment.
- [ ] Raj: provide final dashboard consistency sign-off against approved canonical outputs.

### Day 12–13 PR review record

| Date | Branch / PR | Review finding | Decision |
|---|---|---|---|
| 2026-11-28 | PR #32 / PR #37 — Nivesh243 | Original branch was substantially diverged; accepted final script, dependencies, Day 10/11 docs, generated metrics and holdout diagnostics were curated onto a clean main-based branch. Canonical README and original baseline holdout predictions preserved. | PR #37 merged; original PR #32 closed as superseded |

**Release gate:** Nivesh's leakage-aware final evaluation pipeline and generated holdout evidence are integrated. Semantic feature review, reproducible SHAP, comprehensive independent fairness review and dashboard consistency sign-off remain outstanding.


## Day 15 review — 30 November 2026

- [x] Pranav: audit live branches and PRs; fast-forward `Pranavsangichetty` to the latest `main` head without force.
- [x] Pranav: verify PR #39, #40 and #41 are merged and document the Day 13 600/200/200 tuning split and its reserved validation/test partitions.
- [x] Pranav: review PR #42 and request changes for missing model artifacts, legacy holdout source, holdout-based model-selection provenance and validation gaps.
- [ ] Lav: provide Day 14 validation-set evaluation while keeping the final test partition untouched; confirm data/feature handoff.
- [ ] Divya: complete fold-isolated WoE/IV and feature-selection validation; review additional notebooks before integration.
- [ ] Nivesh: complete semantic/post-outcome feature review and reconcile the separate 800/200 evaluation protocol with Day 13 tuning without mixing metrics.
- [ ] Sirisha: address PR #42 review; provide reproducible SHAP and corrected holdout subgroup diagnostics based on the canonical final-evaluation predictions.
- [ ] Raj: provide final dashboard consistency sign-off against approved model outputs.
- [x] Pranav: prepare Day 15 tracker, README progress update, worklog and integration checklist on the team-lead branch.
- [ ] Pranav: merge the focused Day 15 documentation PR and verify final branch synchronization.

### Day 15 review record

| Date | Branch / PR | Review finding | Decision |
|---|---|---|---|
| 2026-11-29 | PR #39 | Day 11 baseline validation review and selected feature-engineering/WoE outputs added | Merged; retain documented scope |
| 2026-11-29 | PR #40 | Day 12 explainability/fairness status added | Merged; outstanding evidence remains open |
| 2026-11-29 | PR #41 | Day 13 Random Forest tuning integrated; 600 training / 200 validation / 200 reserved test split | Merged; Day 14 validation and final test remain separate |
| 2026-11-29 | PR #42 | SHAP scripts require model artifacts absent from main; fairness script uses legacy holdout output with holdout-based model-selection metadata | Changes requested; not merged |
| 2026-11-30 | Team-lead Day 15 update | Branch audit, PR #42 review, tracker/README/worklog/checklist updates | Prepared for focused documentation PR |

**Release gate:** Do not mark the project complete until Day 14 validation, fold-isolated feature engineering, semantic leakage review, reproducible explainability, independent fairness review, dashboard consistency and final test evaluation are evidenced. The target remains a historical good/bad label and this is an educational project only.


## Day 16 review — 1 December 2026

- [x] Pranav: audit the live branch heads and fast-forward `Pranavsangichetty` to the current `main` head without force.
- [x] Pranav: verify PR #42 is merged and inspect the actual merged SHAP/fairness scripts and outputs.
- [x] Pranav: record that PR #42's merge does not establish reproducibility: SHAP scripts still require absent `outputs/random_forest.joblib` / `outputs/logistic_regression.joblib`; fairness script still reads legacy `outputs/holdout_predictions.csv`.
- [ ] Lav: provide reproducible Day 14 validation evidence and final data/feature handoff checks.
- [ ] Divya: provide fold-isolated WoE/IV and feature-selection validation.
- [ ] Nivesh: complete source-feature semantic/post-outcome review and document the distinct 800/200 and 600/200/200 evaluation protocols.
- [ ] Sirisha: provide a reproducible SHAP workflow and corrected subgroup analysis from `outputs/final_holdout_predictions.csv`, with row-index and model/threshold provenance checks.
- [ ] Raj: provide dashboard consistency sign-off against the approved canonical output files.
- [ ] Pranav: review and merge the focused Day 16 documentation PR; verify final branch synchronization.

### Day 16 integration record

| Date | Branch / PR | Review finding | Decision |
|---|---|---|---|
| 2026-12-01 | PR #42 post-merge audit | PR #42 merged on 30 November, but SHAP scripts still require absent model artifacts and fairness script still reads the legacy holdout file. | Retain merge history; corrective reproducibility/provenance work remains required |
| 2026-12-01 | Team-lead Day 16 update | Branch fast-forward, Day 16 tracker, README status and release gates | Prepared on `Pranavsangichetty` for focused review |

**Release gate:** PR merge status alone is not technical sign-off. Do not mark explainability or fairness complete until the scripts execute from a clean checkout and use the approved canonical evaluation outputs. Keep fold-isolated feature engineering, semantic leakage review, Day 14 validation, final-test protocol and dashboard sign-off open until evidenced.


## Day 17–18 review — 2–3 December 2026

- [x] Pranav: audit the live branch heads and fast-forward `Pranavsangichetty` to the current `main` baseline without force.
- [x] Pranav: inspect PR #47's full changed-file list and verify the merged explainability source files.
- [x] Pranav: confirm that the SHAP scripts still depend on model artifacts absent from the tracked repository.
- [x] Pranav: confirm that the fairness script still reads the legacy holdout CSV and expects columns that differ from the canonical final-holdout CSV.
- [x] Pranav: record the distinction between PR merge status and technical reproducibility.
- [ ] Lav: provide Day 14 validation and final data/feature handoff evidence.
- [ ] Divya: provide fold-isolated WoE/IV and feature-selection validation.
- [ ] Nivesh: complete semantic/post-outcome feature review and document the separate 800/200 and 600/200/200 protocols.
- [ ] Sirisha: repair and execute reproducible SHAP workflows and canonical final-holdout fairness diagnostics with row-index/provenance checks.
- [ ] Raj: provide dashboard consistency sign-off against approved canonical outputs.
- [ ] Pranav: review evidence and PRs before any integration decision.

### Day 17–18 integration record

| Date | Branch / PR | Review finding | Decision |
|---|---|---|---|
| 2026-12-02 | PR #47 post-merge audit | PR #47 updates two SHAP images and the Day 4 report but does not change the source scripts or add the missing model artifacts. The fairness script remains tied to the legacy holdout schema. | Keep PR #47 in history; technical reproducibility and fairness evidence remain pending |
| 2026-12-02 | Team-lead Day 17–18 update | Branch synchronization, tracker, README, checklist and worklog updates | Prepared on `Pranavsangichetty` for focused review |

**Release gate:** Do not mark SHAP or fairness complete until clean-checkout execution uses tracked model-building inputs and the canonical final-holdout predictions with verified row alignment and provenance.

## Day 19–20 review — 4–5 December 2026

- [x] Pranav: audit live branch heads and fast-forward `Pranavsangichetty` to current `main` without force.
- [x] Pranav: verify PR #48, #49 and #51 are merged.
- [x] Pranav: compare five PR #52 dashboard extracts with their stated source CSVs; all five are exact matches.
- [x] Pranav: request changes on PR #52 because its cleaning script and README reference a missing `data/german_credit_data.csv` path while the tracked dataset remains at repository root.
- [x] Pranav: request changes on PR #50 because it is 63 commits behind current main, rewrites the accepted training workflow and proposes a competing final-holdout CSV schema.
- [ ] Lav: align the raw dataset path and repository policy, rerun documented commands from a clean checkout and provide evidence.
- [ ] Sirisha: rebase and submit focused independent-holdout SHAP/fairness changes using the current canonical main outputs and schema.
- [ ] Divya: provide fold-isolated WoE/IV and feature-selection validation.
- [ ] Nivesh: provide semantic/post-outcome feature review and document the separate 800/200 and 600/200/200 protocols.
- [ ] Raj: provide dashboard consistency sign-off against approved canonical outputs.
- [ ] Pranav: review corrected PRs, curate integration and verify final release gates.

### Day 19–20 integration record

| Date | Branch / PR | Review finding | Decision |
|---|---|---|---|
| 2026-12-04 | PR #52 — Lav | Five dashboard extracts exactly match their source files. Dataset path used by the updated cleaning script and README is absent from the repository tree. | Changes requested; rerun after path correction |
| 2026-12-05 | PR #50 — Sirisha | PR is substantially divergent and introduces a competing 200-row final-holdout schema plus a large training workflow rewrite. | Changes requested; require rebase and focused schema-compatible PR |
| 2026-12-05 | Team-lead Day 19–20 update | Branch synchronization, contributor PR review, tracker, README, checklist and worklog updates | Prepared for focused documentation PR |

**Release gate:** Keep the two evaluation protocols separate. Do not replace the canonical 800/200 outputs with the alternative 200-row workflow. Do not mark reproducibility or fairness complete until corrected scripts run against tracked canonical inputs and pass row-alignment/provenance checks.

## Day 23 review — 8 December 2026

- [x] Confirm PR #55 is merged and record its merge commit.
- [x] Record that the five dashboard extracts checked for PR #55 match their declared source CSVs.
- [ ] Obtain independent clean-checkout execution evidence for Lav's merged pipeline; merge status alone is not execution proof.
- [ ] Keep PR #54 unmerged until it is rebased and reconciled with the canonical 800/200 final-evaluation output and schema.
- [ ] Require row-index/label/probability/model/threshold provenance and reproducible SHAP/fairness scripts before accepting independent-holdout explanations.
- [ ] Obtain Divya's fold-isolated WoE/IV and feature-selection evidence.
- [ ] Obtain Nivesh's semantic/post-outcome feature audit and explicit evaluation-protocol reconciliation.
- [ ] Obtain Raj's dashboard sign-off against canonical approved outputs.

See [Day 23 Project Lead Review and Integration Tracker](../reports/day23_project_lead_review_and_integration_tracker.md). Do not mark the project complete until all applicable evidence gates are closed.


## Day 24 review — 9 December 2026

- [x] Confirm `main` and `Pranavsangichetty` are synchronized at the Day 23 baseline before today's changes.
- [x] Audit contributor branches and verify there are no open pull requests.
- [x] Record PR #54 as closed unmerged; do not integrate its competing 200-row holdout output or rewritten training workflow.
- [x] Compare Nivesh's unique prediction-file change with canonical main; preserve main because row indices, labels and binary predictions are unchanged and only floating-point probability values differ.
- [ ] Divya: rebase the WoE validation work, add the missing `src/woe_encoder.py`, reconcile the dataset path and rerun all checks from a clean checkout.
- [ ] Nivesh: complete the semantic/post-outcome feature audit and document the separate 800/200 final evaluation and 600/200/200 tuning protocols.
- [ ] Sirisha: provide a focused canonical-schema update and fresh SHAP reproduction in an approved environment; include subgroup counts and limitations.
- [ ] Lav: provide clean-checkout pipeline commands, environment details and execution logs.
- [ ] Raj: provide final dashboard sign-off against approved model evaluation outputs.
- [x] Add the Day 24 tracker and update README, checklist and worklog.
- [x] Synchronize `Pranavsangichetty` to the updated `main` baseline without force.

See [Day 24 Project Lead Review and Integration Tracker](../reports/day24_project_lead_review_and_integration_tracker.md). The team-lead review is complete; technical release gates remain open until the listed evidence is supplied and reviewed.


## Day 25 review — 10 December 2026

- [x] Audit live `main` and `Pranavsangichetty` heads; confirm they are synchronized before today's documentation update.
- [x] Refresh contributor branch comparisons and check open PR state.
- [x] Record Day 25 owner-wise tasks and acceptance evidence in the Day 25 tracker.
- [ ] Lav: provide clean-checkout execution logs, environment details and source-to-output validation for the data/dashboard pipeline.
- [ ] Divya: rebase WoE/IV work, track the required transformer source, reconcile dataset paths and rerun fold-validation checks from a clean checkout.
- [ ] Nivesh: submit the semantic/post-outcome feature audit and document the separate 800/200 final-evaluation and 600/200/200 tuning protocols.
- [ ] Sirisha: provide fresh reproducible SHAP outputs and canonical holdout fairness diagnostics with row-index/model/threshold provenance and subgroup limitations.
- [ ] Raj: provide final dashboard consistency sign-off against approved canonical evaluation outputs.
- [ ] Pranav: review resulting PRs file by file and integrate only focused, reproducible, non-duplicative deliverables.
- [x] Update README, integration checklist and team-lead worklog with the Day 25 review.
- [x] Synchronize `Pranavsangichetty` to the updated `main` head without force and verify both branch heads.

See [Day 25 Project Lead Review and Integration Tracker](../reports/day25_project_lead_review_and_integration_tracker.md). The documentation review is not a technical sign-off; each outstanding gate remains open until its evidence is submitted and verified.


## Day 26 review — 11 December 2026

- [x] Verify repository permissions, live main/team-lead branch heads and open PR state.
- [x] Refresh all contributor branch comparisons and inspect closed-unmerged PR #56.
- [x] Add the Day 26 project-lead tracker on `Pranavsangichetty`.
- [ ] Lav: submit clean-checkout pipeline commands, environment details, logs and output validation.
- [ ] Divya: rebase WoE/IV work, include the tracked transformer dependency, correct dataset paths and rerun fold-isolated validation.
- [ ] Nivesh: submit semantic/post-outcome feature audit, protocol reconciliation and provenance for the proposed prediction-file change.
- [ ] Sirisha: submit a focused reviewed PR with fresh SHAP execution and canonical holdout fairness evidence.
- [ ] Raj: submit dashboard sign-off against approved canonical outputs.
- [ ] Pranav: review all evidence file by file; integrate only verified, non-duplicative deliverables.
- [x] Merge the focused Day 26 documentation PR #57 and synchronize the team-lead branch to the merged main head.

See [Day 26 Project Lead Review and Integration Tracker](../reports/day26_project_lead_review_and_integration_tracker.md). The repository audit is complete; technical acceptance gates remain open until evidence is independently reproduced.


## Day 27 final review — 12 December 2026 (audited 13 December 2026)

### Repository and PR state
- `main`: `cf4b9862e17160e3e9099c7dcca5e90a93c6e59c`.
- `Pranavsangichetty`: fast-forwarded from `6f20b8915968fb025d36424af5a319100f4bccb3` (18 behind, 0 ahead) to the live `main` baseline before this documentation update.
- PR #61 is merged into `main`. PR #62 is merged into `Rishuraj` only. PR #63 (Sirisha) and PR #64 (Divya) remain open and unmerged.
- This is a GitHub evidence review only; it does not claim local pipeline execution, notebook reruns, clean dependency installation, SHAP computation or Tableau Desktop tests.

### Contributor status at final review
| Owner | Branch state relative to main | Day 27 evidence | Final status / remaining work |
|---|---:|---|---|
| Lav Kumar | `lav-kumar`: 0 ahead / 40 behind | Earlier cleaning and data-quality contributions remain merged; no new unique contributor commit or clean-checkout execution evidence is visible for the final handoff. | **Not complete:** reconcile branch, run the full tracked pipeline from a clean checkout, and submit environment, commands, logs, row counts, schemas and source-to-output checks. |
| Divya Akbari | `Divya-Akbari`: 12 ahead / 236 behind; PR #64 open | PR #64 adds notebooks 07–12, feature-list/report outputs. Notebook 12 reports 25 folds, 275 audited calls, 100 fit calls, zero test rows seen by fit and repeated-fold ROC-AUC 0.7669. | **Submitted, not accepted:** PR omits imported `src/woe_encoder.py` and references absent `data/german_credit_data.csv`; the tracked raw CSV is at repository root. Rebase, include dependency, correct path and rerun from a clean checkout. |
| Nivesh | `Nivesh243`: 1 ahead / 70 behind | Earlier baseline and leakage-aware final-evaluation contributions remain integrated. The sole unique branch commit is a GitHub Actions bot commit from 30 November; no new semantic audit or final-day PR is visible. | **Not complete:** submit feature-by-feature semantic/post-outcome leakage audit and document canonical 800/200 separately from 600/200/200 tuning. |
| Sirisha | `Sirisha`: 12 ahead / 27 behind; focused PR branch: 1 ahead / 0 behind; PR #63 open | PR #63 adds selected-holdout preparation, SHAP/fairness scripts and a report claiming exact match on six prediction fields plus 200-row SHAP/fairness checks. | **Partially complete, not accepted:** local reproduction used scikit-learn 1.9.1 while requirements pin 1.9.0. Verify exact-dependency clean run, inspect outputs and complete PR review. Fairness outputs are diagnostic, not certification. |
| Raj / Rishuraj | `Rishuraj`: 2 ahead / 1 behind; PR #62 merged into this branch | PR #61 is merged into `main`; PR #62 adds the canonical provenance audit to `Rishuraj`. Existing screenshot evidence supports selected filters and KPI comparisons. | **Not complete:** audit blocks final approval. Correct dataset-path metadata; verify Tableau sources/extracts and full refresh; test null handling, layout, standalone filters and resets; capture fresh screenshots; repackage/reopen workbook and provide final sign-off. |
| Pranav | `Pranavsangichetty` fast-forwarded to `main` before this update | Completed final branch/PR audit, owner-wise evidence review, Day 27 tracker, README and checklist updates. | **Day 27 team-lead work complete:** keep the shared branch curated and do not merge PR #63 or #64 until blockers are resolved. |

### Integration decisions
1. Keep PR #63 and PR #64 open for focused review; do not merge on the basis of saved notebook outputs or PR descriptions alone.
2. PR #62's report remains on `Rishuraj`; it was not merged into `main`.
3. Preserve the canonical 800/200 final evaluation and tracked holdout outputs. Keep 600/200/200 tuning results separate.
4. Keep the historical `good` / `bad` target caveat and educational-use limitation in all reporting.
5. Do not claim technical completion, production readiness, lending suitability or fairness certification.

**Day 27 conclusion:** The team-lead audit and documentation are complete. Contributor technical closure is not complete: Lav, Divya, Nivesh, Sirisha and Raj/Rishuraj have outstanding acceptance evidence listed above.

## Post-Day 27 update — 14 December 2026

### New merged evidence
- [x] PR #63 — Sirisha's canonical holdout SHAP/fairness scripts merged into `main`.
- [x] PR #64 — Divya's WoE/IV and fold-validation submission merged into `main`; merge does not close its reproducibility blockers.
- [x] PR #66 — Sirisha's fresh Day 25/26 SHAP/fairness report, regenerated outputs and execution logs merged into `main`.

### Updated owner acceptance
- [x] Sirisha: exact scikit-learn 1.9.0 environment rerun evidence and logs submitted; 200-row canonical holdout validation recorded as passing. Age/Sex subgroup results remain diagnostic only, not fairness certification.
- [ ] Divya: add or otherwise resolve the missing `src/woe_encoder.py` dependency, correct the dataset path, then reproduce notebooks 07–12 from a clean checkout.
- [ ] Nivesh: submit the feature-by-feature semantic/post-outcome leakage audit and explicitly reconcile canonical 800/200 final evaluation with the separate 600/200/200 tuning workflow. Latest recorded Nivesh-authored work is Day 11 / 26 November 2026; no later audit submission was found in the reviewed repository history.
- [ ] Lav: submit clean-checkout pipeline commands, environment, logs, row counts, schemas and source-to-output validation.
- [ ] Raj/Rishuraj: complete full Tableau refresh, null handling, layout, standalone filter/reset testing, fresh screenshots, packaged-workbook reopen/refresh and final sign-off.

**Release position:** PR #66 closes the previously recorded exact-dependency SHAP/fairness rerun evidence gap. It does not close Divya's reproducibility, Nivesh's semantic audit, Lav's clean-pipeline or Raj/Rishuraj's Tableau acceptance gates. The project remains not technically complete.

## 14 December 2026 — Nivesh semantic and protocol audit

- [x] Team-lead source review of all nine raw predictors, target and exported row index.
- [x] Review of derived account, payment, binning, grouping and target-informed WoE/IV features.
- [x] Identify the Job numeric/categorical inconsistency and missing-account semantic ambiguity.
- [x] Reconcile 800/200 and 600/200/200 split and threshold procedures.
- [x] Record that both workflows share the same deterministic 200-row first-stage holdout/test set when dataset version and row order match.
- [x] Preserve canonical holdout predictions and metrics; no source code or model outputs changed.
- [ ] Obtain authoritative source documentation for field capture times and the meaning of missing account values.
- [ ] Complete Divya's clean-checkout WoE/IV reproduction after the missing transformer and dataset-path issues are resolved.

**Nivesh review gate:** completed by the team lead as a repository/source audit on 14 December; not a contributor-authored submission and not a model rerun. Full findings: `reports/nivesh/day12-27_semantic_feature_and_protocol_audit.md`.
