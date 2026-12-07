# Credit Risk Scoring and Loan Default Analysis

An exploratory data-analysis and machine-learning project using the German Credit dataset to study the supplied historical credit-risk label (`good` / `bad`).

> **Important:** The dataset target is a historical risk category, not a directly observed future default event with a defined prediction horizon. This educational project is not a validated future-default prediction system and must not be used to make real lending decisions.

## Project objective

Explore customer and credit attributes, understand their relationship with the supplied risk labels, prepare model-ready features, compare baseline classification models and communicate their limitations responsibly.

## Dataset

- File: `data/german_credit_data.csv`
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
- Day 6 project-lead coordination and integration status are recorded through PR #11.
- Training and validation code is available under `src/`; dependencies are in `requirements.txt`.
- The current model run instructions and validation methodology are documented in `reports/day4_baseline_model.md` and `reports/day5_validation_plan.md`.

## Project progress and team coordination

- [Day 1–Day 4 Project Lead Tracker](reports/day1-day4_project_lead_tracker.md)
- [Day 5 Project Lead Tracker](reports/day5_project_lead_tracker.md)
- [Day 6 Project Lead Tracker](reports/day6_project_lead_tracker.md)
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

Raw dataset: data/german_credit_data.csv

Do not commit the raw dataset to the repository.

## Reproducing the Pipeline

Run commands from the repository root.

1. Clean the dataset:

    python src/clean_data.py

2. Generate EDA outputs:

    python src/eda.py

3. Reproduce tuned-model validation:

    python src/evaluate_tuned_model.py --data data/german_credit_data.csv --model outputs/day13_tuning/tuned_random_forest.joblib --output outputs/day19_repro_check

The evaluation uses 600 training records, 200 validation records and 200 reserved test records. The reserved test partition is not evaluated.

## Model and Explainability Outputs

- Day 13: outputs/day13_tuning/ — tuned Random Forest model and search results.
- Day 14: outputs/day14_validation/ — validation predictions and evaluation metrics.
- Day 15: outputs/day15_model_freeze/ — frozen model configuration.
- Day 16: outputs/day16_shap/ — global SHAP explanations.
- Day 17: outputs/day17_shap/ — individual SHAP explanations.

## Dashboard Data Handoff

Day 18 dashboard extracts are available in outputs/dashboard/. See outputs/dashboard/README.md for source mappings, metrics and limitations.

## Day 19 Reproducibility Results

The reproduced validation predictions, threshold metrics and confusion matrices matched the original Day 14 CSV files exactly.

The cleaning and EDA scripts were also rerun successfully. These checks establish reproducibility in the current environment, not independent external validation or production approval.
