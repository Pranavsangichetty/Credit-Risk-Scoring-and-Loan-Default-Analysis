# Day 17 — Individual SHAP Explanations

## 1. Objective
Explain individual predictions made by the frozen Tuned Random Forest model using SHAP waterfall plots and feature-level contributions.

## 2. Methodology
- Reproduced the original stratified 600/200/200 data split.
- Used only the 200-record validation partition.
- Loaded the frozen Random Forest pipeline.
- Applied the existing preprocessing pipeline.
- Used SHAP TreeExplainer to explain the bad-risk class (1).
- Used the Day 14 validation threshold of 0.55.
- Selected three validation examples representing a correct prediction, a false negative, and a false positive.

## 3. Individual Case Analysis

### Case 1: Correct Good Prediction
- Source row index: 254
- Actual label: Good
- Predicted label: Good
- Bad-risk probability: 0.319162
- Threshold: 0.55
- Strongest positive SHAP feature: Checking account — Unknown
- Strongest negative SHAP feature: Duration

The predicted bad-risk probability was below the selected threshold, resulting in a good prediction that matched the historical label.

Artifact: `outputs/day17_shap/correct_good_waterfall.png`

### Case 2: False Negative
- Source row index: 557
- Actual label: Bad
- Predicted label: Good
- Bad-risk probability: 0.312349
- Threshold: 0.55
- Strongest positive SHAP feature: Sex — Female
- Strongest negative SHAP feature: Checking account — Unknown

The model predicted good despite the historical bad label. The predicted probability remained below the selected threshold.

Artifact: `outputs/day17_shap/false_negative_waterfall.png`

### Case 3: False Positive
- Source row index: 646
- Actual label: Good
- Predicted label: Bad
- Bad-risk probability: 0.821284
- Threshold: 0.55
- Strongest positive SHAP feature: Checking account — little
- Strongest negative SHAP feature: Purpose — furniture/equipment

The model predicted bad despite the historical good label. Its predicted bad-risk probability was above the selected threshold.

Artifact: `outputs/day17_shap/false_positive_waterfall.png`

## 4. Interpretation
SHAP contributions describe how transformed input features influence individual model outputs.

Positive SHAP values push the output toward the bad class, while negative SHAP values push it away from the bad class.

The three examples demonstrate that:
- Correct predictions can be explained through feature contributions.
- False negatives show cases where the model does not assign enough probability to the bad class.
- False positives show cases where the model assigns a high bad-class probability to a historically good record.

The strongest positive and negative features are selected by contribution magnitude direction. They do not establish causal relationships.

## 5. Generated Artifacts
- `outputs/day17_shap/correct_good_contributions.csv`
- `outputs/day17_shap/correct_good_waterfall.png`
- `outputs/day17_shap/false_negative_contributions.csv`
- `outputs/day17_shap/false_negative_waterfall.png`
- `outputs/day17_shap/false_positive_contributions.csv`
- `outputs/day17_shap/false_positive_waterfall.png`
- `outputs/day17_shap/individual_explanation_summary.csv`

## 6. Validation Boundary
Only validation records were used. The reserved 200-record test partition was not accessed for individual explanations.

## 7. Limitations and Responsible Interpretation
- SHAP explains model behaviour, not causation.
- The historical good/bad label is not a directly observed future default outcome over a defined period.
- The dataset has missing financial information and limited borrower attributes.
- These explanations do not establish fairness or justify automated lending decisions.
- The examples are illustrative validation cases, not a complete assessment of model reliability.

## 8. Day 17 Status
Three individual SHAP explanations, contribution CSVs, and waterfall plots generated successfully.
