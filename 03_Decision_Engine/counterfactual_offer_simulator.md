# CREDITWISE AI — Counterfactual Path-to-Approval and Offer Simulator

## 1. Purpose

The counterfactual simulator explores feasible changes to applicant-controlled loan parameters and estimates how those changes may affect the model's historical approval prediction.

It provides decision-support information to loan officers and applicants. It does not guarantee approval.

## 2. Permitted Counterfactual Features

The initial prototype focuses on:
- Requested Loan Amount
- Loan percentage (recalculated as Loan Amount / Person Income)

Other features may be considered only when changes are realistic, actionable, and supported by the available data.

## 3. Simulation Procedure

1. Obtain the applicant's original feature values and model predictions.
2. Generate alternative loan amounts within a defined feasible range.
3. Recalculate Loan percentage for every alternative.
4. Pass the modified feature set through the same trained model.
5. Compare the resulting approval probabilities with the original probability.
6. Identify alternatives that improve the predicted probability or change the decision-support tier.
7. Present the results as hypothetical scenarios.

## 4. Example Output

| Scenario | Requested Amount | Loan Percentage | Predicted Approval Probability |
|---|---:|---:|---|
| Original | ₹20,000 | Recalculated | Original model output |
| Alternative 1 | ₹18,000 | Recalculated | Simulated model output |
| Alternative 2 | ₹15,000 | Recalculated | Simulated model output |

The values above illustrate the format only. They are not actual model results.

## 5. Dynamic Offer / Right-Sizing

The simulator may identify a lower requested amount that produces a more favourable model prediction.

If loan tenure is not present in the verified source data, tenure must not be presented as a real applicant attribute. Any tenure scenario must be explicitly marked hypothetical and excluded from model scoring unless supported by a validated model.

## 6. Constraints and Safeguards

- Never modify Gender, Age, or other protected attributes to improve a prediction.
- Do not recommend changing immutable characteristics.
- Do not assume income or employment can be immediately changed.
- Recalculate derived features whenever an input changes.
- Keep all other features constant unless a scenario explicitly states otherwise.
- Respect realistic loan amount constraints.
- Show original and simulated values side by side.
- Clearly label every simulated probability as hypothetical.
- Do not claim that an alternative guarantees approval.

## 7. Current Implementation Status

This document defines the prototype methodology. Actual counterfactual probabilities require the trained models and a working prediction pipeline from Team 1.

The feature remains a decision-support simulation, subject to human review.

## RapidMiner Prototype Implementation

Process: `CREDITWISE_COUNTERFACTUAL_01_Offer_Simulator`

The prototype uses validation applicants and generates three alternative loan offers:

- 90% of the original requested loan amount.
- 80% of the original requested loan amount.
- 70% of the original requested loan amount.

For each alternative, the loan-to-income ratio is recalculated:

\[
\text{Loan Percentage}=\frac{\text{Alternative Loan Amount}}{\text{Person Income}}
\]

Generated attributes:
- `Offer_90`, `Offer_80`, `Offer_70`
- `Ratio_90`, `Ratio_80`, `Ratio_70`
- `Reduction_90_Pct`, `Reduction_80_Pct`, `Reduction_70_Pct`

### Verification

The prototype was successfully executed on the validation dataset. Sample applicants showed the expected proportional reduction in loan amounts and corresponding loan-to-income ratios.

### Limitations

- Alternative offers are mathematical simulations, not actual lender offers.
- No alternative approval probability is generated because model predictions are not yet integrated.
- A reduced loan amount does not guarantee approval.
- Minimum and maximum loan eligibility constraints must be supplied by the lender before production use.
- Protected attributes such as Age and Gender are not used to generate counterfactual recommendations.
- Final lending decisions remain with human officers.