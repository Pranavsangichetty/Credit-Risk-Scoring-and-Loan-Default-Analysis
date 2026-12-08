# Day 17–18 Project Lead Review and Integration Tracker

**Project:** Credit Risk Scoring and Loan Default Analysis  
**Team lead:** Pranav Sangichetty  
**Review dates:** 2–3 December 2026  
**Team-lead branch:** `Pranavsangichetty`  
**Shared branch:** `main`

## 1. Objectives

- Day 17: audit the latest shared changes, synchronize the team-lead branch, verify the claims in the latest explainability submission, and refresh the release-gate register.
- Day 18: prepare a clear evidence-based handoff for contributor follow-ups, define acceptance checks, and keep the shared project stable while reviews are pending.

This tracker records repository review and coordination work. It does not mark contributor tasks complete without the corresponding evidence.

## 2. Live repository and branch audit

- At the start of this review, `main` was at `e1505e6296b7b7f55d9b3cc7b62c94162452d592`.
- `Pranavsangichetty` was at `57770e74d538390da25a40914ad179b0c8c2ad2d`, with no unique commits ahead and two commits behind `main`.
- Fast-forwarded `Pranavsangichetty` to `main` without force. No existing branch history was overwritten.
- There were no open pull requests at the time of the audit.
- PR #47, “Complete explainability reproducibility review”, was merged into `main` on 1 December 2026.

## 3. PR #47 post-merge verification

The PR #47 file diff contains two updated SHAP image outputs and an update to `reports/day4_explainability_fairness.md`. It does not modify the SHAP source scripts, the fairness source script, the model-building pipeline, or add the model artifacts required by the SHAP scripts.

The following reproducibility issues remain:

1. `src/shap_analysis.py` loads `outputs/random_forest.joblib`. That model artifact is not present in the tracked repository tree and the script does not train or reconstruct it.
2. `src/shap_logistic_regression.py` loads `outputs/logistic_regression.joblib`. That model artifact is also absent and is not reconstructed by the script.
3. `src/fairness_holdout_analysis.py` reads `outputs/holdout_predictions.csv`, not the canonical `outputs/final_holdout_predictions.csv`.
4. The fairness script expects columns named `actual_risk_bad_1`, `predicted_risk_bad_1`, and `predicted_probability_bad`. The canonical final-holdout file instead exposes `actual_bad_1`, `predicted_bad_at_selected_threshold`, and `probability_bad`, alongside `row_index` and `model`.
5. The fairness script therefore cannot currently be treated as a verified analysis of the canonical final holdout predictions. It needs explicit row-index uniqueness, join completeness, model selection and threshold provenance checks before its outputs can be accepted.

**Decision:** retain PR #47 in main history, but do not mark reproducible SHAP or canonical holdout fairness as technically complete. The updated report wording is stronger than the source-code evidence currently supports and should be corrected when the scripts are repaired and rerun.

## 4. Day 17 team-lead work

- [x] Inspect current `main` and team-lead branch heads.
- [x] Fast-forward `Pranavsangichetty` to the latest `main` baseline without force.
- [x] Inspect PR #47 metadata and complete changed-file list.
- [x] Inspect the merged SHAP and fairness scripts and compare the fairness input schema with the canonical holdout CSV schema.
- [x] Record the reproducibility gaps and distinguish merged status from technical acceptance.
- [x] Prepare this Day 17–18 tracker and refresh README/checklist/worklog on the team-lead branch.
- [ ] Receive and review contributor evidence for the outstanding release gates.

## 5. Day 18 team-lead work and acceptance checks

- [ ] Check contributor branches and new PRs for evidence, not just status messages.
- [ ] Divya: accept fold-isolated WoE/IV and feature-selection work only when transformations and selection are fitted within training folds and the evaluation procedure is reproducible.
- [ ] Nivesh: accept the semantic/post-outcome feature review and protocol reconciliation only when every feature is justified and the 800/200 final evaluation remains distinct from the 600/200/200 tuning protocol.
- [ ] Sirisha: accept SHAP only when a clean checkout can build/load the exact evaluated model and reproduce the outputs; accept fairness only when it uses the canonical final-holdout schema, verifies row alignment and documents model/threshold provenance.
- [ ] Raj: accept dashboard sign-off only after its source extracts and displayed metrics are reconciled with the approved model outputs and the distinct evaluation protocols are not mixed.
- [ ] Lav: accept data handoff only with source-to-processed row counts, target consistency, missing-value handling and reproducible validation evidence.
- [ ] Keep PRs open for team-lead review; do not merge unreviewed contributor branches or PRs while the team lead is unavailable.

## 6. Release gates — still open

| Owner | Required evidence | Status |
|---|---|---|
| Lav | Day 14 validation and final data/feature handoff evidence | Pending |
| Divya | Fold-isolated WoE/IV and feature-selection validation | Pending |
| Nivesh | Semantic/post-outcome feature review and separate protocol documentation | Pending |
| Sirisha | Reproducible SHAP and corrected canonical holdout fairness analysis | Pending; PR #47 does not resolve source-script issues |
| Raj | Dashboard consistency sign-off against approved canonical outputs | Pending |
| Pranav | Review evidence, curate PRs and confirm release readiness | In progress |

## 7. Evaluation and governance guardrails

- Keep Nivesh's 800/200 final evaluation separate from the Day 13 600/200/200 tuning protocol. Do not combine their metrics.
- Keep the final holdout reserved. Do not use it for tuning, feature selection, threshold selection or model selection.
- Fit imputation, scaling, encoding, WoE/binning and feature selection within training folds where applicable.
- Select models and thresholds using development data only.
- Treat Age/Sex subgroup metrics as diagnostics, not fairness certification. Interpret small subgroup counts cautiously.
- Do not claim reproducibility unless a clean checkout can execute the scripts with tracked inputs, model artifacts and compatible dependencies.
- The dataset target is a historical `good` / `bad` label, not a defined future-default event. This remains an educational project and must not be used for actual credit decisions.

## 8. Day 17–18 integration decision

The team-lead branch has been synchronized to the latest main baseline and contains the Day 17–18 coordination record. A focused documentation PR is prepared for `main`. No technical release gate is marked complete solely because a contributor PR was merged.