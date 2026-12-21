# Day 25 — Semantic and Post-Outcome Feature Audit

**Planned work date:** 10 December 2026  
**Prepared:** 21 December 2026 (retrospective evidence record)

## Raw predictors reviewed
Age, Sex, Job, Housing, Saving accounts, Checking account, Credit amount, Duration and Purpose. Risk is the target and must remain outside X. Exported row index is an identifier and must be excluded.

## Findings by feature family
- No explicit post-outcome event field is apparent from the tracked raw schema.
- Age, Sex, Housing and Purpose appear plausibly application-time, but the repository has no field-level capture timestamps.
- Credit amount must be confirmed as requested amount at application, not a later disbursed/revised amount.
- Duration must be confirmed as proposed term, not realised duration after repayment.
- Job is integer-coded but documented as categorical; the canonical pipeline treats numeric columns as continuous. Compare encodings using development-only CV.
- Missing Checking account values are described inconsistently as unknown/missing versus no account. Preserve Unknown unless the source dictionary proves otherwise.
- Derived bins and groups must be learned inside training folds.
- WoE/IV and feature selection are target-informed and must be fitted within each training fold; global pre-CV fitting leaks label information.

## Status
Source-level semantic review documented. Availability at actual decision time remains unverified because authoritative field timestamps and definitions are absent.
