# Nivesh — Day 12–27 Semantic Feature and Evaluation-Protocol Audit

**Audit date:** 14 December 2026  
**Review window:** 27 November–14 December 2026  
**Assigned owner:** Nivesh — Machine Learning / Model Development  
**Prepared by:** Team lead, from the tracked repository evidence  
**Scope:** Complete the outstanding semantic/post-outcome feature review, reconcile the 800/200 and 600/200/200 workflows, and review the later holdout-prediction-file change.

## 1. Executive conclusion

The tracked raw dataset contains nine candidate predictors: Age, Sex, Job, Housing, Saving accounts, Checking account, Credit amount, Duration and Purpose. The repository does not identify an explicit post-outcome event field among these predictors. The target, Risk, is correctly treated as the label and must never enter the predictor matrix; the exported Unnamed index is an identifier and must also remain excluded.

This is a **source-level semantic review, not proof of feature availability at a real decision timestamp**. The repository does not provide field-level capture timestamps or a complete source data dictionary establishing when every value was recorded. The nine predictors are plausible application-time attributes, but Credit amount, Duration, account-status fields and their missing-value meanings require confirmation against the original dataset documentation before anyone claims that all were available before a credit decision.

Two implementation/documentation issues require attention in future model review:

1. Job is described as categorical in the Day 2 documentation and as an integer-coded category in the Day 6 inventory, but the canonical final-evaluation script automatically treats numeric columns as continuous and therefore scales Job as a numeric variable. This is not post-outcome leakage, but it is a semantic encoding assumption that should be tested using development-only validation.
2. The derived-feature documentation maps missing Checking account values to “no account”, while other documentation describes missing values as missing/unknown. Unless the source dictionary explicitly confirms that a blank means no account, “Unknown / not recorded” is the defensible interpretation. The canonical raw-feature pipeline already uses an explicit Unknown category.

The two evaluation workflows are distinct, but they share the same initial deterministic 80/20 split when run on the same dataset version and row order. Therefore, the 200 rows called the canonical holdout are also the 200 rows called the tuned workflow's reserved test partition. The canonical workflow has already reported metrics on those rows. They are not a second, independently untouched test set for the tuned model.

**Decision:** No canonical prediction file or model metric is changed by this audit. No post-outcome predictor is proven by the repository evidence. The feature-timing limitations and the shared-test-set issue must remain explicit in project reporting.

## 2. Feature-by-feature semantic and leakage review

The raw schema is documented as nine predictors plus the Risk target. The assessment below distinguishes (a) semantic/post-outcome leakage, (b) availability at the intended prediction point, and (c) fairness or encoding concerns.

| Field | Meaning in project documentation | Leakage assessment | Required treatment / caveat |
|---|---|---|---|
| Age | Applicant age in years | No post-outcome signal is apparent. | Plausibly known at application, but the repository has no timestamp evidence. Sensitive/fairness-relevant; monitor subgroup behaviour and governance requirements. |
| Sex | Applicant sex category | Not an outcome field, but sensitive/protected-attribute concern. | Plausibly known at application; retain only under the project's approved educational analysis scope. Do not treat predictive association as justification for real lending use. |
| Job | Dataset-coded job category, values 0–3 | No post-outcome signal is apparent. | The documentation conflicts on categorical versus numeric treatment. The canonical script treats it as numeric because it is stored as an integer. Test categorical versus ordinal/numeric handling using development CV only; do not tune against the holdout. |
| Housing | Applicant housing category | No post-outcome signal is apparent. | Plausibly application-time; source timing is not recorded. Confirm category definitions in source documentation. |
| Saving accounts | Savings-account status/category | No explicit post-outcome field is apparent. | Timing and meaning of missing values are not proven. Preserve Unknown unless the source dictionary defines the blank marker more specifically. Account status may act as a strong proxy; monitor missingness and subgroup effects. |
| Checking account | Checking-account status/category | No explicit post-outcome field is apparent. | Same timing caveat. The repository uses inconsistent meanings for missing values (“missing/unknown” versus “no account”). Do not equate missing with no account without source confirmation. |
| Credit amount | Credit amount requested/recorded | Not inherently post-outcome if it is the requested amount at application. | Confirm this is the requested amount available at decision time, not a later disbursed or revised amount. |
| Duration | Credit/loan duration in months | Not inherently post-outcome if it is the proposed term at application. | Confirm it is the proposed/contractual term known at decision time, not a realised duration measured after repayment. The source files do not provide this timing detail. |
| Purpose | Stated purpose of credit | No post-outcome signal is apparent. | Plausibly application-time; confirm it is the applicant's stated purpose and not a later coded outcome. |
| Risk | Historical good/bad label; good=0, bad=1 | **Target, not a predictor.** Including it or a direct copy in X would be direct target leakage. | Keep it exclusively as y. The target is not a defined future-default event with an observation horizon. |
| Unnamed: 0 | Exported sequential row index 0–999 | Identifier, not a valid predictor. | Exclude from all model features. The canonical scripts drop exported index columns. |

### 2.1 Derived and engineered features

| Derived field / family | Source and interpretation | Leakage assessment | Required control |
|---|---|---|---|
| age_bin, credit_bin, duration_bin | Bins derived from Age, Credit amount and Duration | No inherent post-outcome leakage. Data-dependent cut points can leak validation information if learned globally. | Fit cut points inside each training fold and apply unchanged to that fold's validation data. |
| purpose_group, housing | Grouped/encoded versions of existing categories | No inherent post-outcome leakage if based only on source values. | Define group mappings without using validation/holdout outcomes; document any target-informed grouping. |
| checking_status, saving_status | Derived account-status fields including missing-value categories | No direct outcome field is apparent, but the meaning assigned to missing values is uncertain. | Keep unknown distinct unless the original data dictionary supports “no account” or “no record”. |
| monthly payment / payment_bin | Derived from Credit amount and Duration | No inherent post-outcome leakage if both inputs are known at application. | Treat as a mathematical proxy (amount divided by duration), not an observed actual instalment or repayment. Avoid wording that implies realised payment history. |
| job_group | Grouped form of Job | No inherent post-outcome leakage. | Preserve the categorical/ordinal distinction and fit any data-driven grouping inside training folds. |
| WoE columns (for example, woe_checking_status) | Target-informed encoding learned from Risk | **High process-leakage risk if calculated before splitting or outside the training fold.** | Fit WoE maps using only each training fold's labels, then transform that fold's validation rows. Never compute a full-dataset WoE lookup before CV or use holdout labels to construct it. |
| IV, p-values and selected-feature list | Statistics/selection based on feature-target association | Not raw predictors, but global target-informed selection can leak if performed before CV. | Feature selection, binning and IV filtering must be nested inside development folds. The CSV alone does not prove this. |

The merged Divya notebooks 11–12 report fold-isolated checks, but the merged repository still lacks the imported `src/woe_encoder.py` file and the notebooks use a dataset path that does not match the root-level canonical CSV. Consequently, the saved notebook outputs are not independently reproducible from the current clean `main` tree. This audit does not certify the WoE/IV implementation or override Divya's outstanding reproducibility gate.

### 2.2 Semantic-review result

- **Confirmed direct target leakage in the canonical raw predictor list:** none identified by field names and tracked model-loading code, provided Risk is kept out of X.
- **Confirmed post-outcome predictor in the canonical raw predictor list:** none identified from repository evidence.
- **Availability at decision time:** not fully verifiable because source capture timestamps and authoritative field-level provenance are absent.
- **Specific follow-up risks:** Job's numeric treatment; ambiguous account missingness semantics; confirmation that Credit amount and Duration are application-time values; fold isolation for all target-informed WoE/IV/binning/selection steps.
- **Sensitive attributes:** Age and Sex need governance/fairness review; that is a separate concern from temporal leakage.

## 3. Evaluation protocol reconciliation

### 3.1 Canonical final evaluation — 800 development / 200 holdout

Source: `src/run_final_evaluation.py`, with tracked outputs under `outputs/`.

1. Load the root-level `german_credit_data.csv`, validate Risk labels and exclude exported index columns.
2. Create a stratified 80/20 split with random_state=42: 800 development rows and 200 holdout rows.
3. Run 5-fold stratified cross-validation within the 800 development rows.
4. Fit preprocessing inside the pipeline/fold.
5. Select the model using development-fold mean PR-AUC.
6. Select thresholds from development out-of-fold probabilities.
7. Refit each candidate on the complete 800-row development partition.
8. Report final metrics on the 200-row holdout. The prediction file contains 400 rows because it records two model predictions (200 Logistic Regression + 200 Random Forest) for the same 200 holdout records.

Tracked result summary: Random Forest was selected by development CV PR-AUC (approximately 0.5665 versus 0.5551 for Logistic Regression); its development-OOF threshold is 0.45. The tracked holdout ROC-AUC and PR-AUC for Random Forest are approximately 0.7855 and 0.6475. These are historical-label classification results, not future-default estimates.

### 3.2 Tuned Random Forest workflow — 600 training / 200 validation / 200 nominal test

Sources: `src/tune_random_forest.py`, `src/evaluate_tuned_model.py`, `outputs/day13_tuning/tuning_summary.json` and `outputs/day15_model_freeze/model_freeze_config.json`.

1. The script first creates a stratified 80/20 split with random_state=42: 800 development rows and 200 nominal test rows.
2. It splits the 800 development rows again, using a stratified 75/25 split with random_state=42: 600 training rows and 200 validation rows.
3. RandomizedSearchCV runs 30 configurations with 5-fold StratifiedKFold and Average Precision scoring on the 600 training rows. The pipeline contains preprocessing, and the best estimator is refitted on those 600 rows.
4. `evaluate_tuned_model.py` recreates the same splits, loads the tuned model and evaluates the 200 validation rows.
5. It chooses the threshold with the highest validation balanced accuracy from the candidate list. The tracked freeze records threshold 0.55.
6. The script records `test_partition_used: false`; no tuned-model result on the nominal 200-row test partition is reported in the tracked summary.

The validation metrics are not an independent final estimate because the same 200 validation rows are used to choose the threshold and report its performance. They are exploratory threshold-selection results.

### 3.3 Critical shared-holdout finding

Both workflows call the same first-stage stratified `train_test_split` on the same root dataset, with `test_size=0.20`, `random_state=42` and the same target stratification. The canonical script calls this split to create its 800/200 development/holdout partitions. The tuning script calls the same split to create its 800-row development set and 200-row nominal test set.

**Therefore, if the dataset content and row order are unchanged, the 200 canonical holdout records and the 200 nominal tuning-test records are the same row set.** This follows from the identical deterministic split calls; it is not a claim that the two workflows have separate independent holdouts.

The canonical workflow has already generated and reported predictions/metrics on those 200 records. The tuning script did not use them during RandomizedSearchCV or validation-threshold selection, but they cannot be described as a second, project-wide untouched test set for the tuned model. The test partition is untouched only within the tuned script's own execution path.

### 3.4 Correct interpretation

| Question | Correct interpretation |
|---|---|
| Are 800/200 and 600/200/200 the same experiment? | No. They are different model-development procedures with different training/validation usage. |
| Do they share the first 200-row holdout/test set? | Yes, assuming the same dataset version and row order, because their first split calls and seed are identical. |
| Can their metrics be combined or directly compared as if they were one run? | No. Models, training sizes, selection methods and thresholds differ. |
| Was the tuned model's 200-row validation set used for threshold selection? | Yes. Its threshold and same-set metrics are therefore exploratory/selection-biased. |
| Was the tuned workflow's nominal 200-row test used by its script? | The tracked code says no. But those records were already scored by the canonical workflow. |
| Can the current 200 rows serve as a new blind test for a later tuned model? | No. They have already been used in the canonical evaluation. Use a genuinely new external dataset or a newly defined holdout after freezing the complete workflow; do not retune against the existing holdout. |

**Recommendation:** Keep the canonical 800/200 outputs and the tuned 600/200/200 artifacts separate and unchanged. Do not run further model selection or threshold selection against the shared 200 rows. If a fresh independent final test is required for the tuned candidate, obtain a new external cohort or define a new holdout only after the model and analysis plan are frozen. Do not overwrite the canonical historical evaluation.

## 4. Review of Nivesh's later prediction-file change

The Day 24 repository review compared Nivesh's unique branch version of `outputs/final_holdout_predictions.csv` with the canonical `main` file:

- Both files had 400 rows and the same schema.
- 269 probability values differed only at floating-point precision.
- Maximum absolute probability difference was approximately 4.99e-14.
- Row indices, actual labels and both binary prediction columns were unchanged.

This is not evidence of a materially different model, split, threshold or evaluation. The canonical `main` file remains authoritative and is not replaced.

## 5. Source files reviewed

- `day1_data_understanding.md`
- `docs/day1_data_audit.md`
- `reports/day1_feature_dictionary.md`
- `reports/day2_feature_documentation.md`
- `day3_feature_encoding_pipeline.md`
- `reports/day6_feature_inventory_binning_plan.md`
- `reports/day10_feature_engineering_validation.md`
- `final_feature_list.csv`
- `src/train_baseline.py`
- `src/run_final_evaluation.py`
- `src/tune_random_forest.py`
- `src/evaluate_tuned_model.py`
- `outputs/day13_tuning/tuning_summary.json`
- `outputs/day15_model_freeze/model_freeze_config.json`
- `reports/day14_model_evaluation.md`
- `reports/day15_model_card.md`
- `reports/nivesh/day10_reproducibility_repeat_validation.md`
- `reports/nivesh/day11_final_model_evaluation.md`

## 6. Completion status and limitations

- [x] Review all nine raw predictor fields and the Risk target for semantic/post-outcome leakage.
- [x] Identify the exported row index as non-predictive.
- [x] Review derived account, payment, binning, grouping and WoE/IV feature families.
- [x] Identify the Job encoding inconsistency and missing-account semantic ambiguity.
- [x] Reconcile the two split procedures and threshold/model-selection rules.
- [x] Identify that both workflows share the same deterministic 200-row first-stage holdout/test set.
- [x] Review the later prediction-file difference and preserve canonical main outputs.
- [ ] Confirm source field capture timestamps and the exact meaning of missing account values against authoritative original dataset documentation.
- [ ] Reproduce Divya's WoE/IV notebook workflow from a clean checkout after its missing source and dataset-path issues are fixed.
- [ ] If the project requires a truly blind tuned-model test, obtain new independent test data or a newly frozen evaluation design.

This is a repository/source audit. It did not execute or retrain either model, regenerate metrics, or independently inspect the original data provider's full documentation. The reported numeric metrics are copied from tracked outputs and are not new calculations in this audit.

## 7. Final decision

**Nivesh's assigned semantic feature review and evaluation-protocol reconciliation are completed as a team-lead repository audit on 14 December 2026.** This closes the documentation/review task that had remained open since 27 November. It does not mean Nivesh submitted the work himself, does not certify the unverified source-data timing assumptions, and does not close Divya's clean-reproduction task or the project's other technical acceptance gates.

The project remains an educational historical good/bad classification exercise. It is not a validated future-default model and must not be used for real lending decisions.
