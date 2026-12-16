# CREDITWISE AI — Applicant Reason Codes

## 1. Purpose

Reason codes explain which applicant characteristics contributed to the model's historical loan approval prediction and help loan officers understand the decision-support output.

## 2. Explanation Categories

### Positive indicators
Potential factors associated with a higher predicted approval probability:
- Strong credit score relative to the dataset.
- Longer credit history.
- Lower requested loan amount relative to income.
- Higher income.
- Lower employment experience may require contextual review rather than automatic negative interpretation.

### Negative indicators
Potential factors associated with a lower predicted approval probability:
- Low credit score relative to the dataset.
- Short credit history.
- High loan amount relative to income.
- Unusually high requested loan amount.
- Unusual or potentially unreliable input values.

These are candidate explanation rules, not confirmed model contributions.

## 3. Explanation Method

Preferred method: SHAP or another validated model-explanation technique.

For each applicant:
1. Identify the three most influential eligible features.
2. Determine whether each feature increases or decreases the predicted approval probability.
3. Generate human-readable explanations.
4. Preserve the distinction between model explanations and general data-quality warnings.

If SHAP is unavailable, use clearly labelled rule-based prototype explanations.

## 4. Example Reason Codes

| Code | Description |
|---|---|
| RC01 | Credit score is relatively strong |
| RC02 | Credit score is relatively low |
| RC03 | Credit history is relatively long |
| RC04 | Credit history is relatively short |
| RC05 | Loan amount is high relative to income |
| RC06 | Loan amount is relatively low compared with income |
| RC07 | Income is unusually high or requires data-quality verification |
| RC08 | Applicant profile contains unusual numerical values |

## 5. Important Safeguards

- Never claim a rule-based reason is a SHAP explanation.
- Do not use protected attributes as negative or positive decision reasons.
- Do not present correlation as causation.
- Do not imply that a reason guarantees approval or rejection.
- Preserve human officer review and override authority.

## 6. Current Limitations

Actual applicant-level reason codes require Member 1's trained models and prediction outputs. The current codes are a prototype specification, not yet verified model explanations.
## RapidMiner Prototype Implementation

Process: `CREDITWISE_EXPLAINABILITY_01_Reason_Codes`

The prototype generates four rule-based applicant indicators:

| Indicator | Trigger condition |
|---|---|
| HIGH_LOAN_TO_INCOME | Loan percentage > 0.40 |
| LOW_CREDIT_SCORE | Credit Score < 600 |
| LIMITED_CREDIT_HISTORY | Credit History < 3 |
| LIMITED_EMPLOYMENT_EXPERIENCE | Employee Experience < 1 |

The process also generates:

- `Reason_Code_Count`: Number of triggered indicators.
- `Rule_Based_Review_Flag`: Indicates whether any prototype indicator was triggered.

### Implementation status

The process was successfully executed on the validation dataset. All four indicators, the reason-code count and the review flag were generated.

### Limitations

- These are prototype rules, not empirically validated lending thresholds.
- They do not explain why an ML model made a particular prediction.
- They must not be presented as SHAP or feature-attribution explanations.
- A triggered indicator does not automatically imply rejection.
- `Loan Status` is retained only for offline analysis and is not used to generate applicant-facing indicators.
- Final lending decisions remain with human officers.