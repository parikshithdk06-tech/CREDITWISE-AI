# CREDITWISE AI — Decision Rules

## 1. Purpose

The decision engine converts model outputs and applicant-level data into explainable decision-support tiers. It supports human loan officers and does not make final lending decisions.

## 2. Risk Appetite Profiles

Three configurable risk appetite profiles are supported:

| Profile | Auto-Approve Threshold | Manual Review Minimum |
|---|---:|---:|
| Conservative | 0.85 | 0.60 |
| Balanced | 0.75 | 0.45 |
| Growth | 0.65 | 0.35 |

These are prototype defaults and have not yet been empirically validated.

## 3. Decision-Support Tiers

After uncertainty and OOD checks:

- **AUTO_APPROVE_SUPPORT:** Approval probability is greater than or equal to the selected profile's auto-approve threshold.
- **MANUAL_REVIEW:** Approval probability is below the auto-approve threshold but greater than or equal to the manual-review minimum.
- **DECLINE_SUPPORT:** Approval probability is below the manual-review minimum.

These tiers are recommendations for human review, not final lending decisions.

## 4. Abstention Precedence

Uncertainty and out-of-distribution checks take precedence over normal decision-support tiers.

- Potential OOD cases are routed to senior review with an abstention status.
- Elevated unusualness cases are routed to manual review.
- Model disagreement and low confidence may independently trigger abstention once validated thresholds are configured.
- Normal approval/decline support tiers must not override an abstention.

## 5. Model Disagreement

Model disagreement is calculated as:

`(MAX(LR_Probability, RF_Probability, GBT_Probability) - MIN(LR_Probability, RF_Probability, GBT_Probability)) * 100`

The result is expressed in percentage points.

## 6. Human Oversight

The final lending decision remains with an authorised human loan officer. Officers must be able to review explanations, override recommendations with recorded reasons, and escalate uncertain cases.

## 7. Limitations

The current models predict historical loan approval outcomes, not repayment or default. Thresholds, confidence estimates, and OOD boundaries require further validation before any real lending use.