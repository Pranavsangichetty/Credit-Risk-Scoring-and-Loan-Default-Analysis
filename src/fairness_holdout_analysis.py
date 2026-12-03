from pathlib import Path

import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
)


ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "german_credit_data.csv"
HOLDOUT_PATH = ROOT / "outputs" / "final_holdout_predictions.csv"
OUTPUT_DIR = ROOT / "outputs" / "fairness_holdout"

EXPECTED_HOLDOUT_FRACTION = 0.20


def validate_holdout_predictions(
    data: pd.DataFrame,
    holdout: pd.DataFrame,
) -> None:
    """Validate the final independent holdout prediction file."""

    required_columns = {
        "row_index",
        "actual_bad_1",
        "predicted_probability_bad",
        "predicted_bad_at_selected_threshold",
        "selected_model",
        "selected_threshold",
    }

    missing_columns = required_columns - set(
        holdout.columns
    )

    if missing_columns:
        raise ValueError(
            "Holdout file is missing required columns: "
            f"{sorted(missing_columns)}"
        )

    if holdout["row_index"].isna().any():
        raise ValueError(
            "Holdout validation failed: missing row_index values."
        )

    if holdout["row_index"].duplicated().any():
        raise ValueError(
            "Holdout validation failed: duplicate row_index values."
        )

    if not holdout["row_index"].isin(data.index).all():
        invalid_indices = holdout.loc[
            ~holdout["row_index"].isin(data.index),
            "row_index",
        ].tolist()

        raise ValueError(
            "Holdout validation failed: row_index values "
            f"not found in original dataset: {invalid_indices}"
        )

    expected_rows = int(
        round(
            len(data) * EXPECTED_HOLDOUT_FRACTION
        )
    )

    if len(holdout) != expected_rows:
        raise ValueError(
            "Holdout validation failed: unexpected row count "
            f"{len(holdout)}; expected {expected_rows}."
        )

    if holdout["actual_bad_1"].isna().any():
        raise ValueError(
            "Holdout validation failed: missing actual_bad_1 values."
        )

    if holdout[
        "predicted_bad_at_selected_threshold"
    ].isna().any():
        raise ValueError(
            "Holdout validation failed: missing predictions."
        )

    print("Holdout validation passed.")
    print(f"Holdout rows: {len(holdout)}")
    print(f"Expected rows: {expected_rows}")


def add_original_attributes(
    data: pd.DataFrame,
    holdout: pd.DataFrame,
) -> pd.DataFrame:
    """Safely attach Age, Sex and original Risk labels."""

    # Convert the original dataset index into a normal column.
    original = data[
        [
            "Age",
            "Sex",
            "Risk",
        ]
    ].copy()

    original = original.reset_index(
        drop=False
    )

    # The original index becomes row_index.
    original = original.rename(
        columns={
            original.columns[0]: "row_index"
        }
    )

    # Make sure row_index exists only as a column.
    original = original[
        [
            "row_index",
            "Age",
            "Sex",
            "Risk",
        ]
    ]

    merged = holdout.merge(
        original,
        on="row_index",
        how="left",
        validate="one_to_one",
    )

    if merged[
        [
            "Age",
            "Sex",
            "Risk",
        ]
    ].isnull().any().any():

        raise ValueError(
            "Holdout validation failed: some original "
            "Age/Sex/Risk values could not be matched."
        )

    # Convert original Risk labels to the same numeric mapping
    # used by train_baseline.py:
    # good = 0, bad = 1.
    original_risk_numeric = (
        merged["Risk"]
        .astype(str)
        .str.strip()
        .str.lower()
        .map(
            {
                "good": 0,
                "bad": 1,
            }
        )
    )

    if original_risk_numeric.isna().any():
        raise ValueError(
            "Original Risk column contains unexpected labels."
        )

    # Confirm that the actual label in the final holdout file
    # agrees with the original dataset.
    if (
        original_risk_numeric.astype(int)
        != merged["actual_bad_1"].astype(int)
    ).any():

        raise ValueError(
            "Holdout validation failed: actual_bad_1 "
            "does not match the original Risk label."
        )

    merged = merged.drop(
        columns=["Risk"]
    )

    return merged


def calculate_group_metrics(
    frame: pd.DataFrame,
    group_column: str,
) -> pd.DataFrame:
    """Calculate fairness diagnostics for each subgroup."""

    rows = []

    for group_value, group in frame.groupby(
        group_column,
        dropna=False,
    ):
        y_true = group[
            "actual_bad_1"
        ].astype(int)

        y_pred = group[
            "predicted_bad_at_selected_threshold"
        ].astype(int)

        rows.append(
            {
                group_column: group_value,
                "Samples": int(len(group)),
                "Actual Bad Rate": float(
                    y_true.mean()
                ),
                "Predicted Bad Rate": float(
                    y_pred.mean()
                ),
                "Mean Predicted Probability": float(
                    group[
                        "predicted_probability_bad"
                    ].mean()
                ),
                "Accuracy": float(
                    accuracy_score(
                        y_true,
                        y_pred,
                    )
                ),
                "Precision": float(
                    precision_score(
                        y_true,
                        y_pred,
                        zero_division=0,
                    )
                ),
                "Recall": float(
                    recall_score(
                        y_true,
                        y_pred,
                        zero_division=0,
                    )
                ),
                "F1": float(
                    f1_score(
                        y_true,
                        y_pred,
                        zero_division=0,
                    )
                ),
            }
        )

    return pd.DataFrame(rows)


def create_age_band(age):
    """Create predefined age groups for subgroup diagnostics."""

    if age < 30:
        return "Young (<30)"

    if age < 45:
        return "Middle (30-44)"

    return "Older (45+)"


def main() -> None:

    # ---------------------------------------------------------------
    # 1. Check required files.
    # ---------------------------------------------------------------

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    if not HOLDOUT_PATH.exists():
        raise FileNotFoundError(
            "Final holdout predictions not found: "
            f"{HOLDOUT_PATH}\n"
            "Run src/train_baseline.py first."
        )

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    # ---------------------------------------------------------------
    # 2. Load original dataset.
    # ---------------------------------------------------------------

    data = pd.read_csv(
        DATA_PATH
    )

    # Remove exported index columns such as Unnamed: 0.
    data = data.loc[
        :,
        ~data.columns.astype(str).str.match(
            r"^Unnamed:"
        ),
    ]

    # Keep the original row positions because train_baseline.py
    # stores X_test.index as row_index.
    data = data.reset_index(
        drop=False
    )

    data = data.rename(
        columns={
            "index": "row_index"
        }
    )

    # ---------------------------------------------------------------
    # 3. Load final holdout predictions.
    # ---------------------------------------------------------------

    holdout = pd.read_csv(
        HOLDOUT_PATH
    )

    # ---------------------------------------------------------------
    # 4. Validate final holdout.
    # ---------------------------------------------------------------

    indexed_data = data.set_index(
        "row_index"
    )

    validate_holdout_predictions(
        indexed_data,
        holdout,
    )

    # ---------------------------------------------------------------
    # 5. Safely join Age, Sex and original Risk.
    # ---------------------------------------------------------------

    analysis_data = add_original_attributes(
        indexed_data,
        holdout,
    )

    # ---------------------------------------------------------------
    # 6. Verify selected model and threshold.
    # ---------------------------------------------------------------

    selected_models = (
        analysis_data[
            "selected_model"
        ]
        .dropna()
        .astype(str)
        .unique()
    )

    selected_thresholds = (
        analysis_data[
            "selected_threshold"
        ]
        .dropna()
        .astype(float)
        .unique()
    )

    if len(selected_models) != 1:
        raise ValueError(
            "Expected exactly one selected model "
            "in final holdout predictions."
        )

    if len(selected_thresholds) != 1:
        raise ValueError(
            "Expected exactly one selected threshold "
            "in final holdout predictions."
        )

    selected_model = selected_models[0]
    selected_threshold = selected_thresholds[0]

    # ---------------------------------------------------------------
    # 7. Sex fairness diagnostics.
    # ---------------------------------------------------------------

    sex_results = calculate_group_metrics(
        analysis_data,
        "Sex",
    )

    sex_output = (
        OUTPUT_DIR
        / "sex_fairness_holdout_results.csv"
    )

    sex_results.to_csv(
        sex_output,
        index=False,
    )

    # ---------------------------------------------------------------
    # 8. Age-band fairness diagnostics.
    # ---------------------------------------------------------------

    analysis_data["Age Band"] = (
        analysis_data["Age"]
        .apply(create_age_band)
    )

    age_results = calculate_group_metrics(
        analysis_data,
        "Age Band",
    )

    age_output = (
        OUTPUT_DIR
        / "age_fairness_holdout_results.csv"
    )

    age_results.to_csv(
        age_output,
        index=False,
    )

    # ---------------------------------------------------------------
    # 9. Save the exact fairness-analysis input.
    # ---------------------------------------------------------------

    analysis_output = (
        OUTPUT_DIR
        / "final_holdout_fairness_input.csv"
    )

    analysis_data.to_csv(
        analysis_output,
        index=False,
    )

    # ---------------------------------------------------------------
    # 10. Console summary.
    # ---------------------------------------------------------------

    print()
    print(
        "Independent Holdout Fairness Analysis"
    )
    print()

    print(
        f"Selected model: {selected_model}"
    )

    print(
        f"Selected threshold: {selected_threshold}"
    )

    print(
        f"Holdout rows: {len(analysis_data)}"
    )

    print()

    print(
        "Sex subgroup results:"
    )

    print(
        sex_results.to_string(
            index=False
        )
    )

    print()

    print(
        "Age subgroup results:"
    )

    print(
        age_results.to_string(
            index=False
        )
    )

    print()

    print(
        "Outputs written:"
    )

    print(
        f"- {sex_output}"
    )

    print(
        f"- {age_output}"
    )

    print(
        f"- {analysis_output}"
    )

    print()

    print(
        "Important: subgroup results are diagnostic "
        "fairness evidence on the independent holdout. "
        "They do not establish legal fairness or "
        "absence of bias."
    )


if __name__ == "__main__":
    main()