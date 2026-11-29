"""Tune an exploratory Random Forest using leakage-safe stratified CV."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import (
    RandomizedSearchCV,
    StratifiedKFold,
    train_test_split,
)

from train_baseline import (
    RANDOM_STATE,
    build_pipeline,
    load_dataset,
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--data",
        type=Path,
        default=Path("german_credit_data.csv"),
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs/day13_tuning"),
    )
    parser.add_argument("--iterations", type=int, default=30)
    args = parser.parse_args()

    X, y = load_dataset(args.data)

    # Reserve the final test set before tuning.
    X_development, X_test, y_development, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        stratify=y,
        random_state=RANDOM_STATE,
    )

    # Split development data into training and threshold-validation sets.
    X_train, X_validation, y_train, y_validation = train_test_split(
        X_development,
        y_development,
        test_size=0.25,
        stratify=y_development,
        random_state=RANDOM_STATE,
    )

    estimator = RandomForestClassifier(
        random_state=RANDOM_STATE,
        n_jobs=1,
    )

    pipeline = build_pipeline(X_train, estimator)

    param_distributions = {
        "model__n_estimators": [200, 400, 600],
        "model__max_depth": [None, 5, 10, 15, 20],
        "model__min_samples_split": [2, 5, 10, 15],
        "model__min_samples_leaf": [1, 2, 3, 5],
        "model__max_features": ["sqrt", "log2"],
        "model__class_weight": ["balanced", "balanced_subsample"],
    }

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=RANDOM_STATE,
    )

    search = RandomizedSearchCV(
        estimator=pipeline,
        param_distributions=param_distributions,
        n_iter=args.iterations,
        scoring="average_precision",
        cv=cv,
        random_state=RANDOM_STATE,
        n_jobs=-1,
        refit=True,
        verbose=1,
        return_train_score=True,
    )

    search.fit(X_train, y_train)

    args.output.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        search.best_estimator_,
        args.output / "tuned_random_forest.joblib",
    )

    results = pd.DataFrame(search.cv_results_)
    results.sort_values(
        "rank_test_score"
    ).to_csv(
        args.output / "randomized_search_results.csv",
        index=False,
    )

    summary = {
        "model": "RandomForestClassifier",
        "dataset_rows": len(X),
        "training_rows": len(X_train),
        "validation_rows": len(X_validation),
        "reserved_test_rows": len(X_test),
        "positive_class": "bad",
        "positive_class_mapping": 1,
        "cv_strategy": "5-fold StratifiedKFold",
        "cv_random_state": RANDOM_STATE,
        "search": "RandomizedSearchCV",
        "iterations": args.iterations,
        "scoring": "average_precision",
        "best_cv_average_precision": float(search.best_score_),
        "best_parameters": search.best_params_,
        "best_index": int(search.best_index_),
        "mean_train_score": float(
            search.cv_results_["mean_train_score"][search.best_index_]
        ),
        "mean_validation_score": float(
            search.cv_results_["mean_test_score"][search.best_index_]
        ),
        "caveat": (
            "Exploratory tuning for the historical good/bad label. "
            "The validation and reserved test partitions were not used during tuning."
        ),
    }

    with open(
        args.output / "tuning_summary.json",
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(summary, file, indent=2)

    print(json.dumps(summary, indent=2))
    print("\nSaved tuned pipeline and search results to:", args.output)


if __name__ == "__main__":
    main()
