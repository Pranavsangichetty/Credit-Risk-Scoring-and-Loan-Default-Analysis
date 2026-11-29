# Day 13: Hyperparameter Tuning

## 1. Objective

Perform hyperparameter tuning of the Random Forest classifier to identify
a promising configuration for the historical German Credit good/bad label.

The positive class is `bad`, mapped to 1, and the negative class is `good`,
mapped to 0.

## 2. Dataset and Split

Dataset size: 1,000 records.

A stratified three-way split was used:

| Partition | Records | Purpose |
|---|---:|---|
| Training | 600 | Hyperparameter tuning |
| Validation | 200 | Reserved for Day 14 evaluation |
| Final test | 200 | Reserved for final evaluation |

Random state: 42.

The validation and final test partitions were not used during hyperparameter
tuning.

## 3. Methodology

- Model: RandomForestClassifier
- Search method: RandomizedSearchCV
- Parameter configurations: 30
- Cross-validation: 5-fold StratifiedKFold
- Scoring metric: Average Precision
- Random state: 42
- Total model fits: 150

Preprocessing was included inside the Scikit-learn pipeline so that
imputation, scaling, and categorical encoding were fitted within each
cross-validation training fold.

## 4. Best Hyperparameters

| Parameter | Selected value |
|---|---|
| n_estimators | 600 |
| max_depth | 10 |
| min_samples_split | 15 |
| min_samples_leaf | 2 |
| max_features | sqrt |
| class_weight | balanced |

## 5. Results

| Metric | Result |
|---|---:|
| Best CV Average Precision | 0.6140 |
| Mean training Average Precision | 0.8750 |
| Mean CV validation Average Precision | 0.6140 |
| Training-CV score gap | 0.2610 |

The difference between training and cross-validation scores suggests
possible overfitting and should be considered during subsequent evaluation.

## 6. Generated Artifacts

- `src/tune_random_forest.py`
- `outputs/day13_tuning/tuning_summary.json`
- `outputs/day13_tuning/randomized_search_results.csv`
- `outputs/day13_tuning/tuned_random_forest.joblib`

## 7. Limitations

- Results are exploratory and relate to the dataset's historical good/bad
  label, not a directly observed future loan-default outcome.
- The cross-validation score is not an independent final test result.
- The validation partition has not yet been evaluated.
- The final test partition remains untouched.
- The selected model and hyperparameters should not be treated as evidence
  of suitability for real lending decisions.

## 8. Next Step

Day 14 will cover validation-set performance metrics, threshold comparison,
confusion matrix analysis, false-positive and false-negative analysis,
and threshold rationale.

The final test partition must remain untouched until the final evaluation.
