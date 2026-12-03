"""Train and evaluate baseline classifiers for the German Credit risk label.

Model selection is performed using 5-fold stratified cross-validation on the
development set. The untouched 20% holdout is used only for final evaluation.

Run from the repository root:
    python -m pip install -r requirements.txt
    python src/train_baseline.py --data german_credit_data.csv

The target is the supplied historical good/bad label, not a directly observed
future-default outcome. Metrics are written to outputs/ and are not hard-coded.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import (
    StratifiedKFold,
    cross_val_predict,
    train_test_split,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


ROOT = Path(__file__).resolve().parents[1]
TARGET = "Risk"
RANDOM_STATE = 42
HOLDOUT_SIZE = 0.20
SELECTED_THRESHOLD = 0.50


def load_dataset(path: Path) -> tuple[pd.DataFrame, pd.Series]:
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    data = pd.read_csv(path)

    # Drop common exported index columns; they are identifiers, not predictors.
    data = data.loc[
        :, ~data.columns.astype(str).str.match(r"^Unnamed:")
    ]

    if TARGET not in data.columns:
        raise ValueError(f"Required target column {TARGET!r} is missing.")

    data = data.dropna(subset=[TARGET]).copy()

    target = (
        data.pop(TARGET)
        .astype(str)
        .str.strip()
        .str.lower()
    )

    mapping = {
        "good": 0,
        "bad": 1,
    }

    unexpected = sorted(
        set(target.unique()) - set(mapping)
    )

    if unexpected:
        raise ValueError(
            f"Unexpected target labels: {unexpected}; expected good/bad."
        )

    y = target.map(mapping).astype(int)

    if y.nunique() != 2:
        raise ValueError(
            "Both good and bad classes are required for evaluation."
        )

    return data, y


def build_pipeline(
    X: pd.DataFrame,
    estimator,
) -> Pipeline:
    numeric = X.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical = [
        c for c in X.columns
        if c not in numeric
    ]

    transformers = []

    if numeric:
        numeric_pipe = Pipeline(
            steps=[
                (
                    "imputer",
                    SimpleImputer(strategy="median"),
                ),
                (
                    "scaler",
                    StandardScaler(),
                ),
            ]
        )

        transformers.append(
            (
                "numeric",
                numeric_pipe,
                numeric,
            )
        )

    if categorical:
        categorical_pipe = Pipeline(
            steps=[
                # Keep missing category information explicit rather than
                # treating an unknown account balance as a zero balance.
                (
                    "imputer",
                    SimpleImputer(
                        strategy="constant",
                        fill_value="Unknown",
                    ),
                ),
                (
                    "onehot",
                    OneHotEncoder(
                        handle_unknown="ignore"
                    ),
                ),
            ]
        )

        transformers.append(
            (
                "categorical",
                categorical_pipe,
                categorical,
            )
        )

    preprocessor = ColumnTransformer(
        transformers=transformers,
        remainder="drop",
    )

    return Pipeline(
        steps=[
            (
                "preprocess",
                preprocessor,
            ),
            (
                "model",
                estimator,
            ),
        ]
    )


def evaluate(
    name: str,
    model: Pipeline,
    X_test: pd.DataFrame,
    y_test: pd.Series,
) -> dict:

    predicted = model.predict(X_test)

    probabilities = model.predict_proba(
        X_test
    )[:, 1]

    return {
        "model": name,
        "threshold": SELECTED_THRESHOLD,
        "accuracy": float(
            accuracy_score(
                y_test,
                predicted,
            )
        ),
        "balanced_accuracy": float(
            balanced_accuracy_score(
                y_test,
                predicted,
            )
        ),
        "bad_precision": float(
            precision_score(
                y_test,
                predicted,
                zero_division=0,
            )
        ),
        "bad_recall": float(
            recall_score(
                y_test,
                predicted,
                zero_division=0,
            )
        ),
        "bad_f1": float(
            f1_score(
                y_test,
                predicted,
                zero_division=0,
            )
        ),
        "roc_auc": float(
            roc_auc_score(
                y_test,
                probabilities,
            )
        ),
        "pr_auc_average_precision": float(
            average_precision_score(
                y_test,
                probabilities,
            )
        ),
        "confusion_matrix_labels_0_good_1_bad": (
            confusion_matrix(
                y_test,
                predicted,
                labels=[0, 1],
            ).tolist()
        ),
        "classification_report": (
            classification_report(
                y_test,
                predicted,
                labels=[0, 1],
                target_names=["good", "bad"],
                output_dict=True,
                zero_division=0,
            )
        ),
    }


def main() -> None:

    parser = argparse.ArgumentParser(
        description=__doc__
    )

    parser.add_argument(
        "--data",
        type=Path,
        default=ROOT / "german_credit_data.csv",
    )

    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "outputs",
    )

    args = parser.parse_args()

    X, y = load_dataset(args.data)

    # ------------------------------------------------------------------
    # 1. Create development set and untouched holdout.
    # ------------------------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=HOLDOUT_SIZE,
        random_state=RANDOM_STATE,
        stratify=y,
    )

    # ------------------------------------------------------------------
    # 2. Define candidate models.
    # ------------------------------------------------------------------

    candidates = {
        "logistic_regression": LogisticRegression(
            max_iter=2000,
            class_weight="balanced",
            random_state=RANDOM_STATE,
        ),
        "random_forest": RandomForestClassifier(
            n_estimators=400,
            min_samples_leaf=3,
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
    }

    args.output.mkdir(
        parents=True,
        exist_ok=True,
    )

    # ------------------------------------------------------------------
    # 3. Development-set 5-fold CV.
    #
    # IMPORTANT:
    # Model selection happens here, before touching the holdout.
    # ------------------------------------------------------------------

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=RANDOM_STATE,
    )

    cv_results = {}

    for name, estimator in candidates.items():

        cv_pipeline = build_pipeline(
            X_train,
            estimator,
        )

        cv_probabilities = cross_val_predict(
            cv_pipeline,
            X_train,
            y_train,
            cv=cv,
            method="predict_proba",
            n_jobs=-1,
        )[:, 1]

        cv_predictions = (
            cv_probabilities >= SELECTED_THRESHOLD
        ).astype(int)

        cv_results[name] = {
            "roc_auc": float(
                roc_auc_score(
                    y_train,
                    cv_probabilities,
                )
            ),
            "pr_auc_average_precision": float(
                average_precision_score(
                    y_train,
                    cv_probabilities,
                )
            ),
            "threshold": SELECTED_THRESHOLD,
            "precision_bad": float(
                precision_score(
                    y_train,
                    cv_predictions,
                    zero_division=0,
                )
            ),
            "recall_bad": float(
                recall_score(
                    y_train,
                    cv_predictions,
                    zero_division=0,
                )
            ),
            "f1_bad": float(
                f1_score(
                    y_train,
                    cv_predictions,
                    zero_division=0,
                )
            ),
            "balanced_accuracy": float(
                balanced_accuracy_score(
                    y_train,
                    cv_predictions,
                )
            ),
        }

    # Select model using development-set CV PR-AUC ONLY.
    best_name = max(
        cv_results,
        key=lambda name:
        cv_results[name]["pr_auc_average_precision"],
    )

    # ------------------------------------------------------------------
    # 4. Train both candidate models on development data.
    # ------------------------------------------------------------------

    fitted = {}

    for name, estimator in candidates.items():

        pipeline = build_pipeline(
            X_train,
            estimator,
        )

        pipeline.fit(
            X_train,
            y_train,
        )

        fitted[name] = pipeline

        # These are descriptive holdout metrics for both candidates.
        # They are NOT used for model selection.
        holdout_metrics = evaluate(
            name,
            pipeline,
            X_test,
            y_test,
        )

        holdout_metrics["selection_status"] = (
            "selected"
            if name == best_name
            else "candidate"
        )

        holdout_metrics["model_selection_note"] = (
            "Model selection was performed using development-set "
            "5-fold CV PR-AUC. Holdout metrics were not used for "
            "model selection."
        )

        # Keep metrics for the final summary.
        if name == best_name:
            selected_holdout_metrics = holdout_metrics

        # Save model artifacts.
        joblib.dump(
            pipeline,
            args.output / f"{name}.joblib",
        )

    # ------------------------------------------------------------------
    # 5. Final untouched holdout predictions.
    # ------------------------------------------------------------------

    best_model = fitted[best_name]

    holdout_probabilities = (
        best_model.predict_proba(X_test)[:, 1]
    )

    holdout_predictions = (
        holdout_probabilities >= SELECTED_THRESHOLD
    ).astype(int)

    final_predictions = pd.DataFrame(
        {
            "row_index": X_test.index,
            "actual_bad_1": y_test.to_numpy(),
            "predicted_probability_bad": (
                holdout_probabilities
            ),
            "predicted_bad_at_selected_threshold": (
                holdout_predictions
            ),
            "selected_model": best_name,
            "selected_threshold": (
                SELECTED_THRESHOLD
            ),
        }
    ).sort_values(
        "row_index"
    )

    # Validation checks requested by reviewer.
    if final_predictions["row_index"].isna().any():
        raise ValueError(
            "Holdout validation failed: missing row_index values."
        )

    if final_predictions["row_index"].duplicated().any():
        raise ValueError(
            "Holdout validation failed: duplicate row_index values."
        )

    expected_holdout_rows = int(
        round(len(X) * HOLDOUT_SIZE)
    )

    if len(final_predictions) != expected_holdout_rows:
        raise ValueError(
            "Holdout validation failed: unexpected holdout row count "
            f"{len(final_predictions)}; expected "
            f"{expected_holdout_rows}."
        )

    final_predictions.to_csv(
        args.output / "final_holdout_predictions.csv",
        index=False,
    )

    # ------------------------------------------------------------------
    # 6. Save final metrics and reproducibility information.
    # ------------------------------------------------------------------

    summary = {
        "dataset": str(args.data),
        "rows": int(len(X)),
        "features_before_encoding": (
            X.columns.tolist()
        ),
        "target_mapping": {
            "good": 0,
            "bad": 1,
        },
        "class_counts": {
            "good_0": int(
                (y == 0).sum()
            ),
            "bad_1": int(
                (y == 1).sum()
            ),
        },
        "split": {
            "development_rows": int(
                len(X_train)
            ),
            "holdout_rows": int(
                len(X_test)
            ),
            "holdout_size": HOLDOUT_SIZE,
            "random_state": RANDOM_STATE,
            "stratified": True,
        },
        "model_selection": {
            "criterion": (
                "development-set 5-fold CV PR-AUC "
                "(average precision)"
            ),
            "selected_model": best_name,
            "cv_results": cv_results,
        },
        "holdout": {
            "source": (
                "final_holdout_predictions.csv"
            ),
            "selected_model": best_name,
            "selected_threshold": (
                SELECTED_THRESHOLD
            ),
            "metrics": selected_holdout_metrics,
        },
        "outputs": {
            "final_holdout_predictions": (
                "outputs/final_holdout_predictions.csv"
            ),
            "final_model": (
                f"outputs/{best_name}.joblib"
            ),
            "metrics": (
                "outputs/final_holdout_metrics.json"
            ),
        },
        "caveat": (
            "Exploratory classification of the supplied historical "
            "good/bad risk label; not validated prediction of future "
            "loan default. The 0.50 threshold is an evaluation "
            "threshold, not a lending policy."
        ),
    }

    with (
        args.output / "final_holdout_metrics.json"
    ).open(
        "w",
        encoding="utf-8",
    ) as handle:

        json.dump(
            summary,
            handle,
            indent=2,
        )

    print(
        json.dumps(
            {
                "selected_model": best_name,
                "selection_criterion": (
                    "development 5-fold CV PR-AUC"
                ),
                "development_cv": cv_results[
                    best_name
                ],
                "holdout": selected_holdout_metrics,
                "final_holdout_predictions": (
                    str(
                        args.output
                        / "final_holdout_predictions.csv"
                    )
                ),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
