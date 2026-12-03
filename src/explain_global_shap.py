"""Generate validation-only global SHAP explanations for the frozen model."""

from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap

from sklearn.model_selection import train_test_split
from train_baseline import RANDOM_STATE, load_dataset


MODEL_PATH = Path("outputs/day13_tuning/tuned_random_forest.joblib")
OUTPUT_DIR = Path("outputs/day16_shap")


def main():
    X, y = load_dataset(Path("data/german_credit_data.csv"))

    # Reproduce the exact Day 13 / Day 14 split.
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

    # Transform only validation records; do not access the test partition.
    X_validation_transformed = preprocessor.transform(X_validation)
    feature_names = preprocessor.get_feature_names_out()

    explainer = shap.TreeExplainer(forest)
    explanation = explainer(X_validation_transformed)

    values = np.asarray(explanation.values)
    bad_class_index = list(forest.classes_).index(1)

    if values.ndim == 3:
        bad_shap_values = values[:, :, bad_class_index]
        bad_base_values = np.asarray(explanation.base_values)[:, bad_class_index]
    elif values.ndim == 2:
        bad_shap_values = values
        bad_base_values = np.asarray(explanation.base_values)
    else:
        raise ValueError(f"Unexpected SHAP shape: {values.shape}")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    importance = pd.DataFrame({
        "feature": feature_names,
        "mean_absolute_shap": np.abs(bad_shap_values).mean(axis=0),
    }).sort_values("mean_absolute_shap", ascending=False)

    importance.to_csv(
        OUTPUT_DIR / "global_shap_importance.csv", index=False
    )

    np.save(
        OUTPUT_DIR / "validation_bad_class_shap_values.npy",
        bad_shap_values,
    )

    validation_metadata = X_validation.copy()
    validation_metadata.insert(0, "source_row_index", X_validation.index)
    validation_metadata["actual_risk"] = y_validation.values
    validation_metadata.to_csv(
        OUTPUT_DIR / "validation_records.csv", index=False
    )

    # Global bar plot.
    plt.figure()
    shap.summary_plot(
        bad_shap_values,
        X_validation_transformed,
        feature_names=feature_names,
        plot_type="bar",
        show=False,
        max_display=15,
    )
    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / "global_shap_bar.png",
        dpi=200,
        bbox_inches="tight",
    )
    plt.close()

    # Beeswarm plot showing direction and spread of SHAP contributions.
    plt.figure()
    shap.summary_plot(
        bad_shap_values,
        X_validation_transformed,
        feature_names=feature_names,
        show=False,
        max_display=15,
    )
    plt.tight_layout()
    plt.savefig(
        OUTPUT_DIR / "global_shap_summary.png",
        dpi=200,
        bbox_inches="tight",
    )
    plt.close()

    print("\n=== DAY 16 VALIDATION-ONLY SHAP ===")
    print("Training rows:", len(X_train))
    print("Validation rows:", len(X_validation))
    print("Reserved test rows:", len(X_test))
    print("Reserved test partition used: NO")
    print("Positive class:", forest.classes_[bad_class_index])
    print("SHAP matrix shape:", bad_shap_values.shape)

    print("\nTop 15 global features:")
    print(importance.head(15).to_string(index=False))

    print("\nSaved files:")
    for path in sorted(OUTPUT_DIR.iterdir()):
        print(path)


if __name__ == "__main__":
    main()
