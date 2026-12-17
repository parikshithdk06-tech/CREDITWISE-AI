# CREDITWISE AI — offline governance verification

Executed on the canonical validation exports. This report does not replace the Altair pipeline, train a model, or validate real lending semantics.

- Records: 6,750 in each input, 6,750 unique matching IDs, 0 blank/duplicate/unmatched IDs.
- Raw label-mapping statuses: {'UNVERIFIED': 6750}. These are original class labels; never interpret them as verified approvals/rejections.
- Input SHA-256 (model): `ae85c4e47e3725e07ffd7c39e7a6004446510ac91b47badd25ab32a1c3957ede`.
- Input SHA-256 (governance): `68fda4a2323aa05b0a62925fda0363cb3315d00e270b8a7e1cbc037926294abb`.

## Independent consistency checks

- Confidences: all six finite and within [0,1], each same-model pair sums to 1 within 1e-8.
- Cross-file numerical features, exported Euclidean distance, same-class score spread, raw class disagreement, GBT max confidence, OOD/disagreement/final route: PASS.
- Class prediction disagreement: 1,118 (distinct from high score spread).
- Maximum absolute difference between exported z-scores and z-scores recomputed from the published rounded reference statistics: 0. This check does not independently establish reference training statistics or calibration.
- OOD thresholds (3.896 and 5.721) and high disagreement ≥20 pp / moderate ≥10 pp are the existing prototype cutoffs. No validation against an independent OOD-labelled test set is claimed.

## Imported outcome distribution

| Final decision-support status | Count | Share |
|---|---:|---:|
| ABSTAIN_HIGH_OOD | 68 | 1.01% |
| ELIGIBLE_FOR_NORMAL_EVALUATION | 5,189 | 76.87% |
| MANUAL_REVIEW | 270 | 4.00% |
| MANUAL_REVIEW_HIGH_DISAGREEMENT | 1,223 | 18.12% |

| OOD status | Count | Share |
|---|---:|---:|
| ELEVATED_UNUSUALNESS | 270 | 4.00% |
| IN_DISTRIBUTION | 6,412 | 94.99% |
| POTENTIAL_OOD | 68 | 1.01% |

| Disagreement status | Count | Share |
|---|---:|---:|
| HIGH_DISAGREEMENT | 1,335 | 19.78% |
| LOW_DISAGREEMENT | 3,891 | 57.64% |
| MODERATE_DISAGREEMENT | 1,524 | 22.58% |

## Supplemental uncertainty prototype (not imported)

GBT raw maximum confidence ≤ validation empirical 10th percentile (0.71515134, nearest-rank rule): 675/6,750 (10.00%).
This is a descriptive same-validation-sample cutoff, not a calibrated error-risk threshold or independent validation. Existing OOD and disagreement routes take precedence. No normal case automatically approves or rejects; unverified labels remain manual review.

| Supplemental review route | Count |
|---|---:|
| ABSTAIN_HIGH_OOD | 68 |
| MANUAL_REVIEW | 270 |
| MANUAL_REVIEW_HIGH_DISAGREEMENT | 1,223 |
| MANUAL_REVIEW_LOW_CONFIDENCE_PROTOTYPE | 373 |
| MANUAL_REVIEW_UNVERIFIED_LABEL | 4,816 |

## Rule-based indicators (not SHAP / not model contributions)

| Rule | Triggered | Share |
|---|---:|---:|
| HIGH_LOAN_TO_INCOME | 58 | 0.86% |
| LOW_CREDIT_SCORE | 1,646 | 24.39% |
| LIMITED_CREDIT_HISTORY | 932 | 13.81% |
| LIMITED_EMPLOYMENT_EXPERIENCE | 1,455 | 21.56% |

At least one indicator: 3,098 (45.90%). Indicators may overlap. See reason_codes.md for exact rules. They describe input characteristics, not why a model predicted its class. No protected attributes used in rule or routing logic.

| Example ID | Rule indicators | Existing route |
|---|---|---|
| 61 | LIMITED_EMPLOYMENT_EXPERIENCE | ELIGIBLE_FOR_NORMAL_EVALUATION |
| 6 | LOW_CREDIT_SCORE, LIMITED_CREDIT_HISTORY, LIMITED_EMPLOYMENT_EXPERIENCE | MANUAL_REVIEW_HIGH_DISAGREEMENT |
| 13 | LOW_CREDIT_SCORE, LIMITED_CREDIT_HISTORY | MANUAL_REVIEW |
| 44221 | None triggered | ABSTAIN_HIGH_OOD |
| 42640 | None triggered | MANUAL_REVIEW_HIGH_DISAGREEMENT |
| 576 | None triggered | ABSTAIN_HIGH_OOD |

![Actual validation route and indicator counts](governance_validation_chart.svg)

## Descriptive subgroup reliability (raw True class, GBT)

Age and gender are audit-only. TPR/FPR compare raw predicted True against raw Actual_Label True, not validated approval or repayment outcomes. Small groups and historical bias limit interpretation; no legal/fairness certification.

| Group | n | Raw True prediction rate | Raw True TPR | Raw True FPR | OOD abstention |
|---|---:|---:|---:|---:|---:|
| Age: 18–25 | 3,049 | 19.81% | 64.97% | 6.65% | 0.03% |
| Age: 26–35 | 3,043 | 17.65% | 60.27% | 5.80% | 0.23% |
| Age: 36–50 | 605 | 20.66% | 65.47% | 7.30% | 2.15% |
| Age: >50 | 53 | 28.30% | 90.91% | 11.90% | 88.68% |
| Gender: female | 2,987 | 19.18% | 64.48% | 6.09% | 0.70% |
| Gender: male | 3,763 | 18.81% | 62.05% | 6.58% | 1.25% |

The above-50 subgroup is small and has a much higher abstention share in this particular validation batch; investigate proxy effects, feature distribution and data quality. Do not use age/gender to determine an individual review route.

## Monitoring: training reference versus actual validation mean

Reference means are reported (rounded) in uncertainity_ood.md; validation means are independently calculated from export. This is not live drift.

| Feature | Reference mean | Actual validation mean | Relative shift |
|---|---:|---:|---:|
| Person Income | 79947.5 | 81617.6 | +2.09% |
| Employee Experience | 5.408 | 5.42385 | +0.29% |
| Loan Amount | 9558.8 | 9647.63 | +0.93% |
| Loan percentage | 0.14 | 0.138637 | -0.97% |
| Credit History | 5.872 | 5.85393 | -0.31% |
| Credit Score | 632.872 | 632.246 | -0.10% |

The Loan Amount mean shift is +0.93% against the rounded reference, correcting the unverified 0.00% previously reported in monitoring.md; the source file is retained unchanged.

## Executed synthetic tests

Boundary and precedence tests use a fixed illustrative .60 cutoff, separate from the descriptive sample-derived threshold.

| Fixture | Expected | Actual | Result |
|---|---|---|---|
| normal | MANUAL_REVIEW_UNVERIFIED_LABEL | MANUAL_REVIEW_UNVERIFIED_LABEL | PASS |
| potential OOD | ABSTAIN_HIGH_OOD | ABSTAIN_HIGH_OOD | PASS |
| elevated | MANUAL_REVIEW | MANUAL_REVIEW | PASS |
| low confidence | MANUAL_REVIEW_LOW_CONFIDENCE_PROTOTYPE | MANUAL_REVIEW_LOW_CONFIDENCE_PROTOTYPE | PASS |
| high disagreement | MANUAL_REVIEW_HIGH_DISAGREEMENT | MANUAL_REVIEW_HIGH_DISAGREEMENT | PASS |
| missing input | MANUAL_REVIEW_MISSING_OR_INVALID_INPUT | MANUAL_REVIEW_MISSING_OR_INVALID_INPUT | PASS |
| nonfinite input | MANUAL_REVIEW_MISSING_OR_INVALID_INPUT | MANUAL_REVIEW_MISSING_OR_INVALID_INPUT | PASS |
| combined OOD/high disagreement/low confidence | ABSTAIN_HIGH_OOD | ABSTAIN_HIGH_OOD | PASS |
| OOD threshold inclusive | MANUAL_REVIEW_UNVERIFIED_LABEL | MANUAL_REVIEW_UNVERIFIED_LABEL | PASS |
| potential OOD boundary | MANUAL_REVIEW | MANUAL_REVIEW | PASS |
| spread 10 pp | MANUAL_REVIEW_UNVERIFIED_LABEL | MANUAL_REVIEW_UNVERIFIED_LABEL | PASS |
| invalid score | MANUAL_REVIEW_MISSING_OR_INVALID_INPUT | MANUAL_REVIEW_MISSING_OR_INVALID_INPUT | PASS |
| duplicate ID | reject | reject | PASS |
| blank ID | reject | reject | PASS |
| unmatched ID | detect unmatched | detect unmatched | PASS |
| malformed probability pair | reject | reject | PASS |

## Limitations and handoff

- Existing model pipeline and native Mendix app are separate; this validates exported data, not the server-side microflow or new applicants.
- No SHAP/feature attribution because the trained model object and matching preprocessing were not executed here; rule indicators are justified transparent substitutes only.
- No new canonical CSV or live automation; existing score values, labels, governance statuses, and officer decisions are untouched. No actual counterfactual rescoring.
- Source label semantics unresolved. Do not use these prototype outputs for lending. Preserve manual review, senior referral and audit.
- Run with Python 3.9+ (standard library only), see script command below.

```bash
python 03_Decision_Engine/validate_governance.py --models 05_Exports/model_predictions.csv --governance 01_Dataset/CREDITWISE_Final_Decision_Intelligence.csv --out 03_Decision_Engine
```
