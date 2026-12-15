from argparse import ArgumentParser
from pathlib import Path
import json
import sys

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "german_credit_data.csv"

sys.path.insert(0, str(ROOT / "src"))
from run_final_evaluation import load_dataset, SEED

EXPECTED_HOLDOUT_FRACTION = 0.20
PROBABILITY_ATOL = 1e-12


def require_binary(series, name):
    values = pd.to_numeric(series, errors="coerce")

    if values.isna().any() or not np.isfinite(values).all():
        raise ValueError(f"{name} contains missing or non-finite values.")

    if not values.isin([0, 1]).all():
        raise ValueError(f"{name} must contain only 0 and 1.")

    return values.astype(int)


def validate_holdout_predictions(
    holdout,
    expected_indices,
    expected_actual,
    expected_model,
    expected_threshold,
):
    required = {
        "row_index",
        "actual_bad_1",
        "predicted_probability_bad",
        "predicted_bad_at_selected_threshold",
        "selected_model",
        "selected_threshold",
    }

    missing = required - set(holdout.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    row_indices = pd.to_numeric(
        holdout["row_index"], errors="coerce"
    )

    if row_indices.isna().any() or not np.isfinite(row_indices).all():
        raise ValueError("Invalid or non-finite row_index values.")

    if not np.equal(row_indices, np.floor(row_indices)).all():
        raise ValueError("row_index must contain integer values.")

    row_indices = row_indices.astype(int)

    if row_indices.duplicated().any():
        raise ValueError("Duplicate row_index values.")

    if row_indices.tolist() != list(expected_indices):
        raise ValueError(
            "Holdout row indices do not exactly match the canonical "
            "200-row holdout in the expected order."
        )

    if len(holdout) != len(expected_indices):
        raise ValueError("Unexpected holdout row count.")

    actual = require_binary(holdout["actual_bad_1"], "actual_bad_1")
    predicted = require_binary(
        holdout["predicted_bad_at_selected_threshold"],
        "predicted_bad_at_selected_threshold",
    )

    expected_actual = np.asarray(expected_actual, dtype=int)

    if not np.array_equal(actual.to_numpy(), expected_actual):
        raise ValueError("Actual labels do not match canonical holdout labels.")

    probabilities = pd.to_numeric(
        holdout["predicted_probability_bad"], errors="coerce"
    ).to_numpy(dtype=float)

    if not np.isfinite(probabilities).all():
        raise ValueError("Probabilities contain non-finite values.")

    if ((probabilities < 0) | (probabilities > 1)).any():
        raise ValueError("Probabilities must be between 0 and 1.")

    models = (
        holdout["selected_model"]
        .astype(str)
        .str.strip()
        .str.lower()
        .unique()
    )

    expected_model_normalized = (
        expected_model.strip().lower().replace("_", " ")
    )

    if (
        len(models) != 1
        or models[0].replace("_", " ") != expected_model_normalized
    ):
        raise ValueError(
            f"Selected model mismatch. Expected {expected_model}; "
            f"found {models.tolist()}."
        )

    thresholds = pd.to_numeric(
        holdout["selected_threshold"], errors="coerce"
    ).to_numpy(dtype=float)

    if not np.isfinite(thresholds).all():
        raise ValueError("Threshold contains non-finite values.")

    if ((thresholds < 0) | (thresholds > 1)).any():
        raise ValueError("Threshold must be between 0 and 1.")

    if not np.allclose(
        thresholds, expected_threshold, rtol=0, atol=PROBABILITY_ATOL
    ):
        raise ValueError("Threshold does not match canonical evaluation.")

    expected_predictions = (
        probabilities >= expected_threshold
    ).astype(int)

    if not np.array_equal(predicted.to_numpy(), expected_predictions):
        raise ValueError(
            "Predicted labels are inconsistent with probabilities "
            "and the canonical threshold."
        )

    print("Canonical holdout validation passed.")
    print(f"Holdout rows: {len(holdout)}")
    print("Row-index order: passed")
    print("Actual-label alignment: passed")
    print("Probability validation: passed")
    print("Selected model and threshold: passed")
    print("Prediction-threshold consistency: passed")


def add_original_attributes(frame, holdout):
    if not {"Age", "Sex"}.issubset(frame.columns):
        raise ValueError("Dataset must contain Age and Sex columns.")

    attributes = frame.loc[
        holdout["row_index"].astype(int).tolist(),
        ["Age", "Sex"],
    ].copy()

    if attributes[["Age", "Sex"]].isnull().any().any():
        raise ValueError("Age or Sex is missing for holdout records.")

    result = holdout.copy().reset_index(drop=True)
    attributes = attributes.reset_index(drop=True)

    result["Age"] = pd.to_numeric(attributes["Age"], errors="coerce")
    result["Sex"] = attributes["Sex"].astype(str)

    if result["Age"].isna().any() or not np.isfinite(result["Age"]).all():
        raise ValueError("Age contains invalid values.")

    return result


def calculate_group_metrics(frame, group_column):
    rows = []

    for group_value, group in frame.groupby(
        group_column, dropna=False
    ):
        y_true = group["actual_bad_1"].astype(int)
        y_pred = group[
            "predicted_bad_at_selected_threshold"
        ].astype(int)

        rows.append({
            group_column: group_value,
            "Samples": int(len(group)),
            "Actual Bad Rate": float(y_true.mean()),
            "Predicted Bad Rate": float(y_pred.mean()),
            "Mean Predicted Probability": float(
                group["predicted_probability_bad"].mean()
            ),
            "Accuracy": float(accuracy_score(y_true, y_pred)),
            "Precision": float(
                precision_score(y_true, y_pred, zero_division=0)
            ),
            "Recall": float(
                recall_score(y_true, y_pred, zero_division=0)
            ),
            "F1": float(f1_score(y_true, y_pred, zero_division=0)),
        })

    return pd.DataFrame(rows)


def create_age_band(age):
    if age < 30:
        return "Young (<30)"
    if age < 45:
        return "Middle (30-44)"
    return "Older (45+)"


def parse_args():
    parser = ArgumentParser(
        description="Canonical independent holdout fairness diagnostics."
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=ROOT / "outputs_repro",
        help="Directory containing selected_holdout_predictions.csv "
             "and canonical evaluation outputs.",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    output_root = args.output_dir.resolve()

    holdout_path = output_root / "selected_holdout_predictions.csv"
    metrics_path = output_root / "final_evaluation_metrics.json"
    output_dir = output_root / "fairness_holdout"

    for path in (DATA_PATH, holdout_path, metrics_path):
        if not path.is_file():
            raise FileNotFoundError(f"Required file not found: {path}")

    frame, features, target, _ = load_dataset(DATA_PATH)

    _, X_holdout, _, y_holdout = train_test_split(
        features,
        target,
        test_size=EXPECTED_HOLDOUT_FRACTION,
        random_state=SEED,
        stratify=target,
    )

    expected_indices = X_holdout.index.tolist()

    metrics = json.loads(metrics_path.read_text(encoding="utf-8"))

    expected_model = metrics.get("selected_model_by_development_cv_pr_auc")
    if not expected_model:
        raise ValueError("Canonical selected model is missing from metrics JSON.")

    model_metrics = metrics.get("models", {}).get(expected_model)
    if model_metrics is None:
        raise ValueError("Selected model details are missing from metrics JSON.")

    expected_threshold = model_metrics.get(
        "threshold_selection", {}
    ).get("selected_threshold")

    if expected_threshold is None:
        raise ValueError("Canonical selected threshold is missing.")

    expected_threshold = float(expected_threshold)

    if not np.isfinite(expected_threshold) or not 0 <= expected_threshold <= 1:
        raise ValueError("Canonical threshold is invalid.")

    holdout = pd.read_csv(holdout_path)

    validate_holdout_predictions(
        holdout,
        expected_indices,
        y_holdout.to_numpy(),
        expected_model,
        expected_threshold,
    )

    analysis_data = add_original_attributes(frame, holdout)

    output_dir.mkdir(parents=True, exist_ok=True)

    sex_results = calculate_group_metrics(analysis_data, "Sex")
    sex_output = output_dir / "sex_fairness_holdout_results.csv"
    sex_results.to_csv(sex_output, index=False)

    analysis_data["Age Band"] = analysis_data["Age"].apply(create_age_band)
    age_results = calculate_group_metrics(analysis_data, "Age Band")
    age_output = output_dir / "age_fairness_holdout_results.csv"
    age_results.to_csv(age_output, index=False)

    analysis_output = output_dir / "final_holdout_fairness_input.csv"
    analysis_data.to_csv(analysis_output, index=False)

    print()
    print("Independent Holdout Fairness Analysis")
    print()
    print(f"Selected model: {expected_model}")
    print(f"Selected threshold: {expected_threshold}")
    print(f"Holdout rows: {len(analysis_data)}")
    print()

    print("Sex subgroup results:")
    print(sex_results.to_string(index=False))
    print()

    print("Age subgroup results:")
    print(age_results.to_string(index=False))
    print()

    print("Outputs written:")
    print(f"- {sex_output}")
    print(f"- {age_output}")
    print(f"- {analysis_output}")
    print()
    print(
        "Important: subgroup results are diagnostic evidence only. "
        "They do not establish legal fairness or absence of bias."
    )


if __name__ == "__main__":
    main()
