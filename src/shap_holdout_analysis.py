from pathlib import Path
import argparse
import json
import sys

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from run_final_evaluation import load_dataset, SEED

DATA_PATH = ROOT / "german_credit_data.csv"
DEFAULT_OUTPUT_DIR = "outputs_repro"
EXPECTED_HOLDOUT_ROWS = 200


def require_binary(values, name):
    numeric = pd.to_numeric(pd.Series(values), errors="coerce")
    if numeric.isna().any() or not numeric.isin([0, 1]).all():
        raise ValueError(f"{name} must contain only binary 0/1 values.")
    return numeric.to_numpy(dtype=int)


def main():
    parser = argparse.ArgumentParser(
        description="Run canonical independent holdout SHAP analysis."
    )
    parser.add_argument("--output-dir", default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()

    output_dir = (ROOT / args.output_dir).resolve()
    model_path = output_dir / "random_forest.joblib"
    predictions_path = output_dir / "selected_holdout_predictions.csv"
    shap_output_dir = output_dir / "shap_holdout"

    if not model_path.is_file():
        raise FileNotFoundError(f"Model not found: {model_path}")
    if not predictions_path.is_file():
        raise FileNotFoundError(f"Predictions not found: {predictions_path}")

    # Reconstruct the canonical dataset and holdout.
    frame, features, target, _ = load_dataset(DATA_PATH)
    _, X_holdout, _, y_holdout = train_test_split(
        features,
        target,
        test_size=0.20,
        random_state=SEED,
        stratify=target,
    )

    if len(X_holdout) != EXPECTED_HOLDOUT_ROWS:
        raise ValueError(
            f"Expected {EXPECTED_HOLDOUT_ROWS} canonical holdout rows; "
            f"found {len(X_holdout)}."
        )

    predictions = pd.read_csv(predictions_path)
    required = {
        "row_index",
        "actual_bad_1",
        "predicted_probability_bad",
        "predicted_bad_at_selected_threshold",
        "selected_model",
        "selected_threshold",
    }
    missing = required - set(predictions.columns)
    if missing:
        raise ValueError(f"Missing prediction columns: {sorted(missing)}")

    if len(predictions) != EXPECTED_HOLDOUT_ROWS:
        raise ValueError(
            f"Expected {EXPECTED_HOLDOUT_ROWS} prediction rows; "
            f"found {len(predictions)}."
        )

    # Validate row indices before converting to integers.
    raw_indices = pd.to_numeric(predictions["row_index"], errors="coerce")
    if raw_indices.isna().any() or not np.isfinite(raw_indices).all():
        raise ValueError("Row indices must be finite numeric values.")
    if not np.equal(raw_indices, np.floor(raw_indices)).all():
        raise ValueError("Row indices must be integers.")

    row_indices = raw_indices.to_numpy(dtype=int)
    if len(np.unique(row_indices)) != EXPECTED_HOLDOUT_ROWS:
        raise ValueError("Duplicate holdout row indices.")

    canonical_indices = X_holdout.index.to_numpy(dtype=int)
    if not np.array_equal(row_indices, canonical_indices):
        raise ValueError("Prediction indices do not match canonical holdout order.")

    if not predictions["selected_model"].astype(str).str.lower().eq(
        "random_forest"
    ).all():
        raise ValueError("Predictions must all use random_forest.")

    thresholds = pd.to_numeric(
        predictions["selected_threshold"], errors="coerce"
    ).to_numpy(dtype=float)

    if not np.isfinite(thresholds).all():
        raise ValueError("Selected thresholds must be finite.")
    if not np.all((thresholds >= 0) & (thresholds <= 1)):
        raise ValueError("Selected thresholds must be between 0 and 1.")
    if not np.allclose(thresholds, thresholds[0], rtol=0, atol=0):
        raise ValueError("Inconsistent selected thresholds.")

    threshold = float(thresholds[0])

    actual = require_binary(
        predictions["actual_bad_1"], "Actual labels"
    )
    canonical_actual = y_holdout.to_numpy(dtype=int)
    if not np.array_equal(actual, canonical_actual):
        raise ValueError("Actual labels do not match canonical holdout labels.")

    probabilities = pd.to_numeric(
        predictions["predicted_probability_bad"], errors="coerce"
    ).to_numpy(dtype=float)
    if not np.isfinite(probabilities).all():
        raise ValueError("Prediction probabilities must be finite.")
    if not np.all((probabilities >= 0) & (probabilities <= 1)):
        raise ValueError("Prediction probabilities must be between 0 and 1.")

    predicted = require_binary(
        predictions["predicted_bad_at_selected_threshold"],
        "Predicted labels",
    )
    expected_predicted = (probabilities >= threshold).astype(int)
    if not np.array_equal(predicted, expected_predicted):
        raise ValueError("Predicted labels do not match the selected threshold.")

    # Recover original holdout feature rows using canonical indices.
    X = features.loc[canonical_indices].copy()
    model = joblib.load(model_path)

    if not hasattr(model, "named_steps"):
        raise ValueError("Saved model is not the expected sklearn pipeline.")
    if not {"preprocess", "model"}.issubset(model.named_steps):
        raise ValueError("Pipeline must contain preprocess and model steps.")

    preprocessor = model.named_steps["preprocess"]
    classifier = model.named_steps["model"]

    X_transformed = preprocessor.transform(X)
    feature_names = preprocessor.get_feature_names_out()
    X_transformed = pd.DataFrame(
        X_transformed,
        columns=feature_names,
        index=canonical_indices,
    )

    recomputed_probabilities = model.predict_proba(X)[:, 1]
    if not np.isfinite(recomputed_probabilities).all():
        raise ValueError("Recomputed model probabilities are not finite.")
    if not np.allclose(
        recomputed_probabilities,
        probabilities,
        rtol=1e-10,
        atol=1e-12,
    ):
        raise ValueError(
            "Recomputed probabilities do not match canonical predictions."
        )

    # Calculate SHAP values for the independent holdout only.
    explainer = shap.TreeExplainer(classifier)
    shap_values = explainer.shap_values(X_transformed)

    if isinstance(shap_values, list):
        shap_values = shap_values[1]
    elif getattr(shap_values, "ndim", None) == 3:
        shap_values = shap_values[:, :, 1]

    shap_values = np.asarray(shap_values)
    if shap_values.shape != X_transformed.shape:
        raise ValueError("Unexpected SHAP value dimensions.")
    if not np.isfinite(shap_values).all():
        raise ValueError("SHAP values contain NaN or infinite values.")

    shap_output_dir.mkdir(parents=True, exist_ok=True)

    shap_frame = pd.DataFrame(
        shap_values,
        columns=feature_names,
        index=canonical_indices,
    )
    shap_frame.index.name = "row_index"
    shap_frame.to_csv(shap_output_dir / "holdout_shap_values.csv")

    importance = pd.DataFrame({
        "feature": feature_names,
        "mean_abs_shap": np.abs(shap_values).mean(axis=0),
    }).sort_values("mean_abs_shap", ascending=False)

    importance.to_csv(
        shap_output_dir / "holdout_shap_feature_importance.csv",
        index=False,
    )

    plt.figure()
    shap.summary_plot(
        shap_values,
        X_transformed,
        max_display=15,
        show=False,
    )
    plt.title("Random Forest SHAP Summary - Independent Holdout")
    plt.tight_layout()
    plt.savefig(
        shap_output_dir / "holdout_shap_summary.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()

    validation = {
        "analysis": "Canonical independent holdout SHAP",
        "rows": len(X),
        "transformed_features": len(feature_names),
        "selected_model": "random_forest",
        "selected_threshold": threshold,
        "canonical_holdout_index_validation": "passed",
        "duplicate_index_validation": "passed",
        "actual_label_validation": "passed",
        "predicted_label_threshold_validation": "passed",
        "probability_validation": "passed",
        "shap_shape_validation": "passed",
        "shap_finite_value_validation": "passed",
        "shap_shape": list(shap_values.shape),
    }

    with open(
        shap_output_dir / "holdout_shap_validation.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(validation, file, indent=2)

    print("Independent holdout SHAP analysis completed.")
    print(f"Validated holdout rows: {len(X)}")
    print(f"Transformed features: {len(feature_names)}")
    print("\nTop 10 SHAP features:")
    print(importance.head(10).to_string(index=False))
    print(f"\nResults saved to: {shap_output_dir}")


if __name__ == "__main__":
    main()
