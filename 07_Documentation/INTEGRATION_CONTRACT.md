# CREDITWISE AI — Integration Contract (Provisional)

This contract connects Team 1's ML exports, Team 2's decision-engine outputs and Team 3's Mendix entities. Finalise exact fields after inspecting the downloaded dataset.

## Current implementation clarification — v1.2 (17 December 2026)

The schema below retains the earlier proposed contract for reproducibility. Where it differs from the actual export, use the canonical CSV headers and [Mendix handoff](../04_Mendix/IMPLEMENTATION_HANDOFF.md). The source label semantics are **UNVERIFIED**. False/0 = simulated approval and True/1 = simulated rejection is a demonstration convention, NOT a validated interpretation of the source target. Preserve the six raw score columns and raw class predictions; the deployed app does not enable demo mapping for the imported validation records. Do not describe raw class scores as calibrated approval or default probabilities.

Actual canonical inputs: `05_Exports/model_predictions.csv` (comma) and `01_Dataset/CREDITWISE_Final_Decision_Intelligence.csv` (semicolon), each 6,750 unique matching Application_ID values. In the initial cloud import, 6,750 applications were created and 6,750 governance updates applied, zero skipped each. No row-order join. `Model_Disagreement_Pct` from governance maps to `Model_Disagreement_PP` in Mendix. The implemented final routing uses numerical OOD and model disagreement; the proposed risk profiles, low-confidence calibration and complete risk tiers are not verified live. The v1.2 governance dashboard displays database counts of OOD_Flag and Abstention_Flag plus total and pending officer decisions; the CAM Confidence Shield uses the logical OR of those flags and is only an informational warning.

## Identifiers
- `Application_ID`: text, unique and stable across every export.
- Never rely on CSV row order as the identifier.

## Source applicant fields

The following nine attributes are the confirmed shared model inputs:

| Source Field | Type | Purpose |
|---|---|---|
| Education | Text/category | Model input |
| Home Onwership | Text/category | Model input; preserve source spelling |
| Loan Intent | Text/category | Model input |
| Person Income | Integer/Decimal | Model input |
| Employee Experience | Integer | Model input |
| Loan Amount | Integer/Decimal | Model input |
| Loan percentage | Decimal | Model input; Loan Amount / Person Income |
| Credit History | Integer | Model input |
| Credit Score | Integer | Model input |

Additional fields:
- `Application_ID`: Unique identifier; convert to text for integration if required.
- `Age`, `Gender`: Fairness-audit fields only; not primary model inputs. Availability depends on the complete audit dataset.
- `Actual_Label`: Historical approval outcome, offline evaluation only. Never use as a live inference input.

Historical demo-only convention (Member 1 override): False / 0 = simulated APPROVED; True / 1 = simulated REJECTED. Original publisher semantics are unverified and reported source information conflicts with this convention. Do not swap raw scores or treat either class as verified lending approval/rejection. Probability spread is unchanged by consistently complementing all three scores, but directional decision tiers are not. Any future change to class interpretation requires source verification and explicit documented mapping.

## Model outputs

The historical design proposed approval-support scores from confidence(false). Actual runtime preserves the raw False and True confidence pairs on a 0–1 scale. Their lending interpretation remains unverified and they are not calibrated approval probabilities.

| Field | Type | Owner | Notes |
|---|---|---|---|
| Application_ID | Text | Team 1 | Stable applicant identifier |
| Dataset_Split | Text | Team 1 | TRAIN / VALIDATION / TEST |
| Actual_Label | Boolean | Team 1 | Offline evaluation only |
| LR_Probability | Decimal | Team 1 | Historical approval probability |
| RF_Probability | Decimal | Team 1 | Historical approval probability |
| GBT_Probability | Decimal | Team 1 | Historical approval probability |
| LR_Prediction | Boolean | Team 1 | Predicted class |
| RF_Prediction | Boolean | Team 1 | Predicted class |
| GBT_Prediction | Boolean | Team 1 | Predicted class |
| Model_Disagreement_Pct | Decimal | Team 2 | (Maximum probability − minimum probability) × 100 |

### Prediction interpretation

The probabilities represent the likelihood of historical loan approval, not repayment or default probability. They are not yet confirmed to be calibrated.

Team 1 should provide predictions aligned by Application_ID. Training predictions should preferably be out-of-fold (OOF); validation predictions should remain separate, and the test split should be reserved for final evaluation.

Selected_Model and Predicted_Class are not required in the initial three-model export because the decision engine can derive its own combined support logic.

## Decision-engine outputs

| Field | Type | Owner | Notes |
|---|---|---|---|
| Application_ID | Text | Team 2 | Stable identifier |
| Risk_Profile | Text | Team 2 | CONSERVATIVE / BALANCED / GROWTH |
| Auto_Approve_Threshold | Decimal | Team 2 | Selected profile threshold |
| Manual_Review_Threshold | Decimal | Team 2 | Selected profile threshold |
| Model_Disagreement_Pct | Decimal | Team 2 | Spread across three model probabilities, in percentage points |
| Confidence_Status | Text | Team 2 | Confidence classification; separate from disagreement |
| Numerical_Distance | Decimal | Team 2 | Distance from training reference distribution |
| OOD_Status | Text | Team 2 | IN_DISTRIBUTION / ELEVATED_UNUSUALNESS / POTENTIAL_OOD |
| Decision_Support_Status | Text | Team 2 | ELIGIBLE_FOR_NORMAL_EVALUATION / MANUAL_REVIEW / ABSTAIN_HIGH_OOD / other validated status |
| Risk_Support_Tier | Text | Team 2 | AUTO_APPROVE_SUPPORT / MANUAL_REVIEW / DECLINE_SUPPORT |
| OOD_Flag | Boolean | Team 2 | True for elevated unusualness or potential OOD |
| Low_Confidence_Flag | Boolean | Team 2 | True when validated low-confidence criteria are met |
| Abstention_Flag | Boolean | Team 2 | True when abstention criteria are triggered |
| Human_Review_Required | Boolean | Team 2 | True whenever officer review is required |
| Reason_Code_1 | Text | Team 2 | Applicant-level explanation |
| Reason_Code_2 | Text | Team 2 | Applicant-level explanation |
| Reason_Code_3 | Text | Team 2 | Applicant-level explanation |

### Decision precedence

1. Potential OOD, excessive model disagreement, or validated low confidence can trigger abstention.
2. Abstention suppresses normal approval/decline support tiers and routes the application to senior review.
3. Elevated unusualness requires manual review.
4. Only eligible cases proceed to normal risk-profile tiering.
5. Final lending decisions remain with human officers.

### Implementation status

The final validation export integrates numerical OOD classification, OOD-based abstention and model disagreement (see rules and counts below). Model predictions and governance outputs have been imported into the live academic Mendix app. Low-confidence calibration and fully integrated risk-profile tiering remain unverified/deferred.

## Human workflow fields
| Field | Type | Notes |
|---|---|---|
| Officer_Decision | Text/category | Final human decision |
| Officer_ID | Text | Demo-safe identifier |
| Decision_Timestamp | DateTime | Audit timestamp |
| Override_Reason | Text | Required when overriding |
| CAM_Text / CAM_Record | Text or entity relation | Generated memo |

## Integration rules

1. Team 1 exports one row per application with all three model probabilities where available.
2. Team 2 joins model predictions and applicant records using `Application_ID`, never CSV row position.
3. Team 2 calculates model disagreement as `(MAX(probabilities) - MIN(probabilities)) * 100`. The output is expressed in percentage points.
4. All model probabilities must use the 0–1 scale in CSV exports. Mendix may display them as percentages.
5. Team 3 imports the combined decision-engine output and keeps model predictions separate from human officer decisions.
6. `Actual_Label` is strictly for offline evaluation and must not enter live inference or decision logic.
7. Missing values must remain nullable or be explicitly flagged. Do not fabricate predictions, explanations, or applicant attributes.
8. Simulated values must carry a visible simulation marker and be documented.
9. Abstention takes precedence over normal risk-support tiering. Abstained cases must not receive ordinary approval/decline support recommendations.
10. `Risk_Profile` must support CONSERVATIVE, BALANCED, and GROWTH. Current prototype thresholds are not empirically validated.
11. OOD status, model disagreement, and low confidence must remain separate signals.
12. Reason codes must be labelled as rule-based prototype explanations unless generated using a verified model-explanation method such as SHAP.
13. Counterfactual suggestions must not recommend changing protected or immutable attributes. Any simulated approval probability is hypothetical, not a guarantee.
14. Officer decisions and overrides must be stored separately from model and decision-engine outputs.
15. Use UTF-8 CSV, stable decimal formatting, and consistent field names across all teams.
16. The model predicts historical loan approval, not repayment or default. Do not describe its output as a default-risk probability.

## Final Integrated Decision Intelligence Output

### Output file

`CREDITWISE_Final_Decision_Intelligence.csv`

### File details

- Dataset: Validation dataset
- Records: 6,750 applicants
- Delimiter: Semicolon (`;`)
- Missing values: 0
- Duplicate Application IDs: 0
- Purpose: Demonstration of integrated numerical OOD detection and model disagreement-based decision support.

### Output columns

| Column | Description |
|---|---|
| Person_Income | Applicant income |
| Employee_Experience | Employment experience |
| Loan_Amount | Requested loan amount |
| Loan_Percentage | Loan amount divided by income |
| Credit_History | Credit history duration |
| Credit_Score | Applicant credit score |
| Application_ID | Unique applicant identifier |
| Z_Income | Standardised income |
| Z_Experience | Standardised employment experience |
| Z_LoanAmount | Standardised loan amount |
| Z_LoanPercentage | Standardised loan-to-income ratio |
| Z_CreditHistory | Standardised credit history |
| Z_CreditScore | Standardised credit score |
| Numerical_Distance | Euclidean distance across six standardised numerical features |
| OOD_Status | Numerical distribution status |
| Decision_Support_Status | Original OOD-based status |
| Model_Disagreement_Pct | Difference between highest and lowest model approval probabilities, in percentage points |
| Disagreement_Status | Low, moderate or high model disagreement |
| Final_Decision_Support_Status | Integrated decision-support outcome |

### Decision-support rules

The final status follows this priority order:

1. `ABSTAIN_HIGH_OOD`: Numerical distance greater than 5.721.
2. `MANUAL_REVIEW`: Numerical distance greater than 3.896 and up to 5.721.
3. `MANUAL_REVIEW_HIGH_DISAGREEMENT`: Numerical distance is within the normal range, but model disagreement is at least 20 percentage points.
4. `ELIGIBLE_FOR_NORMAL_EVALUATION`: None of the above conditions apply.

Model disagreement is calculated as:

`(MAX(LR_Probability, RF_Probability, GBT_Probability) - MIN(LR_Probability, RF_Probability, GBT_Probability)) * 100`

Disagreement categories:
- High: 20 percentage points or higher.
- Moderate: 10 to below 20 percentage points.
- Low: Below 10 percentage points.

### Validation results

| Final status | Applicant count |
|---|---:|
| ABSTAIN_HIGH_OOD | 68 |
| MANUAL_REVIEW | 270 |
| MANUAL_REVIEW_HIGH_DISAGREEMENT | 1,223 |
| ELIGIBLE_FOR_NORMAL_EVALUATION | 5,189 |
| **Total** | **6,750** |

### Integration and usage notes

- Join model predictions and applicant records using `Application_ID`.
- The exported CSV contains the calculated disagreement percentage and category, not the three individual model probabilities.
- OOD and model disagreement are separate signals.
- OOD abstention takes precedence over disagreement-based review.
- Moderate disagreement is recorded but does not independently trigger manual review in the current prototype.
- These thresholds are prototype demonstration defaults, not production-validated thresholds.
- The dataset target represents historical loan approval decisions, not repayment or default probability.
- The output provides decision support only. Final loan decisions must remain with a human officer.
- This validation export is for demonstration and integration testing; it is not a production inference pipeline.
