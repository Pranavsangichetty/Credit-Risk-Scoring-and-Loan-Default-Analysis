# Day 14: Model Evaluation, Error Analysis and Threshold Selection

## 1. Objective

Evaluate the tuned Random Forest model using the reserved validation
partition. Compare classification thresholds, analyze prediction errors,
and document the selected threshold.

## 2. Evaluation Setup

- Model: Tuned Random Forest
- Dataset: German Credit dataset
- Total records: 1,000
- Training records: 600
- Validation records: 200
- Reserved final test records: 200
- Positive class: bad (1)
- Negative class: good (0)
- Validation threshold candidates: 0.25 to 0.70
- Final test partition used: No

## 3. Selected Threshold

The threshold of 0.55 achieved the highest validation balanced accuracy
among the ten tested candidates.

Selection criterion: Highest balanced accuracy.

## 4. Validation Metrics at Threshold 0.55

| Metric | Result |
|---|---:|
| Accuracy | 70.50% |
| Balanced accuracy | 67.50% |
| Bad-class precision | 50.70% |
| Bad-class recall | 60.00% |
| Bad-class F1 | 54.96% |
| ROC-AUC | 0.7233 |
| Average Precision | 0.5180 |

## 5. Confusion Matrix

| Actual / Predicted | Good | Bad |
|---|---:|---:|
| Good | 105 | 35 |
| Bad | 24 | 36 |

- True negatives: 105
- False positives: 35
- False negatives: 24
- True positives: 36

## 6. Threshold Trade-off

Lower thresholds identify more bad-labelled records but increase false
positives. Higher thresholds reduce false positives but increase
false negatives.

Threshold 0.45 achieved the highest F1 among the tested candidates
(0.5570), while threshold 0.55 achieved the highest balanced accuracy
(0.6750).

The threshold 0.55 was retained according to the predefined
balanced-accuracy selection criterion.

## 7. Error Analysis

Total errors: 59.

| Error type | Count |
|---|---:|
| False positives | 35 |
| False negatives | 24 |

False positives are good-labelled records predicted as bad.
False negatives are bad-labelled records predicted as good.

The exported validation error file includes source row index, actual
label, predicted label, predicted bad probability and error type.

These records support further feature-level investigation. They do not
establish causal explanations for individual predictions.

## 8. Generated Evidence

- outputs/day14_validation/threshold_metrics.csv
- outputs/day14_validation/confusion_matrices.csv
- outputs/day14_validation/validation_predictions.csv
- outputs/day14_validation/validation_errors.csv
- outputs/day14_validation/validation_summary.json

## 9. Limitations

- Metrics and threshold selection use the same validation partition.
  They are exploratory and may be optimistic.
- The final test partition has not been used.
- The dataset target is a historical good/bad label, not a directly
  observed future loan-default outcome.
- The selected threshold is not a validated real-world lending rule.
- Results must not be interpreted as evidence that the model is suitable
  for automated lending decisions.

## 10. Next Step: Day 15

Freeze the candidate model, verify reproducible inference, document
configuration and limitations, and complete the Week 3 review.
The final test partition must remain reserved for final evaluation.
