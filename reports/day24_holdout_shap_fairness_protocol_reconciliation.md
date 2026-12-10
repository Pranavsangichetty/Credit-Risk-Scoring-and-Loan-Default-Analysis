

# Day 24 - Independent Holdout SHAP and Fairness Protocol Reconciliation



## 1. Objective



Reconcile the existing independent-holdout SHAP and fairness analyses with the baseline evaluation protocol. Verify that both analyses use the canonical final holdout predictions and document reproducibility evidence and limitations.



## 2. Evaluation Protocol



Verified in `src/train_baseline.py`:



- Dataset split: stratified 80% development and 20% untouched holdout.

- Random state: 42.

- Development-set model selection: 5-fold StratifiedKFold cross-validation.

- Selection metric: development-set CV PR-AUC.

- Holdout metrics: descriptive final evaluation only; not used for model selection.

- Selected evaluation threshold: fixed at 0.50.



The model-selection code explicitly selects the candidate with the highest development-set CV PR-AUC. Holdout metrics are calculated separately and are explicitly excluded from model selection.



## 3. Independent Holdout SHAP Reconciliation



Verified in `src/shap_holdout_analysis.py`:



- Reads `outputs/final_holdout_predictions.csv`.

- Requires 200 holdout rows.

- Validates row indices, duplicate indices, original actual labels, and prediction probabilities.

- Uses the saved `outputs/random_forest.joblib` model.

- Transforms only the recovered holdout feature rows.

- Does not perform model selection or threshold tuning.



Fresh execution:



`python src/shap_holdout_analysis.py`



Result:

- Execution completed successfully.

- Validated holdout rows: 200.

- SHAP values cover 26 transformed features.

- Validation evidence is saved in `outputs/shap_holdout/holdout_shap_validation.json`.



Top mean absolute SHAP features from the fresh run:



| Feature | Mean absolute SHAP |

|---|---:|

| Checking account Unknown | 0.096292 |

| Duration | 0.063675 |

| Checking account little | 0.047726 |

| Credit amount | 0.034278 |

| Saving accounts little | 0.030598 |

| Age | 0.019559 |



## 4. Independent Holdout Fairness Reconciliation



Verified in `src/fairness_holdout_analysis.py`:



- Reads the same canonical `outputs/final_holdout_predictions.csv`.

- Validates required prediction fields, row indices, expected row count, and actual labels.

- Reattaches original Age, Sex, and Risk attributes using the original dataset row index.

- Confirms original Risk labels match `actual_bad_1`.

- Confirms exactly one selected model and one selected threshold.

- Calculates subgroup diagnostics using existing predictions; it does not retrain the model or tune the threshold.



Fresh execution:



`python src/fairness_holdout_analysis.py`



Result:

- Execution completed successfully.

- Selected model: Random Forest.

- Selected threshold: 0.50.

- Validated holdout rows: 200.



Subgroup counts:



| Subgroup | Samples |

|---|---:|

| Female | 61 |

| Male | 139 |

| Young (<30) | 79 |

| Middle (30-44) | 73 |

| Older (45+) | 48 |



Sex and age subgroup totals each equal 200.



Fresh outputs:

- `outputs/fairness_holdout/sex_fairness_holdout_results.csv`

- `outputs/fairness_holdout/age_fairness_holdout_results.csv`

- `outputs/fairness_holdout/final_holdout_fairness_input.csv`



## 5. Reproducibility Commands



Run from the repository root with the project environment activated:



```powershell

python src/shap_holdout_analysis.py

python src/fairness_holdout_analysis.py
```



The baseline training command, when intentionally reproducing the complete baseline pipeline, is:



```powershell

python src/train_baseline.py --data german_credit_data.csv

```



This training command regenerates model and holdout prediction artifacts. It is not required merely to rerun the two diagnostic scripts against the existing canonical predictions.



## 6. Limitations



- The independent holdout contains 200 observations; subgroup results may be sensitive to small sample sizes.

- SHAP explains the fitted model's predictions; it does not establish causal relationships.

- Subgroup metrics are diagnostic evidence, not proof of legal fairness, absence of bias, or production suitability.

- The fixed 0.50 threshold is an evaluation threshold, not a lending-policy recommendation.

- Results depend on the dataset, saved model, preprocessing pipeline, and software environment.

- This reconciliation verifies the current 80/20 final-holdout workflow. Any separate team-approved tuning protocol must be reconciled with the baseline workflow before claiming that both protocols are identical.



## 7. Day 24 Conclusion



The existing independent-holdout SHAP and fairness analyses are aligned with the canonical 200-row final holdout prediction file. Both scripts were freshly executed successfully. Their row-level validation, selected model, threshold, and subgroup counts were checked.



No model retraining, threshold tuning, or repeated subgroup analysis was required for this reconciliation. The documented evidence supports the current baseline workflow, subject to the protocol-alignment and interpretation limitations above.


