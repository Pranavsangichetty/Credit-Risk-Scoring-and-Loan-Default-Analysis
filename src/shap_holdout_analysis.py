
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap


ROOT = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT / "german_credit_data.csv"
MODEL_PATH = ROOT / "outputs" / "random_forest.joblib"
PREDICTIONS_PATH = ROOT / "outputs" / "final_holdout_predictions.csv"
OUTPUT_DIR = ROOT / "outputs" / "shap_holdout"

EXPECTED_HOLDOUT_ROWS = 200


def main():
    # Load original dataset
    data = pd.read_csv(DATA_PATH)
    data = data.loc[
        :, ~data.columns.astype(str).str.match(r"^Unnamed:")
    ].reset_index(drop=True)

    if "Risk" not in data.columns:
        raise ValueError("Risk target column is missing.")

    # Load canonical holdout predictions
    predictions = pd.read_csv(PREDICTIONS_PATH)

    required_columns = {
        "row_index",
        "actual_bad_1",
        "predicted_probability_bad",
        "predicted_bad_at_selected_threshold",
        "selected_model",
        "selected_threshold",
    }

    missing = required_columns - set(predictions.columns)
    if missing:
        raise ValueError(f"Missing prediction columns: {sorted(missing)}")

    if len(predictions) != EXPECTED_HOLDOUT_ROWS:
        raise ValueError(
            f"Expected {EXPECTED_HOLDOUT_ROWS} holdout rows, "
            f"found {len(predictions)}."
        )

    if predictions["row_index"].isna().any():
        raise ValueError("Missing holdout row indices.")

    if predictions["row_index"].duplicated().any():
        raise ValueError("Duplicate holdout row indices.")

    row_indices = predictions["row_index"].astype(int)

    if not row_indices.between(0, len(data) - 1).all():
        raise ValueError("Holdout row index outside dataset range.")

    if not predictions["selected_model"].eq("random_forest").all():
        raise ValueError("Holdout predictions do not use Random Forest.")

    if not predictions["selected_threshold"].nunique() == 1:
        raise ValueError("Inconsistent selected thresholds.")

    # Recover exactly the original holdout feature rows
    X = data.drop(columns=["Risk"]).iloc[row_indices].copy()
    X.index = row_indices

    actual = (
        data["Risk"]
        .map({"good": 0, "bad": 1})
        .iloc[row_indices]
        .to_numpy()
    )

    if pd.isna(actual).any():
        raise ValueError("Unexpected Risk target values.")

    if not np.array_equal(
        actual,
        predictions["actual_bad_1"].to_numpy()
    ):
        raise ValueError("Actual labels do not match holdout predictions.")

    # Load trained Random Forest pipeline
    model = joblib.load(MODEL_PATH)

    preprocessor = model.named_steps["preprocess"]
    classifier = model.named_steps["model"]

    # Transform only holdout feature rows
    X_transformed = preprocessor.transform(X)
    feature_names = preprocessor.get_feature_names_out()

    X_transformed = pd.DataFrame(
        X_transformed,
        columns=feature_names,
        index=X.index,
    )

    # Verify probabilities against canonical holdout predictions
    probabilities = model.predict_proba(X)[:, 1]

    if not np.allclose(
        probabilities,
        predictions["predicted_probability_bad"].to_numpy(),
        atol=1e-8,
    ):
        raise ValueError(
            "Recomputed probabilities do not match canonical predictions."
        )

    # Calculate SHAP values for holdout rows only
    explainer = shap.TreeExplainer(classifier)
    shap_values = explainer.shap_values(X_transformed)

    if isinstance(shap_values, list):
        shap_values = shap_values[1]
    elif getattr(shap_values, "ndim", None) == 3:
        shap_values = shap_values[:, :, 1]

    if shap_values.shape != X_transformed.shape:
        raise ValueError("Unexpected SHAP value dimensions.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Save holdout SHAP values
    shap_frame = pd.DataFrame(
        shap_values,
        columns=feature_names,
        index=X.index,
    )
    shap_frame.index.name = "row_index"
    shap_frame.to_csv(OUTPUT_DIR / "holdout_shap_values.csv")

    # Save mean absolute SHAP feature importance
    importance = pd.DataFrame({
        "feature": feature_names,
        "mean_abs_shap": np.abs(shap_values).mean(axis=0),
    }).sort_values("mean_abs_shap", ascending=False)

    importance.to_csv(
        OUTPUT_DIR / "holdout_shap_feature_importance.csv",
        index=False,
    )

    # SHAP summary plot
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
        OUTPUT_DIR / "holdout_shap_summary.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.close()

    # Record validation evidence
    validation = {
        "analysis": "Independent holdout SHAP",
        "rows": len(X),
        "selected_model": "random_forest",
        "selected_threshold": float(
            predictions["selected_threshold"].iloc[0]
        ),
        "row_index_validation": "passed",
        "duplicate_index_validation": "passed",
        "actual_label_validation": "passed",
        "prediction_probability_validation": "passed",
        "shap_shape": list(shap_values.shape),
    }

    import json

    with open(
        OUTPUT_DIR / "holdout_shap_validation.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(validation, file, indent=2)

    print("Independent holdout SHAP analysis completed.")
    print(f"Validated holdout rows: {len(X)}")
    print("\nTop 10 SHAP features:")
    print(importance.head(10).to_string(index=False))
    print(f"\nResults saved to: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
