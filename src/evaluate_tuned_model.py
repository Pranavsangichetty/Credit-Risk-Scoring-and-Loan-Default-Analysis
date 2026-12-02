"""Evaluate the tuned Random Forest on the reserved validation partition."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split

from train_baseline import RANDOM_STATE, load_dataset


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("german_credit_data.csv"))
    parser.add_argument(
        "--model",
        type=Path,
        default=Path("outputs/day13_tuning/tuned_random_forest.joblib"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs/day14_validation"),
    )
    args = parser.parse_args()

    X, y = load_dataset(args.data)

    # Recreate the exact Day 13 split.
    X_development, X_test, y_development, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        stratify=y,
        random_state=RANDOM_STATE,
    )

    X_train, X_validation, y_train, y_validation = train_test_split(
        X_development,
        y_development,
        test_size=0.25,
        stratify=y_development,
        random_state=RANDOM_STATE,
    )

    model = joblib.load(args.model)

    probabilities = model.predict_proba(X_validation)[:, 1]

    # Keep the validation record index for error traceability.
    results = X_validation.copy()
    results.insert(0, "source_row_index", X_validation.index)
    results["actual_risk"] = y_validation.values
    results["actual_label"] = y_validation.map(
        {0: "good", 1: "bad"}
    ).values
    results["bad_probability"] = probabilities

    thresholds = [0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70]

    metric_rows = []
    confusion_rows = []

    for threshold in thresholds:
        predictions = (probabilities >= threshold).astype(int)

        tn, fp, fn, tp = confusion_matrix(
            y_validation,
            predictions,
            labels=[0, 1],
        ).ravel()

        metric_rows.append({
            "threshold": threshold,
            "accuracy": accuracy_score(y_validation, predictions),
            "balanced_accuracy": balanced_accuracy_score(
                y_validation, predictions
            ),
            "bad_precision": precision_score(
                y_validation, predictions, zero_division=0
            ),
            "bad_recall": recall_score(
                y_validation, predictions, zero_division=0
            ),
            "bad_f1": f1_score(
                y_validation, predictions, zero_division=0
            ),
            "roc_auc": roc_auc_score(y_validation, probabilities),
            "average_precision": average_precision_score(
                y_validation, probabilities
            ),
            "true_negative": int(tn),
            "false_positive": int(fp),
            "false_negative": int(fn),
            "true_positive": int(tp),
        })

        confusion_rows.append({
            "threshold": threshold,
            "true_negative_good": int(tn),
            "false_positive_good_predicted_bad": int(fp),
            "false_negative_bad_predicted_good": int(fn),
            "true_positive_bad": int(tp),
        })

    metrics = pd.DataFrame(metric_rows)
    confusion = pd.DataFrame(confusion_rows)

    # Use balanced accuracy as the primary threshold-selection criterion.
    # This is a validation-set choice, not a final test result.
    best_index = metrics["balanced_accuracy"].idxmax()
    selected_threshold = float(metrics.loc[best_index, "threshold"])

    selected_predictions = (
        probabilities >= selected_threshold
    ).astype(int)

    results["predicted_risk"] = selected_predictions
    results["predicted_label"] = pd.Series(
        selected_predictions, index=X_validation.index
    ).map({0: "good", 1: "bad"}).values

    results["error_type"] = np.select(
        [
            (y_validation.values == 0) & (selected_predictions == 1),
            (y_validation.values == 1) & (selected_predictions == 0),
        ],
        ["false_positive", "false_negative"],
        default="correct",
    )

    args.output.mkdir(parents=True, exist_ok=True)

    metrics.to_csv(args.output / "threshold_metrics.csv", index=False)
    confusion.to_csv(args.output / "confusion_matrices.csv", index=False)
    results.to_csv(args.output / "validation_predictions.csv", index=False)

    errors = results[results["error_type"] != "correct"].copy()
    errors.to_csv(args.output / "validation_errors.csv", index=False)

    selected_row = metrics.loc[best_index].to_dict()

    summary = {
        "model": "Tuned Random Forest",
        "validation_rows": int(len(X_validation)),
        "training_rows": int(len(X_train)),
        "reserved_test_rows": int(len(X_test)),
        "positive_class": "bad",
        "positive_class_mapping": 1,
        "threshold_candidates": thresholds,
        "threshold_selection_criterion": "highest validation balanced accuracy",
        "selected_threshold": selected_threshold,
        "selected_validation_metrics": {
            key: float(value)
            for key, value in selected_row.items()
        },
        "false_positive_count": int(
            (results["error_type"] == "false_positive").sum()
        ),
        "false_negative_count": int(
            (results["error_type"] == "false_negative").sum()
        ),
        "validation_roc_auc": float(
            roc_auc_score(y_validation, probabilities)
        ),
        "validation_average_precision": float(
            average_precision_score(y_validation, probabilities)
        ),
        "test_partition_used": False,
        "caveat": (
            "Threshold and metrics are exploratory validation results for "
            "the historical good/bad label. The final test partition remains "
            "untouched. The validation threshold is not an independently "
            "validated lending decision threshold."
        ),
    }

    with open(
        args.output / "validation_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=2)

    print("\n=== VALIDATION SUMMARY ===")
    print(json.dumps(summary, indent=2))

    print("\n=== THRESHOLD COMPARISON ===")
    print(metrics.round(4).to_string(index=False))

    print("\nSaved validation results to:", args.output)


if __name__ == "__main__":
    main()
