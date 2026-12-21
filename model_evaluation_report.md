# Credit Risk Model: Evaluation Report

**Owner:** Nivesh S
**Branch:** `nivesh243`
**Dataset:** `german_credit_data.csv` (1,000 records, 9 features, target `Risk`)
**Random seed:** 42

---

## 1. Scope

Validation of Logistic Regression and Random Forest models for classifying loans as bad risk. Covers threshold selection, leakage review, one-time holdout evaluation, and reproducibility.

## 2. Data and evaluation protocol

| Item | Value |
|---|---|
| Source file | `german_credit_data.csv` |
| Total records | 1,000 |
| Target | `Risk` (`bad` = positive class, 1) |
| Bad-risk rate (overall / development / holdout) | 30.0% / 30.0% / 30.0% |
| Final holdout | 200 records, stratified, seed 42 |
| Development set | 800 records, 5-fold stratified CV, out-of-fold predictions |
| Threshold selection | Out-of-fold development predictions only |
| Row index | `Unnamed: 0` (dropped; not a feature) |

**Protocol note.** The script implements the 800/200 split (development/holdout). The 600/200/200 tuning split is not implemented. Confirm with the project lead that the 200 holdout records were not used in any earlier tuning run.

## 3. Leakage and feature audit

### 3.1 Preprocessing leakage
- [x] Imputers, scalers and encoders are inside the `Pipeline`, so each CV fold fits them on its own training portion only.
- [x] No preprocessing is fit on the full dataset before splitting.

### 3.2 Feature-selection leakage
- [x] No feature selection is performed. All 9 features are used.

### 3.3 Post-outcome leakage
- [x] All columns reviewed. None is recorded after the credit decision. The dataset contains only applicant attributes and loan request terms.
- [ ] Confirm with the data owner that `Saving accounts` and `Checking account` are recorded at application, not updated later.

### 3.4 Availability at approval time

| Feature | Available at approval? | Note |
|---|---|---|
| Age, Sex, Job, Housing | Yes | Application data |
| Saving accounts, Checking account | Yes, if captured at application | Categorical bands; confirm timestamp |
| Credit amount, Duration, Purpose | Yes | Requested loan terms |

### 3.5 Missing values
- `Saving accounts`: 183 `NA`. `Checking account`: 394 `NA`.
- Treated as a category `none` (for example, "no checking account"), not imputed. Imputing the most common level would hide that group.

### 3.6 Duplicate and overlap checks
- [x] No record ID appears in both development and holdout. Overlap: 0.

### 3.7 Fairness review (not a leakage issue)
- `Sex` is used as a feature. Using it in credit decisions may be restricted by law or policy in some jurisdictions. Decision needed: keep, drop, or test the effect of removing it. Current results include it.

## 4. Model validation (development set, 5-fold stratified CV, out-of-fold)

| Model | ROC-AUC | PR-AUC | Threshold | Precision | Recall | F1 |
|---|---|---|---|---|---|---|
| Logistic Regression | 0.744 | 0.544 | 0.404 | 0.431 | 0.804 | 0.561 |
| Random Forest | 0.762 | 0.548 | 0.427 | 0.464 | 0.800 | 0.587 |

**Selected model:** Random Forest (highest out-of-fold PR-AUC).
**Note:** The PR-AUC gap is small (0.548 vs 0.544). Random Forest also has higher ROC-AUC and F1. Logistic Regression is easier to explain to a credit committee and may be preferred for that reason.

## 5. Threshold selection

- **Rule:** Highest-precision threshold with bad-risk recall ≥ 0.80, chosen on out-of-fold development predictions.
- **Selected threshold:** 0.427
- **Out-of-fold bad-risk precision / recall at threshold:** 0.464 / 0.800
- **Justification:** At this threshold, about 4 in 5 bad-risk applicants are flagged, and about 46% of flagged applicants are truly bad. Lowering the threshold catches more bad loans but rejects more good applicants. The 0.80 recall target is a policy choice; the business should confirm the cost of a missed bad loan versus a wrongly rejected good applicant.

## 6. Final holdout evaluation (run once)

The holdout (200 records) was scored once. The Random Forest was refit on all 800 development records and the threshold was fixed at 0.427 from development data only.

| Metric | Value |
|---|---|
| ROC-AUC | 0.785 |
| PR-AUC | 0.636 |
| Threshold (from development only) | 0.427 |
| Precision | 0.480 |
| Recall | 0.817 |
| F1 | 0.605 |

Holdout results are slightly above the development out-of-fold results. With 200 records (about 60 bad-risk cases), this is within normal sampling variation. Treat the holdout as a single estimate with wide uncertainty.

## 7. Reproducibility

- [x] `metrics.json` and `holdout_predictions.csv` are written by the script with a fixed seed.
- [ ] Re-run on a second machine or environment to confirm identical numbers (pending).

## 8. Prediction verification

- Canonical prediction file: not provided. Comparison pending.
- Holdout predictions: 200 rows, one per holdout record, keyed by `Unnamed: 0` row index.
- Approved holdout predictions overwritten: **No**.

## 9. Strengths and limitations

**Strengths**
- Both models clearly beat the base rate (PR-AUC 0.54 to 0.64 vs. a 0.30 base rate).
- No leakage found in the feature set.
- Preprocessing stays inside CV folds.

**Limitations**
- Small dataset (1,000 records). Estimates are noisy, and the holdout has only about 60 bad-risk cases.
- Logistic Regression and Random Forest perform nearly the same on PR-AUC.
- `Sex` is a feature and needs a fairness decision.
- No time-based validation. The data has no dates, so performance on newer loans is unknown.

## 10. Pending items and blockers

| # | Item | Status |
|---|---|---|
| 1 | Confirm 800/200 vs. 600/200/200 protocol with lead | Open |
| 2 | Confirm `Saving accounts` / `Checking account` are captured at application | Open |
| 3 | Decide on use of `Sex` as a feature | Open |
| 4 | Confirm cost trade-off behind the 0.80 recall target | Open |
| 5 | Compare against canonical prediction file | Open (file not provided) |
| 6 | Independent reproducibility run | Open |

## 11. Reproduction command

```bash
pip install -r requirements.txt
python src/eval_pipeline.py --data data/german_credit_data.csv --target Risk \
    --positive-label bad --id-col "Unnamed: 0" --out results/
```
