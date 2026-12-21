"""
Leakage-safe evaluation for loan bad-risk classification.

Steps:
  1. Hold out a stratified final test set (never used for selection).
  2. On the development set, get 5-fold out-of-fold probabilities for each model.
     All preprocessing is fit inside each fold via a Pipeline.
  3. Choose the threshold on out-of-fold development predictions only.
  4. Pick the model with the best out-of-fold PR-AUC, refit on full development
     data, and score the holdout once.
  5. Write metrics and holdout predictions to the output directory.

Example:
  python src/eval_pipeline.py --data data/loans.csv --target bad_risk \
      --id-col loan_id --drop-cols repay_status days_past_due --out results/
"""

import argparse
import json
import os

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score,
    f1_score,
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEED = 42


def build_pipeline(model, num_cols, cat_cols):
    """Preprocessing and model in one object so every fit happens inside CV folds."""
    pre = ColumnTransformer([
        ("num", Pipeline([
            ("imp", SimpleImputer(strategy="median")),
            ("sc", StandardScaler()),
        ]), num_cols),
        ("cat", Pipeline([
            # NA here is a real level (e.g., "no savings account"), not missing data.
            ("imp", SimpleImputer(strategy="constant", fill_value="none")),
            ("oh", OneHotEncoder(handle_unknown="ignore")),
        ]), cat_cols),
    ])
    return Pipeline([("pre", pre), ("clf", model)])


def oof_proba(pipe, X, y, seed=SEED):
    """Out-of-fold positive-class probabilities from stratified 5-fold CV."""
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
    return cross_val_predict(pipe, X, y, cv=cv, method="predict_proba")[:, 1]


def pick_threshold(y_true, proba, min_recall=0.80):
    """Highest-precision threshold whose bad-risk recall is at least min_recall.

    Falls back to 0.5 if no threshold reaches the recall target.
    """
    p, r, t = precision_recall_curve(y_true, proba)
    ok = np.where(r[:-1] >= min_recall)[0]
    if ok.size == 0:
        return 0.5
    best = ok[np.argmax(p[:-1][ok])]
    return float(t[best])


def metrics(y_true, proba, thr):
    pred = (proba >= thr).astype(int)
    return {
        "ROC_AUC": float(roc_auc_score(y_true, proba)),
        "PR_AUC": float(average_precision_score(y_true, proba)),
        "threshold": float(thr),
        "precision": float(precision_score(y_true, pred, zero_division=0)),
        "recall": float(recall_score(y_true, pred, zero_division=0)),
        "F1": float(f1_score(y_true, pred, zero_division=0)),
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", required=True, help="CSV file with features and target")
    ap.add_argument("--target", required=True, help="Binary target column (1 = bad risk)")
    ap.add_argument("--id-col", default=None, help="Record ID column (excluded from features)")
    ap.add_argument("--drop-cols", nargs="*", default=[],
                    help="Post-outcome or unavailable-at-approval columns to exclude")
    ap.add_argument("--positive-label", default="bad",
                    help="Value of a string target that means bad risk (positive class)")
    ap.add_argument("--holdout-size", type=int, default=200)
    ap.add_argument("--min-recall", type=float, default=0.80)
    ap.add_argument("--out", default="results")
    args = ap.parse_args()

    df = pd.read_csv(args.data)
    if args.target not in df.columns:
        raise SystemExit(f"Target column '{args.target}' not found")

    raw = df[args.target]
    if raw.dtype == object or str(raw.dtype).startswith("str"):
        # e.g., "good"/"bad" -> 1 = bad risk
        y = (raw.astype(str).str.lower() == args.positive_label.lower()).astype(int)
    else:
        y = raw.astype(int)
    drop = [c for c in [args.id_col, *args.drop_cols] if c]
    missing = [c for c in drop if c not in df.columns]
    if missing:
        raise SystemExit(f"Columns not found: {missing}")

    ids = df[args.id_col] if args.id_col else pd.Series(df.index, name="row_index")
    X = df.drop(columns=[args.target, *drop])
    num_cols = X.select_dtypes(include="number").columns.tolist()
    cat_cols = [c for c in X.columns if c not in num_cols]

    # 1. Final holdout, stratified, never used for selection.
    X_dev, X_hold, y_dev, y_hold, ids_dev, ids_hold = train_test_split(
        X, y, ids, test_size=args.holdout_size, stratify=y, random_state=SEED
    )
    overlap = len(set(ids_dev) & set(ids_hold))

    candidates = {
        "logistic_regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
        "random_forest": RandomForestClassifier(
            n_estimators=300, min_samples_leaf=5, class_weight="balanced",
            random_state=SEED, n_jobs=-1,
        ),
    }

    summary = {
        "seed": SEED,
        "total_records": int(len(df)),
        "dev_size": int(len(y_dev)),
        "holdout_size": int(len(y_hold)),
        "dev_bad_rate": float(y_dev.mean()),
        "holdout_bad_rate": float(y_hold.mean()),
        "id_holdout_overlap": int(overlap),
        "features_used": X.columns.tolist(),
        "dev_oof": {},
    }

    # 2-3. Out-of-fold validation and threshold on development data only.
    best = None
    for name, model in candidates.items():
        pipe = build_pipeline(model, num_cols, cat_cols)
        proba = oof_proba(pipe, X_dev, y_dev)
        thr = pick_threshold(y_dev, proba, args.min_recall)
        m = metrics(y_dev, proba, thr)
        summary["dev_oof"][name] = m
        if best is None or m["PR_AUC"] > best["metrics"]["PR_AUC"]:
            best = {"name": name, "pipe": pipe, "metrics": m}

    # 4. Refit the selected model on full development data, score holdout once.
    final_pipe = best["pipe"]
    final_pipe.fit(X_dev, y_dev)
    hold_proba = final_pipe.predict_proba(X_hold)[:, 1]
    hold_metrics = metrics(y_hold, hold_proba, best["metrics"]["threshold"])

    summary["selected_model"] = best["name"]
    summary["holdout"] = hold_metrics

    # 5. Write outputs.
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, "metrics.json"), "w") as f:
        json.dump(summary, f, indent=2)

    pd.DataFrame({
        "id": ids_hold.values,
        "y_true": y_hold.values,
        "proba": hold_proba,
        "pred": (hold_proba >= hold_metrics["threshold"]).astype(int),
    }).to_csv(os.path.join(args.out, "holdout_predictions.csv"), index=False)

    print(json.dumps({"selected_model": best["name"], "holdout": hold_metrics}, indent=2))


if __name__ == "__main__":
    main()
