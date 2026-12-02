# Model Card: Tuned Random Forest — German Credit Analysis

## 1. Model Overview

- Model: RandomForestClassifier
- Project: Credit Risk Scoring and Loan Default Analysis
- Dataset: German Credit dataset
- Positive class: bad (1)
- Negative class: good (0)
- Model status: Frozen exploratory candidate
- Selected validation threshold: 0.55

## 2. Intended Use

This model is an educational and analytical prototype for studying
historical good/bad credit-risk classifications.

It may be used for:
- Academic experimentation.
- Model evaluation and comparison.
- Demonstrating a reproducible ML workflow.
- Studying classification thresholds and prediction errors.

It must not be used for:
- Automatic loan approval or rejection.
- Real-world lending decisions.
- Production credit-risk assessment without further validation,
  governance and appropriate data.

## 3. Dataset Scope

The German Credit dataset contains 1,000 records and the following
predictor fields:

- Age
- Sex
- Job
- Housing
- Saving accounts
- Checking account
- Credit amount
- Duration
- Purpose

Target mapping:
- good = 0
- bad = 1

The dataset does not contain income, debt-to-income ratio,
outstanding debt or repayment history.

The historical good/bad target is not a directly observed future
loan-default outcome.

## 4. Training and Validation Methodology

Stratified data split:

| Partition | Records | Use |
|---|---:|---|
| Training | 600 | Hyperparameter tuning |
| Validation | 200 | Threshold selection and error analysis |
| Final test | 200 | Reserved for final evaluation |

Hyperparameter tuning:
- RandomizedSearchCV
- 30 parameter configurations
- Five-fold StratifiedKFold
- Average Precision scoring

Preprocessing was included within the Scikit-learn pipeline.

## 5. Selected Hyperparameters

| Parameter | Value |
|---|---|
| n_estimators | 600 |
| max_depth | 10 |
| min_samples_split | 15 |
| min_samples_leaf | 2 |
| max_features | sqrt |
| class_weight | balanced |

## 6. Validation Performance

Selected threshold: 0.55

| Metric | Validation result |
|---|---:|
| Accuracy | 70.50% |
| Balanced accuracy | 67.50% |
| Bad precision | 50.70% |
| Bad recall | 60.00% |
| Bad F1 | 54.96% |
| ROC-AUC | 0.7233 |
| Average Precision | 0.5180 |

Confusion matrix:
- True negatives: 105
- False positives: 35
- False negatives: 24
- True positives: 36

## 7. Training and Cross-Validation Observation

- Mean training Average Precision: 0.8750
- Mean cross-validation Average Precision: 0.6140

The difference suggests possible overfitting and requires further
investigation.

## 8. Error Analysis

On the validation partition:
- False positives: 35
- False negatives: 24
- Total errors: 59

The threshold was selected using validation balanced accuracy.
The threshold and reported validation metrics are exploratory because
they use the same validation partition.

## 9. Reproducibility

Saved model:
`outputs/day13_tuning/tuned_random_forest.joblib`

Configuration:
`outputs/day13_tuning/tuning_summary.json`

Validation evidence:
`outputs/day14_validation/`

Inference uses the saved Scikit-learn pipeline and a threshold of 0.55.
The model was successfully loaded and tested on five validation records.

## 10. Limitations and Risks

- Small dataset with 1,000 records.
- Historical good/bad labels rather than observed future defaults.
- Possible overfitting indicated by the training/CV score gap.
- Validation metrics are not independent final test metrics.
- No external validation has been performed.
- Subgroup analysis does not establish fairness.
- Predictions must not be treated as causal explanations.
- The model is not approved for real-world lending decisions.

## 11. Model Freeze Status

The tuned model is preserved as an exploratory candidate.
The selected threshold is 0.55 based on validation balanced accuracy.

The final 200-record test partition remains reserved and has not been
used in model selection or threshold selection.

## 12. Next Steps

- Verify complete data-to-prediction reproducibility.
- Review tracked source files and model artifacts.
- Complete Week 3 integration review.
- Conduct final test evaluation only after the candidate is frozen.
