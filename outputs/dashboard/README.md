# Credit Risk Dashboard Data Package

## Scope — separate tuning handoff

These extracts are for the 600/200/200 tuned Random Forest experiment only. The current [canonical Tableau workbook](../../dashboard/credit_risk_dashboard_canonical.twbx) instead uses the 800/200 final evaluation; see [canonical BI insights](../../reports/raj_bi_dashboard_insights.md). Do not combine their metrics.

## 1. Purpose
This folder contains documented, reproducible data extracts for the Credit Risk Scoring and Loan Default Analysis dashboard. The extracts support dataset overview, historical risk distribution, validation predictions, model performance, confusion matrices and SHAP explanations.

## 2. Dataset Overview
- Source: `german_credit_data.csv`
- Records: 1,000
- Original columns: 11
- Predictors: 9 (excluding target `Risk` and index column `Unnamed: 0`)
- Target labels: `good` = 0, `bad` = 1
- Historical class distribution: 700 good (70%), 300 bad (30%)
- Missing values: `Saving accounts` = 183 (18.3%); `Checking account` = 394 (39.4%)

## 3. Files and Sources

| Dashboard file | Original source | Purpose |
|---|---|---|
| `dataset_overview.json` | Raw dataset | Dataset dimensions, target mapping and missingness |
| `risk_distribution.csv` | Raw dataset | Good/bad record counts and percentages |
| `validation_predictions.csv` | `outputs/day14_validation/validation_predictions.csv` | 200 validation records, actual/predicted labels, bad probabilities and error types |
| `model_performance.csv` | `outputs/day14_validation/threshold_metrics.csv` | Metrics across 10 classification thresholds |
| `confusion_matrices.csv` | `outputs/day14_validation/confusion_matrices.csv` | Confusion-matrix counts across thresholds |
| `global_shap_importance.csv` | `outputs/day16_shap/global_shap_importance.csv` | Mean absolute SHAP importance for 26 transformed features |
| `individual_explanations.csv` | `outputs/day17_shap/individual_explanation_summary.csv` | Three representative validation explanations |

## 4. Selected Validation Threshold
The exploratory selected threshold is 0.55. At this threshold, validation results are:

- Accuracy: 0.705
- Balanced accuracy: 0.675
- Bad-class precision: 0.507042
- Bad-class recall: 0.600000
- Bad-class F1: 0.549618
- ROC-AUC: 0.723333
- Average precision: 0.517973
- Confusion matrix: TN = 105, FP = 35, FN = 24, TP = 36

The `model_performance.csv` and `confusion_matrices.csv` files preserve all 10 evaluated thresholds. The 0.55 threshold was selected using validation data and is not an independently validated production threshold.

## 5. Data and Evaluation Boundaries
- Prediction and model-performance extracts represent the 200-record validation partition, not the reserved final test partition.
- The final test partition was not used for these dashboard metrics.
- The target is the dataset's historical `good`/`bad` label. It should not be described as a directly observed future loan default over a defined time horizon.
- SHAP values explain the fitted model's behavior; they do not establish causation.
- Subgroup summaries or feature importance do not establish fairness.
- This is an educational project prototype, not a model approved for real lending decisions.

## 6. Reproducibility and Provenance
The CSV extracts are copied from the referenced project outputs. The dataset overview and risk distribution are derived directly from the raw dataset. Original source files remain unchanged. If upstream model outputs change, regenerate the corresponding dashboard extracts and update this documentation.

## 7. Intended Dashboard Sections
1. Dataset overview and missing-value summary
2. Historical good/bad risk distribution
3. Validation prediction and error analysis
4. Model performance across thresholds
5. Confusion-matrix comparison
6. Global SHAP feature importance
7. Individual SHAP explanation examples

Prepared as the Day 18 dashboard data handoff.
