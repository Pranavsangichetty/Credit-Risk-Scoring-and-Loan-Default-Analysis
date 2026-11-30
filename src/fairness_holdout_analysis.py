from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "german_credit_data.csv"
HOLDOUT_PATH = ROOT / "outputs" / "holdout_predictions.csv"
OUTPUT_DIR = ROOT / "outputs" / "fairness_holdout"


# Load original dataset and holdout predictions
data = pd.read_csv(DATA_PATH)
holdout = pd.read_csv(HOLDOUT_PATH)

# Remove exported index column
data = data.loc[:, ~data.columns.astype(str).str.match(r"^Unnamed:")]

# Match holdout predictions with original customer records
holdout = holdout.merge(
    data[["Age", "Sex", "Risk"]],
    left_on="row_index",
    right_index=True,
    how="left",
    suffixes=("", "_original")
)

# Check that all holdout rows were matched
if holdout[["Age", "Sex", "Risk"]].isnull().any().any():
    raise ValueError("Some holdout rows could not be matched with the original dataset.")

# Calculate subgroup metrics
def calculate_metrics(group):
    actual = group["actual_risk_bad_1"]
    predicted = group["predicted_risk_bad_1"]

    tp = ((actual == 1) & (predicted == 1)).sum()
    tn = ((actual == 0) & (predicted == 0)).sum()
    fp = ((actual == 0) & (predicted == 1)).sum()
    fn = ((actual == 1) & (predicted == 0)).sum()

    accuracy = (tp + tn) / len(group)
    precision = tp / (tp + fp) if (tp + fp) else 0
    recall = tp / (tp + fn) if (tp + fn) else 0
    f1 = (
        2 * precision * recall / (precision + recall)
        if (precision + recall)
        else 0
    )

    return pd.Series({
        "Samples": len(group),
        "Actual Bad Rate": actual.mean(),
        "Predicted Bad Rate": predicted.mean(),
        "Mean Predicted Probability": group["predicted_probability_bad"].mean(),
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1": f1,
    })


# Sex fairness analysis
sex_results = (
    holdout.groupby("Sex")
    .apply(calculate_metrics, include_groups=False)
    .reset_index()
)

# Age groups
holdout["Age Group"] = pd.cut(
    holdout["Age"],
    bins=[-float("inf"), 29, 44, float("inf")],
    labels=["Young (<30)", "Middle (30-44)", "Older (45+)"]
)

# Age fairness analysis
age_results = (
    holdout.groupby("Age Group", observed=True)
    .apply(calculate_metrics, include_groups=False)
    .reset_index()
)

# Create output directory
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Save results
sex_results.to_csv(
    OUTPUT_DIR / "sex_fairness_holdout_results.csv",
    index=False
)

age_results.to_csv(
    OUTPUT_DIR / "age_fairness_holdout_results.csv",
    index=False
)

# Display results
print("\nIndependent Holdout Fairness Analysis")
print("\nSex subgroup results:")
print(sex_results.to_string(index=False))

print("\nAge subgroup results:")
print(age_results.to_string(index=False))

print(f"\nResults saved to: {OUTPUT_DIR}")