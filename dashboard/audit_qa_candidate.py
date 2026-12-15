"""Independently validate the packaged candidate; does not launch Tableau.

From the repository root: python dashboard/audit_qa_candidate.py
Use --filter-log PATH to write recomputed reference values alongside blank
columns for observed Tableau results. Numeric comparisons use absolute tolerance
1e-12 for packaged metrics and six-decimal equality for filter references.
"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path, PurePosixPath
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / "dashboard/evidence"


def read_csv(payload):
    return list(csv.DictReader(io.StringIO(payload.decode("utf-8-sig"))))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbook", type=Path, default=ROOT / "dashboard/credit_risk_dashboard_qa_candidate.twbx")
    parser.add_argument("--filter-log", type=Path)
    args = parser.parse_args()
    binary = args.workbook.read_bytes()
    with zipfile.ZipFile(io.BytesIO(binary)) as package:
        if len(package.namelist()) != len(set(package.namelist())) or package.testzip():
            raise SystemExit("Workbook ZIP integrity failure")
        names = package.namelist()
        xml = ET.fromstring(package.read(next(name for name in names if name.endswith(".twb"))))
        portfolio, comparison, threshold = [
            read_csv(package.read("Data/dashboard_data/" + name + ".csv"))
            for name in ("customer_risk_scores", "model_comparison", "threshold_analysis")
        ]

    raw_bytes = (ROOT / "german_credit_data.csv").read_bytes()
    raw = {int(row[""]): row for row in read_csv(raw_bytes)}
    results = json.loads((ROOT / "outputs/final_evaluation_metrics.json").read_text())
    if hashlib.sha256(raw_bytes).hexdigest() != results["dataset"]["sha256"]:
        raise SystemExit("Source dataset does not match the model evaluation dataset")
    predictions = read_csv((ROOT / "outputs/final_holdout_predictions.csv").read_bytes())
    oof = read_csv((ROOT / "outputs/development_oof_threshold_analysis.csv").read_bytes())
    model_names = ("Logistic Regression", "Random Forest")
    holdout = {m: {int(r["row_index"]): r for r in predictions if r["model"] == m} for m in model_names}
    if any(len(v) != 200 for v in holdout.values()) or set(holdout[model_names[0]]) != set(holdout[model_names[1]]):
        raise SystemExit("Holdout partition mismatch")
    score_fields = ("RF Prob Bad", "LR Prob Bad", "RF Predicted Bad")
    band_field = "Model Risk Band"
    unscored = "4) Development - not scored"
    bands = ("1) Low (<0.30)", "2) Medium (0.30-0.50)", "3) High (>=0.50)")
    raw_mismatches = null_mismatches = flags = score_mismatches = band_mismatches = unscored_violations = 0
    ids = [int(r["Customer ID"]) - 1 for r in portfolio]
    if set(ids) != set(raw):
        raise SystemExit("Workbook IDs do not cover the tracked dataset")
    for i, r in zip(ids, portfolio):
        src = raw[i]
        raw_mismatches += sum(r[k] != src[k] for k in ("Age", "Sex", "Job", "Housing", "Credit amount", "Duration", "Purpose", "Risk"))
        null_mismatches += sum(r[k] != ("Missing" if src[k].strip().upper() in ("", "NA") else src[k]) for k in ("Saving accounts", "Checking account"))
        flags += int(r["Bad Flag"]) != (src["Risk"] == "bad")
        lr, rf = (holdout[m].get(i) for m in model_names)
        if rf is None:
            unscored_violations += any(r[k] for k in score_fields) or r[band_field] != unscored
            continue
        score = float(rf["probability_bad"])
        score_mismatches += (
            not math.isclose(float(r["RF Prob Bad"]), score, rel_tol=0, abs_tol=1e-12)
            or not math.isclose(float(r["LR Prob Bad"]), float(lr["probability_bad"]), rel_tol=0, abs_tol=1e-12)
            or int(r["RF Predicted Bad"]) != int(rf["predicted_bad_at_0_50"])
            or any(int(p["actual_bad_1"]) != (src["Risk"] == "bad") for p in (rf, lr))
        )
        band_mismatches += r[band_field] != bands[0 if score < .30 else 1 if score < .50 else 2]
    expected_actual = {
        "Portfolio rows": (1000, len(portfolio)),
        "Distinct IDs": (1000, len(set(ids))),
        "Raw rows": (1000, len(raw)),
        "Raw attribute mismatches across 8000 values": (0, raw_mismatches),
        "Missing-category mismatches across 2000 values (raw NA normalized to Missing)": (0, null_mismatches),
        "Bad flag mismatches": (0, flags),
        "Holdout probability/label/flag mismatches": (0, score_mismatches),
        "Scored band mismatches": (0, band_mismatches),
        "Unscored row violations": (0, unscored_violations),
        "Holdout prediction rows": (400, len(predictions)),
        "RF scored rows": (200, sum(bool(r["RF Prob Bad"]) for r in portfolio)),
        "LR scored rows": (200, sum(bool(r["LR Prob Bad"]) for r in portfolio)),
        "Both score fields blank": (800, sum(not (r["RF Prob Bad"] or r["LR Prob Bad"]) for r in portfolio)),
        "Missing savings": (183, sum(r["Saving accounts"] == "Missing" for r in portfolio)),
        "Missing checking": (394, sum(r["Checking account"] == "Missing" for r in portfolio)),
        "Bad historical labels": (300, sum(r["Risk"] == "bad" for r in portfolio)),
        "Comparison rows": (12, len(comparison)),
        "Threshold rows": (102, len(threshold)),
    }

    actual_metrics = {(r["Model"], r["Metric"]): r for r in comparison}
    actual_threshold = {(r["Model"], float(r["Threshold"]), r["Measure"]): r["Value"] for r in threshold}
    for model in model_names:
        source = results["models"][model]
        h, cv = source["holdout"], source["development_cv"]
        pooled = next(r for r in oof if r["model"] == model and float(r["threshold"]) == .5)
        h50 = h["metrics_at_0_50"]
        metric_values = {
            "1) ROC-AUC": (cv["roc_auc"]["mean"], h["roc_auc"]),
            "2) PR-AUC": (cv["pr_auc"]["mean"], h["pr_auc_average_precision"]),
            "3) Bad precision @0.5": (pooled["bad_precision"], h50["bad_precision"]),
            "4) Bad recall @0.5": (pooled["bad_recall"], h50["bad_recall"]),
            "5) Bad F1 @0.5": (cv["bad_f1"]["mean"], h50["bad_f1"]),
            "6) Balanced accuracy @0.5": (cv["balanced_accuracy"]["mean"], h50["balanced_accuracy"]),
        }
        for metric, (dev, hold) in metric_values.items():
            observed = actual_metrics[model, metric]
            expected_actual[f"{model} {metric} CV"] = (dev, observed["CV Value"])
            expected_actual[f"{model} {metric} holdout"] = (hold, observed["Holdout Value"])
    for r in oof:
        for label, key in (("Bad precision", "bad_precision"), ("Bad recall", "bad_recall"), ("Bad F1", "bad_f1")):
            point = float(r["threshold"])
            expected_actual[f'{r["model"]} threshold {point:g} {label}'] = (r[key], actual_threshold[r["model"], point, label])

    actions = xml.findall("./actions/action")
    connections = xml.findall(".//connection[@class='textscan']")
    expected_actual.update({
        "Configured filter actions": (7, len(actions)),
        "On-select with auto-clear": (7, sum(a.find("activation").attrib == {"type": "on-select", "auto-clear": "true"} for a in actions)),
        "Worksheets": (17, len(xml.findall("./worksheets/worksheet"))),
        "Dashboards": (3, len(xml.findall("./dashboards/dashboard"))),
        "Text connections": (3, len(connections)),
    })
    if any(str(PurePosixPath(c.get("directory")) / c.get("filename")) not in names for c in connections):
        raise SystemExit("A Tableau connection does not resolve within the package")
    previous = read_csv((EVIDENCE / "raj_static_workbook_checks_2026-12-15.csv").read_bytes())
    if len(previous) != 149 or len(expected_actual) != len(previous) or set(expected_actual) != {r["check"] for r in previous}:
        raise SystemExit("Audit does not cover the exact 149-row baseline")
    close = lambda a, b: math.isclose(float(a), float(b), abs_tol=1e-12, rel_tol=0)
    failures = []
    for baseline in previous:
        label = baseline["check"]
        want, got = expected_actual[label]
        if not close(want, got) or not close(want, baseline["expected"]) or not close(got, baseline["observed"]):
            failures.append(f"{label}: source={want} package={got} baseline={baseline}")

    cases = read_csv((EVIDENCE / "raj_expected_filter_results_2026-12-15.csv").read_bytes())
    case_keys = {(r["action"], r["selection"]) for r in cases}
    if len(cases) != 38 or len(case_keys) != len(cases):
        raise SystemExit("Unexpected filter reference coverage")
    batch = []
    filter_failures = 0
    for case in cases:
        field, selected = case["field"], case["selection"]
        if field == "All":
            rows = portfolio
        elif field == "Model Risk Band + Risk":
            band, risk = selected.rsplit(" / ", 1)
            rows = [r for r in portfolio if (r[band_field], r["Risk"]) == (band, risk)]
        else:
            rows = [r for r in portfolio if r[field] == selected]
        n = len(rows)
        bad = sum(r["Risk"] == "bad" for r in rows)
        actual = {"applications": str(n), "bad_count": str(bad),
                  "bad_rate_percent": f"{100*bad/n:.6f}",
                  "avg_amount_dm": f"{sum(int(r['Credit amount']) for r in rows)/n:.6f}",
                  "avg_duration_months": f"{sum(int(r['Duration']) for r in rows)/n:.6f}",
                  "scored_count": str(sum(bool(r["RF Prob Bad"]) for r in rows))}
        matches = all(case[col] == val for col, val in actual.items())
        if not matches:
            filter_failures += 1
            print(f"Reference mismatch for {case['action']}, {selected}: {actual}")
        batch.append({"action": case["action"], "field": field, "selection": selected, **actual,
                      "reference_validation": "MATCH" if matches else "MISMATCH",
                      "tableau_runtime": "NOT_RUN", "tableau_observed": "", "screenshot": ""})
    if args.filter_log:
        with args.filter_log.open("w", encoding="utf-8", newline="") as out:
            writer = csv.DictWriter(out, fieldnames=list(batch[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(batch)

    print(f"Workbook SHA-256: {hashlib.sha256(binary).hexdigest()}")
    print(f"Static checks: {len(previous)-len(failures)}/{len(previous)} passed")
    for failure in failures:
        print(f"FAIL: {failure}")
    print(f"Filter reference aggregates: {len(cases)-filter_failures}/{len(cases)} match (not Tableau interactions)")
    print("Tableau Desktop: NOT RUN; runtime acceptance not signed off.")
    if failures or filter_failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
