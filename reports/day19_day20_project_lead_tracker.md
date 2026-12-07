# Day 19–20 Project Lead Review and Integration Tracker

**Project:** Credit Risk Scoring and Loan Default Analysis  
**Team lead:** Pranav Sangichetty  
**Review dates:** 4–5 December 2026  
**Team-lead branch:** `Pranavsangichetty`  
**Shared branch:** `main`

## 1. Objectives

- Day 19: review new contributor submissions, verify reproducibility claims and dashboard handoff against the canonical repository.
- Day 20: complete the integration audit, record decisions and blockers, refresh the team-lead documentation, and define the remaining evidence required before project sign-off.

This tracker distinguishes files that are merged, outputs that match their source files, claims that still need a clean-checkout rerun, and work that remains under review.

## 2. Live repository and branch audit

At the start of this review:
- `main` was at `93f25a0261e1388b6747503b86d23114438c36d7`.
- `Pranavsangichetty` was at `967b5a396141eb567939defc15adf9d18d2e3c13`.
- The team-lead branch had no unique commits ahead and was five commits behind main.
- Fast-forwarded `Pranavsangichetty` to the latest `main` without force.

Recent integration state:
- PR #48: Day 17–18 team-lead documentation — merged.
- PR #49: Day 14 validation and Day 15 model freeze — merged.
- PR #51: Day 16–17 global and individual SHAP analysis — merged.
- PR #50: Sirisha's independent-holdout SHAP/fairness submission — open; changes requested.
- PR #52: Lav's dashboard handoff and Day 19 reproducibility submission — open; changes requested.

## 3. Day 19 review — PR #52 (Lav)

### Accepted observations from review
- The PR supplies a dashboard data package with documented source mappings.
- Compared these five dashboard extracts with their stated source files on the contributor branch; all five matched exactly:
  - `outputs/dashboard/validation_predictions.csv` ↔ `outputs/day14_validation/validation_predictions.csv`
  - `outputs/dashboard/model_performance.csv` ↔ `outputs/day14_validation/threshold_metrics.csv`
  - `outputs/dashboard/confusion_matrices.csv` ↔ `outputs/day14_validation/confusion_matrices.csv`
  - `outputs/dashboard/global_shap_importance.csv` ↔ `outputs/day16_shap/global_shap_importance.csv`
  - `outputs/dashboard/individual_explanations.csv` ↔ `outputs/day17_shap/individual_explanation_summary.csv`
- The dashboard README labels the 200-row Day 14 partition as validation data and records that the reserved test partition was not used.
- The reported threshold 0.55 and associated metrics are validation-set results, not final-test or production performance.

### Blocking issue
The repository tree contains the tracked raw dataset at the root as `german_credit_data.csv`. The PR branch does not contain `data/german_credit_data.csv`, but:
- `src/clean_data.py` was changed to read `data/german_credit_data.csv`.
- The README's Day 19 evaluation command passes `data/german_credit_data.csv`.

Those commands will fail from a clean checkout because the documented input path does not exist. The README also says not to commit the raw dataset while the current repository tracks it at the root.

**Decision:** request changes on PR #52. Keep the dashboard extract work as a useful candidate, but do not accept the Day 19 clean-checkout reproducibility claim until the dataset path/policy is made consistent and the commands are rerun successfully. No duplicate raw dataset should be added.

## 4. Day 20 review — PR #50 (Sirisha)

The PR contains potentially useful independent-holdout SHAP and fairness work, including row-index and label validation. However, it is not safe to merge as submitted.

Findings:
1. The PR is based on an old commit and is substantially divergent from current main: the comparison shows five commits ahead and 63 behind.
2. It introduces a competing 200-row, single-Random-Forest version of `outputs/final_holdout_predictions.csv`. Current main's canonical file contains the existing 800/200 final-evaluation output for both candidate models and has a different schema.
3. It rewrites `src/train_baseline.py` extensively and introduces a second training/evaluation workflow.
4. Its holdout SHAP/fairness scripts and artifacts are tied to the alternative schema/model outputs. Merging the whole PR would risk replacing accepted evaluation outputs and confusing the two evaluation protocols.

**Decision:** request changes on PR #50. Ask for a rebase onto current main and a focused contribution that consumes the existing canonical outputs without replacing the final-holdout file or rewriting the accepted training workflow.

## 5. Explainability progress

- PR #51 is merged and adds global and individual SHAP scripts and outputs for the Day 13 tuned Random Forest validation workflow. Its model artifact, `outputs/day13_tuning/tuned_random_forest.joblib`, is tracked through the Day 13 tuning integration.
- This is separate from Sirisha's proposed independent 800/200 holdout SHAP workflow in PR #50.
- PR #50's independent-holdout analysis is not accepted yet because it uses a competing output schema and divergent training workflow.
- Fairness diagnostics remain under review. Do not describe subgroup differences as fairness certification.

## 6. Day 19–20 team-lead work

- [x] Audit live main and team-lead branch heads.
- [x] Fast-forward `Pranavsangichetty` to current main without force.
- [x] Verify PR #48, #49 and #51 merge status.
- [x] Inspect PR #52 file list, dashboard source mappings, dataset paths and evaluation command.
- [x] Compare five dashboard extracts with their stated source files; all five are exact matches.
- [x] Submit a changes-requested review on PR #52 for the missing dataset path and inconsistent raw-data policy.
- [x] Inspect PR #50 branch divergence, canonical holdout schema and training-script changes.
- [x] Submit a changes-requested review on PR #50; require rebase and a focused, schema-compatible contribution.
- [x] Prepare this Day 19–20 tracker and update README, integration checklist and team-lead worklog.
- [ ] Re-review PR #50 and #52 after the requested corrections are pushed.
- [ ] Complete final owner-wise evidence review and decide which focused changes are ready for main.

## 7. Current owner-wise status

| Owner | Current evidence / required next step | Status |
|---|---|---|
| Lav | Dashboard extracts submitted; five source comparisons match. Fix the raw dataset path/policy and rerun Day 19 commands from a clean checkout. | Changes requested on PR #52 |
| Sirisha | Independent-holdout SHAP/fairness package submitted. Rebase and consume canonical main outputs without replacing the 800/200 output schema or training workflow. | Changes requested on PR #50 |
| Divya | Fold-isolated WoE/IV and feature-selection evidence still needs review. Transformations and feature selection must be fitted within training folds. | Pending |
| Nivesh | Semantic/post-outcome feature review and explicit protocol reconciliation still need evidence. | Pending |
| Raj | Review dashboard values and sign off against approved canonical outputs; the data package alone is not dashboard sign-off. | Pending |
| Pranav | Review corrected PRs, curate integration and verify final release gates. | In progress |

## 8. Evaluation and governance guardrails

- Keep the 800/200 final-evaluation workflow separate from the Day 13 600/200/200 tuning/validation/test workflow. Never combine their metrics or overwrite their output files.
- Keep the final test partition untouched. Do not use it for tuning, feature selection, threshold selection or model selection.
- Fit imputation, scaling, encoding, WoE/binning and feature selection inside training folds where applicable.
- Model and threshold selection must use development data only.
- Verify row-index uniqueness, one-to-one joins, actual-label alignment and probability/model/threshold provenance for holdout explainability and fairness.
- Subgroup metrics are diagnostics, not fairness certification. Report subgroup sizes and uncertainty limitations.
- A report statement is not proof of execution. Reproducibility requires a clean-checkout run with existing tracked inputs, compatible dependencies and verified outputs.
- The dataset target is a historical `good` / `bad` label, not a defined future-default event. This is an educational project, not a real lending decision system.

## 9. Day 19–20 integration decision

The team-lead branch has been synchronized to the latest main baseline and now contains the Day 19–20 coordination record. PR #50 and PR #52 remain open with requested changes. No unverified contributor workflow or competing holdout output was merged. The project is not marked complete while the listed technical and dashboard sign-offs remain outstanding.
