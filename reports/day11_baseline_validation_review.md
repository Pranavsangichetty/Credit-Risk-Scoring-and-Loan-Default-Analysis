# Day 11 — Baseline Validation Review

## Scope
Reviewed the saved stratified 5-fold baseline validation output in
`outputs/day11_validation/cross_validation_metrics.json`. Metrics are based on
out-of-fold predictions. This is an exploratory baseline evaluation, not a
production lending assessment or a fairness certification.

## Overall results at threshold 0.50

| Model | ROC-AUC | PR-AUC (average precision) | Bad precision | Bad recall | Bad F1 | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 0.7410 | 0.5462 | 0.4842 | 0.7133 | 0.5768 | 0.6938 |
| Random Forest | 0.7608 | 0.5973 | 0.5077 | 0.6600 | 0.5739 | 0.6929 |

Random Forest has higher ROC-AUC and PR-AUC. At threshold 0.50, Logistic
Regression has higher bad-class recall and marginally higher balanced accuracy.
The model choice depends on the intended error trade-off; these results alone
do not establish a preferred model for real lending decisions.

## Threshold analysis

| Model | Threshold | Bad precision | Bad recall | Bad F1 | Balanced accuracy |
|---|---:|---:|---:|---:|---:|
| Logistic Regression | 0.25 | 0.3717 | 0.8933 | 0.5250 | 0.6231 |
| Logistic Regression | 0.35 | 0.4224 | 0.8533 | 0.5651 | 0.6767 |
| Logistic Regression | 0.45 | 0.4602 | 0.7700 | 0.5761 | 0.6914 |
| Logistic Regression | 0.50 | 0.4842 | 0.7133 | 0.5768 | 0.6938 |
| Logistic Regression | 0.60 | 0.5180 | 0.5767 | 0.5457 | 0.6733 |
| Logistic Regression | 0.70 | 0.5803 | 0.3733 | 0.4544 | 0.6288 |
| Random Forest | 0.25 | 0.3681 | 0.8933 | 0.5214 | 0.6181 |
| Random Forest | 0.35 | 0.4257 | 0.8500 | 0.5673 | 0.6793 |
| Random Forest | 0.45 | 0.4902 | 0.7467 | 0.5918 | 0.7069 |
| Random Forest | 0.50 | 0.5077 | 0.6600 | 0.5739 | 0.6929 |
| Random Forest | 0.60 | 0.5833 | 0.4900 | 0.5326 | 0.6700 |
| Random Forest | 0.70 | 0.7120 | 0.2967 | 0.4188 | 0.6226 |

A lower threshold increases bad-class recall while reducing precision. At 0.25,
both models reach 89.3% recall, with precision around 37%. Among the listed
thresholds, Random Forest at 0.45 has the highest balanced accuracy (0.7069)
and bad-class F1 (0.5918). Thresholds are exploratory comparisons, not a
validated operating point; selecting one should use a separately defined
decision objective and independent evaluation.

## Subgroup metrics at threshold 0.50

| Dimension | Group | n | Bad labels | Bad precision | Bad recall |
|---|---|---:|---:|---:|---:|
| Sex | Female | 310 | 109 | 0.5244 | 0.7890 |
| Sex | Male | 690 | 191 | 0.4604 | 0.6702 |
| Age band | 18–25 | 190 | 80 | 0.5385 | 0.7875 |
| Age band | 26–35 | 398 | 118 | 0.4722 | 0.7203 |
| Age band | 36–50 | 299 | 71 | 0.4312 | 0.6620 |
| Age band | 51+ | 113 | 31 | 0.5278 | 0.6129 |

*Logistic Regression subgroup metrics.*

| Dimension | Group | n | Bad labels | Bad precision | Bad recall |
|---|---|---:|---:|---:|---:|
| Sex | Female | 310 | 109 | 0.5106 | 0.6606 |
| Sex | Male | 690 | 191 | 0.5060 | 0.6597 |
| Age band | 18–25 | 190 | 80 | 0.5085 | 0.7500 |
| Age band | 26–35 | 398 | 118 | 0.5141 | 0.6186 |
| Age band | 36–50 | 299 | 71 | 0.5227 | 0.6479 |
| Age band | 51+ | 113 | 31 | 0.4524 | 0.6129 |

*Random Forest subgroup metrics.*

Subgroup values show descriptive differences in this dataset. They do not by
themselves establish fairness or unfairness: subgroup sizes and bad-label
counts differ, uncertainty intervals were not calculated, and no formal
fairness criteria or legal assessment was applied. Treat these results
cautiously, especially for smaller groups.

## Limitations and next steps
- The German Credit data contains historical good/bad labels; it does not
  define a future-default prediction horizon.
- These results are exploratory and should not be used to make real lending
  decisions.
- Cross-validation preprocessing is performed within the model pipeline, but
  this evaluation is not nested model selection or independent external
  validation.
- Document SHAP and fairness-related work separately, using only evidence
  actually produced. Do not infer feature explanations or fairness conclusions
  from these metrics alone.
