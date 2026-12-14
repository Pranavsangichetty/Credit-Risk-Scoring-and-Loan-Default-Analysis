# Credit Risk Scoring and Loan Default Analysis

An exploratory data-analysis and machine-learning project using the German Credit dataset to study the supplied historical credit-risk label (`good` / `bad`).

> **Important:** The dataset target is a historical risk category, not a directly observed future default event with a defined prediction horizon. This educational project is not a validated future-default prediction system and must not be used to make real lending decisions.

## Project objective

Explore customer and credit attributes, understand their relationship with the supplied risk labels, prepare model-ready features, compare baseline classification models and communicate their limitations responsibly.

## Dataset

- File: `german_credit_data.csv`
- Records: 1,000
- Analytical fields: Age, Sex, Job, Housing, Saving accounts, Checking account, Credit amount, Duration, Purpose and Risk
- Target: `Risk` (`good` / `bad`)
- Baseline encoding: `good = 0`, `bad = 1`
- Missing values occur in Saving accounts and Checking account.
- The exported first column is a row index and should not be used as a predictive feature.

## Workflow

1. Data understanding and quality checks
2. Data cleaning and preprocessing
3. Exploratory and statistical analysis
4. Feature engineering, including WoE/IV analysis
5. Logistic Regression and Random Forest baseline modelling
6. Stratified validation and model comparison
7. Explainability, fairness diagnostics and dashboard/reporting

See [Project Architecture](docs/PROJECT_ARCHITECTURE.md) for the workflow and module boundaries.

## Repository workflow and integration policy

- `main` is the consolidated, shared project workspace. It should contain canonical, reviewed deliverables only.
- `Pranavsangichetty` is the team-lead branch for coordination records, worklogs and integration documentation.
- `lav-kumar`, `Divya-Akbari`, `Nivesh243`, `Sirisha` and the confirmed Raj branch are contributor development branches.
- We do **not** merge every file from every contributor branch automatically. Review the file-level diff and integrate only relevant, non-duplicative, sufficiently verified deliverables through focused pull requests.
- Keep drafts, temporary experiments, duplicate files, personal worklogs and unverified generated metrics on their source branch until they are ready.

Read the [Project Integration Checklist](docs/PROJECT_INTEGRATION_CHECKLIST.md) before submitting or reviewing a pull request.

## Current shared deliverables

- Divya's statistical-analysis and feature-engineering notebooks and PDF summaries are integrated through PR #9.
- Nivesh's baseline training/validation scripts and supporting ML documentation are integrated through PR #10.
- Nivesh's leakage-aware Days 6–11 final evaluation, development-only threshold/model selection, holdout metrics and reproducibility evidence are integrated through PR #37.
- Day 6 project-lead coordination and integration status are recorded through PR #11.
- Day 8 selected ML execution outputs, metrics, threshold/subgroup summaries and report builder are integrated through PR #22.
- Lav's data-quality validation report is integrated through PR #25.
- Day 11 baseline validation and selected feature-engineering/WoE outputs are integrated through PR #39.
- Day 12 explainability/fairness status is recorded through PR #40.
- Day 13 Random Forest hyperparameter tuning and its reproducible search artifacts are integrated through PR #41; the validation and reserved test partitions remain separate follow-up steps.
- Day 9 WoE/IV tables and feature-importance notebook updates are integrated through PR #26.
- Training and validation code is available under `src/`; dependencies are in `requirements.txt`.

## Project progress and team coordination

- [Day 1–Day 4 Project Lead Tracker](reports/day1-day4_project_lead_tracker.md)
- [Day 5 Project Lead Tracker](reports/day5_project_lead_tracker.md)
- [Day 6 Project Lead Tracker](reports/day6_project_lead_tracker.md)
- [Day 8 Project Lead Tracker](reports/day8_project_lead_tracker.md)
- [Day 9 Project Lead Tracker](reports/day9_project_lead_tracker.md)
- [Day 10–11 Final Integration Tracker](reports/day10_day11_final_integration_tracker.md)
- [Day 12–13 Project Lead Tracker](reports/day12_day13_project_lead_tracker.md)
- [Day 15 Project Lead Review and Integration Tracker](reports/day15_project_lead_tracker.md)
- [Day 16 Project Lead Review and Integration Tracker](reports/day16_project_lead_tracker.md)
- [Day 17–18 Project Lead Review and Integration Tracker](reports/day17_day18_project_lead_tracker.md)
- [Day 19–20 Project Lead Review and Integration Tracker](reports/day19_day20_project_lead_tracker.md)
- [Day 23 Project Lead Review and Integration Tracker](reports/day23_project_lead_review_and_integration_tracker.md)
- [Day 24 Project Lead Review and Integration Tracker](reports/day24_project_lead_review_and_integration_tracker.md)
- [Day 25 Project Lead Review and Integration Tracker](reports/day25_project_lead_review_and_integration_tracker.md)
- [Day 26 Project Lead Review and Integration Tracker](reports/day26_project_lead_review_and_integration_tracker.md)
- [Day 27 Final Project Lead Review and Integration Tracker](reports/day27_final_project_lead_review_and_integration_tracker.md)
- [Nivesh's Days 6–11 Final ML Evaluation](reports/nivesh/Nivesh_Days6-11_Final_Model_Evaluation.md)
- [Nivesh Day 10 Reproducibility Review](reports/nivesh/day10_reproducibility_repeat_validation.md)
- [Nivesh Day 11 Final Evaluation Sign-off](reports/nivesh/day11_final_model_evaluation.md)
- [Team Lead Worklog](docs/TEAM_LEAD_WORKLOG.md)

## Evaluation principles

Report bad-risk class precision, recall and F1, ROC-AUC, PR-AUC and balanced accuracy. Use stratified splitting and keep imputation/encoding inside the model pipeline and cross-validation folds to reduce leakage. The dataset is small, so treat results as exploratory and do not rely on accuracy alone.

Do not publish performance values until the scripts have been executed and the generated outputs inspected. Any analysis involving Age and Sex requires careful fairness, legal and governance review.

## Team responsibilities

| Member | Focus |
|---|---|
| Pranav Kumar | Team lead, coordination, repository review and integration |
| Lav Kumar | Data engineering and EDA |
| Divya | Statistical analysis and feature engineering |
| Nivesh | Machine-learning model development |
| Sirisha | Explainability and documentation |
| Raj | BI and dashboard |

## Responsible-use note

This repository is for educational analysis. It must not be used as the basis for actual credit approval or denial.

## Day 8 update — 23 November 2026

- Lav's cleaning pipeline quality checks are integrated through PR #21.
- Raj's Tableau dashboard and insight summary are integrated through PR #19.
- Sirisha's curated feature dictionary and SHAP methodology documentation are integrated through PR #18; actual SHAP/fairness outputs remain pending.
- Nivesh's executed hold-out and stratified 5-fold model results, supporting CSVs and generated report are integrated through PR #22.
- See [Day 8 Project Lead Tracker](reports/day8_project_lead_tracker.md) and [Nivesh's executed ML results](reports/nivesh/day5_ml_execution_results.md).

## Day 9 update — 24 November 2026

- Fast-forwarded the team-lead branch to the current main baseline before preparing Day 9 documentation.
- Lav's data-quality validation report is integrated through PR #25.
- Divya's updated WoE/IV and important-feature notebooks and processed tables are integrated through PR #26.
- The feature summary notebook reports a 0.774 ROC-AUC for its repeated stratified 5-fold feature analysis; this is separate from the Logistic Regression/Random Forest benchmark outputs and should be treated as exploratory pending leakage review.
- Actual SHAP plots/fairness analysis, final Day 9 model-validation sign-off and dashboard review remain open pending evidence.
- See [Day 9 Project Lead Tracker](reports/day9_project_lead_tracker.md).


## Day 10–11 update — 25–26 November 2026

- Lav's Day 10 feature-engineering/data-output validation report is integrated through PR #29. It verifies row counts, target consistency and WoE output completeness, while explicitly noting that model metrics and all WoE/IV calculations were not independently recomputed.
- The reported 0.774 ROC-AUC from the feature-analysis notebook remains preliminary because feature transformations and selection were performed before cross-validation; fold-isolated evaluation is still required.
- Sirisha's PR #28 contributes SHAP plots/feature-importance outputs and Age/Sex subgroup diagnostics. The subgroup figures use all 1,000 records and are descriptive, not independent holdout fairness evidence. Reproducible analysis scripts are not included because the required saved Random Forest artifact is not present in the shared repository. See the Day 4 explainability report for scope and limitations.
- Final model-validation/leakage sign-off, reproducible SHAP/fairness evidence and dashboard consistency review remain pending. The project is not marked technically complete until those items are verified.
- See [Day 10–11 Final Integration Tracker](reports/day10_day11_final_integration_tracker.md).


## Day 12–13 update — 27–28 November 2026

- Audited the team-lead branch against `main`; both were synchronized at the start of the review (0 ahead / 0 behind).
- Added the Day 12–13 project-lead tracker covering owner-wise evidence, review gates and final integration responsibilities.
- Nivesh's original PR #32 was closed as superseded because its branch had diverged substantially from current main; the reviewed, non-duplicative Day 6–11 deliverables were integrated through curated PR #37.
- The final evaluation uses a stratified 80/20 split, development-only 5-fold CV, OOF threshold selection and model selection by development CV PR-AUC. Dataset checksum, environment, seed and split counts are recorded.
- Random Forest was selected by development CV PR-AUC (0.5665 versus 0.5551 for Logistic Regression); its fixed holdout ROC-AUC is 0.7855 and PR-AUC is 0.6475. See the linked final evaluation report and JSON/CSV evidence.
- The previous canonical outputs/holdout_predictions.csv remains unchanged; final evaluation predictions are stored separately. Semantic/post-outcome feature review, reproducible SHAP, independent fairness review and dashboard sign-off remain pending.
- See [Day 12–13 Project Lead Tracker](reports/day12_day13_project_lead_tracker.md).


## Day 13 update — 29 November 2026

- PR #39 added the Day 11 baseline validation review and selected feature-engineering/WoE outputs.
- PR #40 added the Day 12 explainability and fairness status record.
- PR #41 integrated Random Forest hyperparameter tuning using 600 training rows, 200 validation rows and 200 reserved final-test rows. The best 5-fold CV average precision was 0.6140; the 0.2610 training-to-CV gap indicates possible overfitting.
- The validation partition was reserved for Day 14 and the final-test partition remains untouched. These results use a different split protocol from Nivesh's 800/200 final evaluation and must be reported separately.

## Day 15 update — 30 November 2026

- Fast-forwarded `Pranavsangichetty` to the latest `main` baseline at `2706336ed27733faf31ee184952041dc95d5b7ac`; the branch had no unique commits ahead.
- Reviewed open PR #42. Changes were requested because the SHAP scripts require model artifacts absent from `main`, while the fairness script uses the legacy holdout file rather than the canonical leakage-aware final holdout predictions.
- Added the Day 15 tracker with owner-wise pending evidence and release guardrails. The documentation update is being proposed through a focused PR.
- Remaining sign-offs include fold-isolated WoE/IV and semantic feature review, reproducible SHAP, valid holdout fairness diagnostics, Day 14 validation, dashboard consistency and final test protocol reconciliation.
- The project remains educational and is not a validated future-default prediction system or a real lending decision tool.


## Day 16 update — 1 December 2026

- Fast-forwarded `Pranavsangichetty` to the current `main` baseline after PR #42 was merged.
- PR #42 is part of main history, but a post-merge audit found that the SHAP scripts still depend on untracked model artifacts and the fairness script still reads the legacy holdout predictions file. The added subgroup tables are not yet verified as outputs from the canonical leakage-aware holdout workflow.
- The Day 16 tracker records the exact outstanding owner-wise evidence and release guardrails. Merge status is not treated as proof of reproducibility or technical sign-off.
- Fold-isolated WoE/IV, semantic feature review, protocol reconciliation, reproducible SHAP, corrected holdout fairness diagnostics and dashboard consistency sign-off remain open.
- See [Day 16 Project Lead Review and Integration Tracker](reports/day16_project_lead_tracker.md).


## Day 17–18 update — 2–3 December 2026

- Fast-forwarded the team-lead branch to the latest `main` baseline after PR #47 was merged.
- Audited PR #47's changed files and the merged SHAP/fairness scripts. The PR updates SHAP images and report wording but does not repair the missing model-artifact dependencies or the fairness script's legacy input schema.
- The fairness script still reads `outputs/holdout_predictions.csv` and expects column names that do not match `outputs/final_holdout_predictions.csv`. Its outputs are not accepted as verified canonical holdout fairness evidence.
- Added the Day 17–18 project-lead tracker with the exact findings, owner-wise evidence gates and acceptance checks.
- Fold-isolated WoE/IV, semantic feature review, protocol reconciliation, reproducible SHAP, corrected holdout fairness, Day 14 validation and dashboard sign-off remain open.
- See [Day 17–18 Project Lead Review and Integration Tracker](reports/day17_day18_project_lead_tracker.md).


## Day 19–20 update — 4–5 December 2026

- Fast-forwarded the team-lead branch to the latest main baseline.
- Reviewed PR #52: five dashboard extracts match their stated source CSVs exactly, but the PR's cleaning script and README reference `data/german_credit_data.csv`, which is absent from the repository tree; the tracked raw dataset remains at the root. Requested changes and a clean-checkout rerun.
- Reviewed PR #50: the branch is substantially divergent and proposes a competing 200-row single-model final-holdout file and a large rewrite of the accepted training workflow. Requested a rebase and focused changes using the canonical main outputs.
- PR #48, #49 and #51 are merged. PR #50 and #52 remain open with requested changes.
- Dashboard sign-off, fold-isolated WoE/IV, semantic feature review and final reproducibility checks remain pending.
- See [Day 19–20 Project Lead Review and Integration Tracker](reports/day19_day20_project_lead_tracker.md).

## Environment Setup

Python 3.13.9 was used for the latest reproducibility checks. The project uses an isolated virtual environment.

Create and activate the environment (macOS/Linux):

    python3 -m venv .venv
    source .venv/bin/activate

Upgrade pip and install dependencies:

    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt

Verify installed dependencies:

    python -m pip check

The requirements file pins scikit-learn to 1.9.0 to match the version used to serialize the tuned Random Forest model. Activate the virtual environment before running project scripts.

## Dataset Location

Raw dataset: german_credit_data.csv

Do not commit the raw dataset to the repository.

## Reproducing the Pipeline

Run commands from the repository root.

1. Clean the dataset:

    python src/clean_data.py

2. Generate EDA outputs:

    python src/eda.py

3. Reproduce tuned-model validation:

    python src/evaluate_tuned_model.py --data german_credit_data.csv --model outputs/day13_tuning/tuned_random_forest.joblib --output outputs/day19_repro_check

The evaluation uses 600 training records, 200 validation records and 200 reserved test records. The reserved test partition is not evaluated.

## Model and Explainability Outputs

- Day 13: outputs/day13_tuning/ — tuned Random Forest model and search results.
- Day 14: outputs/day14_validation/ — validation predictions and evaluation metrics.
- Day 15: outputs/day15_model_freeze/ — frozen model configuration.
- Day 16: outputs/day16_shap/ — global SHAP explanations.
- Day 17: outputs/day17_shap/ — individual SHAP explanations.

## Dashboard Data Handoff

The [canonical workbook](dashboard/credit_risk_dashboard_canonical.twbx) is the current BI deliverable proposed for review. It uses the canonical 800/200 final evaluation, not the Day 14 tuning validation. The original workbook is historical. See [BI insights](reports/raj_bi_dashboard_insights.md), [QA checklist](reports/raj_dashboard_testing_checklist.md), [conditional sign-off](reports/raj_dashboard_final_signoff.md) and [screenshot evidence](dashboard/evidence/Raj_dashboard_screenshot_evidence.zip). The separate Day 18 tuning extracts remain documented in [outputs/dashboard/README.md](outputs/dashboard/README.md).

## Day 19 Reproducibility Results

The reproduced validation predictions, threshold metrics and confusion matrices matched the original Day 14 CSV files exactly.

The cleaning and EDA scripts were also rerun successfully. These checks establish reproducibility in the current environment, not independent external validation or production approval.

## Day 23 update — 8 December 2026

- Confirmed Lav's PR #55 merged into `main` at `560b0797119a3cba19248f652827d1b00411c2be`; the README/requirements conflicts were reconciled and five dashboard extracts matched their declared source files exactly.
- Audited the team-lead branch: it had no unique commits ahead and was 11 commits behind `main` before this update.
- Reviewed open Sirisha PR #54. It remains conflicted and proposes an alternative final-holdout output/schema plus a substantially rewritten training workflow. It is not accepted pending rebase, canonical 800/200 protocol reconciliation, row-level provenance and reproducible SHAP/fairness evidence.
- Added the [Day 23 Project Lead Review and Integration Tracker](reports/day23_project_lead_review_and_integration_tracker.md) with owner-wise tasks, acceptance evidence and release guardrails.
- Fold-isolated WoE/IV, semantic feature review, PR #54 corrections, dashboard sign-off and independent clean-checkout evidence remain pending. This coordination update does not claim those technical gates are complete.


## Day 24 update — 9 December 2026

- Confirmed `main` and `Pranavsangichetty` were synchronized at the Day 23 baseline and audited all contributor branch heads and open PRs before making changes.
- Recorded that no PRs are currently open and PR #54 is closed unmerged.
- Reviewed Divya's saved WoE/fold-validation notebook outputs (14/14 checks reported passed) but found its required `src/woe_encoder.py` missing from both main and the contributor branch, plus a data-path mismatch. Clean reproduction remains pending.
- Compared Nivesh's unique final-holdout CSV change with main. Only floating-point probability representations differ; row indices, labels and binary predictions are unchanged. The canonical main output was preserved.
- Recorded Sirisha's Day 22 fresh-SHAP environment blocker and retained the requirement for canonical holdout provenance and fresh reproduction.
- Added the [Day 24 Project Lead Review and Integration Tracker](reports/day24_project_lead_review_and_integration_tracker.md). Clean-checkout pipeline evidence and owner sign-offs remain pending.


## Day 25 update — 10 December 2026

- Confirmed `main` and `Pranavsangichetty` were synchronized at the start of the review and refreshed contributor branch comparisons.
- Confirmed there were no open pull requests. No new contributor-authored commits were visible after the activity recorded in the Day 24 review.
- Reconfirmed the outstanding evidence gates: clean-checkout data pipeline execution, reproducible fold-isolated WoE/IV, semantic/post-outcome feature audit, fresh SHAP and canonical holdout fairness reproduction, and dashboard sign-off.
- Added the [Day 25 Project Lead Review and Integration Tracker](reports/day25_project_lead_review_and_integration_tracker.md) with owner-wise tasks and acceptance evidence.
- This is a coordination and repository-review update; it does not claim that technical gates have passed or that new model metrics were generated.


## Day 26 update — 11 December 2026

- Audited the live repository permissions, branch heads and pull-request state. `main` and `Pranavsangichetty` were synchronized at the start of the review.
- Refreshed all contributor branch comparisons. Divya has 11 commits ahead and 209 behind; Nivesh has one unique prediction-file change and is 43 behind; Sirisha has 12 commits ahead and is aligned with main but PR #56 is closed unmerged; Lav and Rishuraj have no unique commits ahead.
- Preserved canonical main model outputs. No contributor branch was merged wholesale.
- Added the [Day 26 Project Lead Review and Integration Tracker](reports/day26_project_lead_review_and_integration_tracker.md).
- Clean-checkout execution, fold-isolated WoE/IV reproduction, semantic feature audit, fresh SHAP/fairness reproduction and dashboard sign-off remain pending. This review did not execute those workflows or generate new model metrics.

## Raj dashboard review update — 11 December 2026

122 numerical checks passed; screenshot-based filter checks passed. Final approval remains pending full Tableau runtime QA (refresh, null handling, layout and standalone filters). No production approval is implied.


## Day 27 final review — 12 December 2026 (audited 13 December 2026)

- Completed the final team-lead repository audit, owner-wise evidence review and integration decisions. See the [Day 27 Final Project Lead Review and Integration Tracker](reports/day27_final_project_lead_review_and_integration_tracker.md).
- Fast-forwarded `Pranavsangichetty` to the current `main` baseline before preparing the Day 27 documentation.
- PR #61 is merged into `main`. PR #62 is merged into `Rishuraj` only; its dashboard audit report is not part of `main`.
- Divya's PR #64 and Sirisha's PR #63 remain open and unmerged pending reproducibility and review requirements.
- The project is **not technically complete**: clean-checkout pipeline evidence, fold-isolated WoE/IV reproducibility, semantic feature audit, exact-environment SHAP/fairness verification and final Tableau QA remain open.

## 14 December 2026 — SHAP and fairness verification update

- Sirisha's [PR #66](https://github.com/Pranavsangichetty/Credit-Risk-Scoring-and-Loan-Default-Analysis/pull/66) is merged. It adds fresh Day 25/26 SHAP and fairness verification evidence using the exact scikit-learn 1.9.0 project pin, with execution logs and regenerated outputs under `reports/final_verification_2026-12-13/`.
- The report records successful SHAP execution on 200 canonical holdout rows with 26 transformed features and fairness validation on the same 200-row holdout using Random Forest at threshold 0.45. Subgroup results are descriptive diagnostics only, not fairness certification.
- PR #63 (Sirisha) and PR #64 (Divya) are also merged. Divya's clean reproduction remains pending because `src/woe_encoder.py` and the corrected dataset path are still required.
- Nivesh's last recorded contributor-authored work was Day 11 (26 November 2026), covering the final ML evaluation. His later semantic/post-outcome feature audit remains outstanding in the reviewed repository history.
- Remaining acceptance work: Lav clean-checkout data pipeline; Divya clean notebook reproduction; Nivesh semantic feature audit and evaluation-protocol reconciliation; Raj/Rishuraj full Tableau runtime QA and sign-off.

See the [Day 27 tracker and 14 December addendum](reports/day27_final_project_lead_review_and_integration_tracker.md) for the evidence-based status update. The project is not yet technically complete.

## 14 December 2026 — Nivesh audit completed by team lead

- Completed the outstanding semantic/post-outcome feature review and evaluation-protocol reconciliation assigned from 27 November onward. The audit is documented in [Nivesh's Day 12–27 Semantic Feature and Evaluation-Protocol Audit](reports/nivesh/day12-27_semantic_feature_and_protocol_audit.md).
- The review found no explicit post-outcome field in the nine raw predictors, but source timestamps are unavailable, so application-time availability is not certified. It flags the Job encoding inconsistency and ambiguous missing-account semantics.
- Both evaluation workflows use the same deterministic first-stage 80/20 split (seed 42) on the same dataset and row order. Their 200-row holdout/test set is therefore shared; it is not a second independently untouched test set.
- No model code, canonical holdout predictions or metrics were changed. This is a repository/source audit, not a model rerun.
