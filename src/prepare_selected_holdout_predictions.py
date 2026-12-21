from pathlib import Path
import argparse
import json

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from run_final_evaluation import load_dataset, SEED

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "german_credit_data.csv"

EXPECTED_MODEL = "Random Forest"
EXPECTED_ROWS = 200


def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="outputs_repro")
    parser.add_argument("--expected-rows", type=int, default=EXPECTED_ROWS)
    return parser.parse_args()


def main():
    args = parse_args()
    output_dir = ROOT / args.output_dir

    prediction_path = output_dir / "final_holdout_predictions.csv"
    metrics_path = output_dir / "final_evaluation_metrics.json"

    if not prediction_path.is_file():
        raise FileNotFoundError(prediction_path)
    if not metrics_path.is_file():
        raise FileNotFoundError(metrics_path)

    predictions = pd.read_csv(prediction_path)
    with open(metrics_path, "r", encoding="utf-8") as file:
        metrics = json.load(file)

    required = [
        "row_index",
        "model",
        "actual_bad_1",
        "probability_bad",
        "predicted_bad_at_selected_threshold",
    ]
    missing_columns = [c for c in required if c not in predictions.columns]
    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    selected_model = metrics.get("selected_model_by_development_cv_pr_auc")
    if selected_model != EXPECTED_MODEL:
        raise ValueError(f"Unexpected selected model: {selected_model}")

    threshold = float(
        metrics["models"][selected_model]
        ["threshold_selection"]["selected_threshold"]
    )
    if not np.isfinite(threshold) or not 0 <= threshold <= 1:
        raise ValueError(f"Invalid threshold: {threshold}")

    selected = predictions[
        predictions["model"].astype(str).str.strip() == selected_model
    ].copy()

    if len(selected) != args.expected_rows:
        raise ValueError(
            f"Expected {args.expected_rows} rows; found {len(selected)}."
        )

    row_indices = pd.to_numeric(selected["row_index"], errors="coerce")
    if row_indices.isna().any():
        raise ValueError("Missing or invalid row indices.")
    row_values = row_indices.to_numpy(dtype=float)
    if not np.isfinite(row_values).all():
        raise ValueError("Non-finite row indices.")
    if not np.equal(row_values, np.floor(row_values)).all():
        raise ValueError("Non-integer row indices.")

    selected["row_index"] = row_indices.astype(int)
    if selected["row_index"].duplicated().any():
        raise ValueError("Duplicate row indices.")

    # Reconstruct the canonical 80/20 stratified holdout.
    _, features, target, _ = load_dataset(DATA_PATH)
    _, X_holdout, _, y_holdout = train_test_split(
        features,
        target,
        test_size=0.20,
        random_state=SEED,
        stratify=target,
    )

    expected_indices = X_holdout.index.to_numpy(dtype=int)
    actual_indices = selected["row_index"].to_numpy(dtype=int)

    if not np.array_equal(actual_indices, expected_indices):
        missing = sorted(set(expected_indices) - set(actual_indices))
        unexpected = sorted(set(actual_indices) - set(expected_indices))
        raise ValueError(
            f"Canonical holdout mismatch. Missing={missing}; "
            f"unexpected={unexpected}"
        )

    actual = pd.to_numeric(selected["actual_bad_1"], errors="coerce")
    probabilities = pd.to_numeric(
        selected["probability_bad"], errors="coerce"
    )
    predicted = pd.to_numeric(
        selected["predicted_bad_at_selected_threshold"], errors="coerce"
    )

    for name, values in [
        ("actual labels", actual),
        ("probabilities", probabilities),
        ("predicted labels", predicted),
    ]:
        if values.isna().any():
            raise ValueError(f"Invalid or missing {name}.")
        if not np.isfinite(values.to_numpy(dtype=float)).all():
            raise ValueError(f"Non-finite {name}.")

    if not actual.isin([0, 1]).all():
        raise ValueError("Actual labels must be binary 0/1.")
    if not predicted.isin([0, 1]).all():
        raise ValueError("Predicted labels must be binary 0/1.")
    if not probabilities.between(0, 1).all():
        raise ValueError("Probabilities must be in [0, 1].")

    if not np.array_equal(
        actual.to_numpy(dtype=int),
        y_holdout.to_numpy(dtype=int),
    ):
        raise ValueError("Actual labels do not match canonical holdout.")

    expected_predictions = (
        probabilities.to_numpy(dtype=float) >= threshold
    ).astype(int)
    if not np.array_equal(
        predicted.to_numpy(dtype=int), expected_predictions
    ):
        raise ValueError("Predicted labels disagree with threshold.")

    normalized = pd.DataFrame({
        "row_index": actual_indices,
        "actual_bad_1": actual.to_numpy(dtype=int),
        "predicted_probability_bad": probabilities.to_numpy(dtype=float),
        "predicted_bad_at_selected_threshold": predicted.to_numpy(dtype=int),
        "selected_model": "random_forest",
        "selected_threshold": threshold,
    })

    output_path = output_dir / "selected_holdout_predictions.csv"
    normalized.to_csv(output_path, index=False)

    print("Preparation and validation completed successfully.")
    print(f"Rows: {len(normalized)}")
    print(f"Model: {selected_model}")
    print(f"Threshold: {threshold}")
    print("Canonical holdout index match: passed")
    print("Actual-label alignment: passed")
    print("Probability and threshold consistency: passed")
    print(f"Saved: {output_path}")


if __name__ == "__main__":
    main()
