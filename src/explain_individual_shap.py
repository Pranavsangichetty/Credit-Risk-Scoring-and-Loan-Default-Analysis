"""Generate individual SHAP explanations for selected validation records."""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap

from sklearn.model_selection import train_test_split
from train_baseline import RANDOM_STATE, load_dataset


MODEL_PATH = Path("outputs/day13_tuning/tuned_random_forest.joblib")
OUTPUT_DIR = Path("outputs/day17_shap")
THRESHOLD = 0.55

SELECTED_ROWS = {
    254: "correct_good",
    557: "false_negative",
    646: "false_positive",
}


def main():
    X, y = load_dataset(Path("data/german_credit_data.csv"))

    X_development, X_test, y_development, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=RANDOM_STATE
    )
    X_train, X_validation, y_train, y_validation = train_test_split(
        X_development,
        y_development,
        test_size=0.25,
        stratify=y_development,
        random_state=RANDOM_STATE,
    )

    model = joblib.load(MODEL_PATH)
    preprocessor = model.named_steps["preprocess"]
    forest = model.named_steps["model"]

    explainer = shap.TreeExplainer(forest)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    summary_rows = []

    for row_index, case_name in SELECTED_ROWS.items():
        if row_index not in X_validation.index:
            raise ValueError(f"Row {row_index} is not in validation data")

        record = X_validation.loc[[row_index]]
        actual = int(y_validation.loc[row_index])

        transformed = preprocessor.transform(record)
        feature_names = preprocessor.get_feature_names_out()

        explanation = explainer(transformed)
        values = np.asarray(explanation.values)
        class_index = list(forest.classes_).index(1)

        if values.ndim == 3:
            shap_values = values[0, :, class_index]
            base_value = float(
                np.asarray(explanation.base_values)[0, class_index]
            )
        elif values.ndim == 2:
            shap_values = values[0]
            base_value = float(np.asarray(explanation.base_values).reshape(-1)[0])
        else:
            raise ValueError(f"Unexpected SHAP shape: {values.shape}")

        probability = float(model.predict_proba(record)[0, class_index])
        predicted = int(probability >= THRESHOLD)

        contributions = pd.DataFrame({
            "feature": feature_names,
            "shap_value_for_bad_class": shap_values,
            "absolute_shap": np.abs(shap_values),
        }).sort_values("absolute_shap", ascending=False)

        contributions.to_csv(
            OUTPUT_DIR / f"{case_name}_contributions.csv", index=False
        )

        local_explanation = shap.Explanation(
            values=shap_values,
            base_values=base_value,
            data=np.asarray(transformed.toarray()[0] if hasattr(transformed, "toarray") else transformed[0]).ravel(),
            feature_names=feature_names,
        )

        plt.figure()
        shap.plots.waterfall(
            local_explanation,
            max_display=12,
            show=False,
        )
        plt.tight_layout()
        plt.savefig(
            OUTPUT_DIR / f"{case_name}_waterfall.png",
            dpi=200,
            bbox_inches="tight",
        )
        plt.close()

        summary_rows.append({
            "source_row_index": row_index,
            "case": case_name,
            "actual_label": "bad" if actual == 1 else "good",
            "predicted_label": "bad" if predicted == 1 else "good",
            "bad_probability": probability,
            "threshold": THRESHOLD,
            "error_type": (
                "false_positive" if actual == 0 and predicted == 1
                else "false_negative" if actual == 1 and predicted == 0
                else "correct"
            ),
            "top_positive_feature": contributions.iloc[
                contributions["shap_value_for_bad_class"].argmax()
            ]["feature"],
            "top_negative_feature": contributions.iloc[
                contributions["shap_value_for_bad_class"].argmin()
            ]["feature"],
        })

    summary = pd.DataFrame(summary_rows)
    summary.to_csv(OUTPUT_DIR / "individual_explanation_summary.csv", index=False)

    print("\n=== DAY 17 INDIVIDUAL SHAP RESULTS ===")
    print("Training rows:", len(X_train))
    print("Validation rows:", len(X_validation))
    print("Reserved test rows:", len(X_test))
    print("Reserved test partition used: NO")
    print("\nSelected explanations:")
    print(summary.to_string(index=False))
    print("\nSaved artifacts:")
    for path in sorted(OUTPUT_DIR.iterdir()):
        print(path)


if __name__ == "__main__":
    main()
