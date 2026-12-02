# Inference Instructions — Credit Risk Scoring

## Purpose
Load the saved Random Forest pipeline and generate predictions without retraining.

## Model
- File: outputs/day13_tuning/tuned_random_forest.joblib
- Classification threshold: 0.55
- Positive class: bad (1)
- Negative class: good (0)

## Required Input Features
Age, Sex, Job, Housing, Saving accounts, Checking account, Credit amount, Duration, Purpose.
Do not include the target column Risk.

## Load the Model
    import joblib
    model = joblib.load("outputs/day13_tuning/tuned_random_forest.joblib")
    print("Model loaded successfully")

## Generate Predictions
    import pandas as pd
    import joblib
    model = joblib.load("outputs/day13_tuning/tuned_random_forest.joblib")
    data = pd.read_csv("data/new_credit_records.csv")
    probabilities = model.predict_proba(data)[:, 1]
    predictions = (probabilities >= 0.55).astype(int)
    results = data.copy()
    results["bad_probability"] = probabilities
    results["predicted_risk"] = ["bad" if p == 1 else "good" for p in predictions]
    results.to_csv("outputs/predictions.csv", index=False)

## Interpretation
- Probability >= 0.55: predicted bad
- Probability < 0.55: predicted good

## Verification
The saved model was loaded successfully and tested on five validation records. All five generated probability scores and predicted labels without retraining.

## Limitations
- Input features must match the model schema.
- Use compatible Python and Scikit-learn versions.
- The preprocessing pipeline handles missing values.
- This is an educational prototype, not a production lending system.
