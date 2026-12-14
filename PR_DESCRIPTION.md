# Fold-isolated WoE/IV validation: encoder module, data-path fix and clean-checkout rerun

**Branch:** `divya/woe-iv-fold-validation` → `main` (based on `cf4b986`, Merge pull request #61)

## What this PR does
This PR addresses the Day 24–26 review items for Divya's WoE/IV work. It rebuilds the work on current `main` instead of merging the `Divya-Akbari` branch, which is 11 commits ahead and 236 behind.

- **Adds the missing `src/woe_encoder.py`**, which `11_WoE_Leakage_Check_and_Fold_Validation.ipynb` imports:
  - `make_bands()` does fixed, target-free banding.
  - `WoEEncoder`, `IVCorrSelector`, `TreeBinner` and `build_pipeline()` learn every target-based step inside `fit()`, so it runs on the training fold only.
- **Fixes the dataset path.** `load_raw()` reads the root-level `german_credit_data.csv`, matching the README convention. The old `data/german_credit_data.csv` path is gone from these notebooks.
- **Aligns the WoE smoothing with the canonical rule in notebook 05:** 0.5 is added to each band count, and 0.5 × (number of bands) to each class total.
  - The encoder reproduces the tracked `data/processed/woe_iv_tables.csv` for all 11 features.
  - The rule only shifts each feature's WoE by a constant, so model results are identical under both rules.
  - `normalize=False` reproduces the earlier figures.
- **No new dependencies.** The notebooks use only packages in `requirements.txt`; the statsmodels test was replaced with an equivalent scipy test.
- **Reruns the fold-isolated validation from a clean checkout** and adds the generated evidence and the final report.

## Files (10, all new)
| File | Purpose |
|---|---|
| `src/woe_encoder.py` | Leak-free WoE encoder, selector, cut-point learner, pipeline |
| `11_WoE_Leakage_Check_and_Fold_Validation.ipynb` | Leakage audit, leaky vs leak-free procedures, fold WoE validation (14/14 checks) |
| `12_Fold_Isolated_WoE_IV_and_Selection_Evidence.ipynb` | Audit of every fit/transform call, in-fold IV, selection leakage tests, decision register (16/16 checks) |
| `data/processed/fold_woe_values.csv`, `fold_validation_summary.csv` | WoE per band per training fold (notebook 11) |
| `data/processed/fold_fit_audit_log.csv` | Every fit/transform/predict call in 25 folds (notebook 12) |
| `data/processed/fold_iv_by_feature.csv`, `fold_selection_log.csv` | In-fold IV with noise floor; keep/drop reason per feature per fold |
| `reports/feature_selection_decision_register.csv` | Every selection decision with rule and evidence |
| `reports/fold_isolated_woe_iv_validation_report.pdf` | Final validation report (16 pages) |

No existing file is changed.

## Clean-checkout evidence
- **Setup:**
  - Fresh clone of this branch.
  - New virtual environment from `requirements.txt`: Python 3.13.18, pandas 3.1.2, numpy 2.5.5, scikit-learn 1.9.0, scipy 1.18.1, matplotlib 3.11.2, no statsmodels.
  - Notebooks run from the repository root with `jupyter nbconvert --to notebook --execute`.
- **Results:**
  - Notebook 11: 14/14 checks pass, no errors.
  - Notebook 12: 16/16 checks pass, no errors.
  - A second fresh clone gave identical check results, identical notebook text outputs and byte-identical generated CSVs.

## Key results
- **No fit call saw a test row.** That covers all 100 fit calls across 25 folds: the cut points, WoE, selection and model. Transform and predict calls never changed a learned state.
- **The project's evaluations were leak-free.** Learning WoE and selection on all customers would leak: it scores 0.550 on a shuffled target and is +0.009 ROC-AUC higher on real data. The leak-free pipeline scores 0.500 on a shuffled target.
- **Earlier figures reproduce exactly:** hold-out 0.753, 100-split mean 0.7745, nested 0.7764, fixed set 0.7768.
- **Selection needs its own leak test, and it passes.** Choosing features on all customers leaks (0.528; 0.562 with 41 candidates); selecting inside the fold does not.
- **Selection is stable.** All 8 final features are selected in every fold. Fixed vs nested selection differs by 0.0004 ROC-AUC.
- **WoE in every fold is valid.** Every band has at least 5% of customers and both classes, and no test band is unseen. Clearly safe or risky bands keep their sign.

## How the 11 `Divya-Akbari` commits were reconciled
| Commit | Content | Decision |
|---|---|---|
| ce7565f | Notebook 07 | Not carried: superseded by 11/12 (old path and rule) |
| f9c54e4 | day8_woe_iv_findings_summary.pdf | Not carried: interim summary |
| 8a8ea63 | final_feature_list.csv | Not carried: superseded earlier feature list |
| c30a418 | Notebook 08 | Not carried: superseded; its hold-out results are reproduced in notebook 11 §4 |
| 4af55a4 | final_feature_engineering_report.pdf v1 | Not carried: draft |
| 6a487ae | Notebook 09 | Not carried: superseded; its nested CV is reproduced in 11/12 |
| 775ab2c | final_feature_engineering_report.pdf v2 | Not carried: draft with old path/rule |
| 14bb0c7 | Notebook 10 | No change: already on main, byte-identical |
| 5e8767c | Notebook 11 | Carried and corrected |
| a388a00 | Upload with no file changes | Nothing to carry |
| 1b479ff | woe_leakage_check_and_fold_validation_report.pdf | Not carried: replaced by the final report |

## Not in this PR (follow-up)
- Notebooks 01–05 and 10 on `main` still read `data/german_credit_data.csv`. Notebook 10 also reads files produced only by the branch's notebook 08. These should be fixed in a separate small PR.
- Running the notebooks creates `src/__pycache__/`. It is not committed.
