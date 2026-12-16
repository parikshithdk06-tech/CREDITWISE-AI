# CREDITWISE AI — Uncertainty and Out-of-Distribution Detection

## 1. Purpose

The OOD detection layer identifies applicants whose numerical feature patterns differ significantly from the training dataset. It helps prevent the decision engine from treating unfamiliar applicant profiles as ordinary cases.

## 2. Numerical Features

The detector currently uses six numerical features:

- Person Income
- Employee Experience
- Loan Amount
- Loan percentage
- Credit History
- Credit Score

Categorical attributes are not included in the current numerical distance calculation.

## 3. Reference Statistics

Means and standard deviations are calculated from the training dataset and reused for validation and future applicant batches.

| Feature | Training Mean | Training Standard Deviation |
|---|---:|---:|
| Person Income | 79,947.495 | 79,869.258 |
| Employee Experience | 5.408 | 6.077 |
| Loan Amount | 9,558.804 | 6,286.948 |
| Loan percentage | 0.140 | 0.087 |
| Credit History | 5.872 | 3.899 |
| Credit Score | 632.872 | 50.331 |

Each feature is standardised using:

`Z = (Value - Training Mean) / Training Standard Deviation`

## 4. Numerical Distance

The current prototype calculates Euclidean distance across the six standardised features:

`Numerical_Distance = SQRT(Z_Income² + Z_Experience² + Z_LoanAmount² + Z_LoanPercentage² + Z_CreditHistory² + Z_CreditScore²)`

A larger distance indicates a more unusual numerical profile relative to the training reference.

## 5. Prototype OOD Classification

The current prototype uses these thresholds:

| Numerical Distance | Classification |
|---|---|
| ≤ 3.896 | IN_DISTRIBUTION |
| > 3.896 and ≤ 5.721 | ELEVATED_UNUSUALNESS |
| > 5.721 | POTENTIAL_OOD |

These cutoffs were estimated from the validation distance distribution. They are provisional and have not been independently validated.

## 6. Validation Results

On the validation dataset of 6,750 applicants:

| Classification | Applicants | Percentage |
|---|---:|---:|
| IN_DISTRIBUTION | 6,412 | 94.99% |
| ELEVATED_UNUSUALNESS | 270 | 4.00% |
| POTENTIAL_OOD | 68 | 1.01% |

These proportions describe the same validation sample used to estimate the thresholds. They do not establish independent OOD detection performance.

## 7. Decision Workflow

- IN_DISTRIBUTION: Eligible for normal model evaluation.
- ELEVATED_UNUSUALNESS: Route to manual review.
- POTENTIAL_OOD: Trigger abstention and senior review; suppress normal approval/decline support tiers.

OOD status is separate from model disagreement and low confidence. An unusual applicant profile is not necessarily a high-risk applicant.

## 8. Limitations and Future Improvements

- Euclidean distance is sensitive to extreme values and correlations between features.
- The dataset contains implausible extreme values that require data-quality investigation.
- Categorical-feature novelty is not currently captured.
- Thresholds should be evaluated on an independent dataset.
- Robust scaling, covariance-aware distance measures, and monitoring of future data distributions should be considered.

The detector is a prototype decision-support component, not a production-validated risk or fraud detector.