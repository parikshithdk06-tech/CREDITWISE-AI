# CREDITWISE AI — Model and Decision Monitoring

## 1. Purpose

The monitoring layer tracks changes in applicant data, model predictions, and human decision-making behaviour over time.

Its purpose is to identify potential model degradation, unusual applicant distributions, and excessive reliance on automated recommendations.

## 2. Data Drift Monitoring

Data drift occurs when the distribution of incoming applicant features changes compared with the training reference dataset.

### Features monitored

- Person Income
- Employee Experience
- Loan Amount
- Loan percentage
- Credit History
- Credit Score
- Education
- Home Onwership
- Loan Intent

### Monitoring procedure

1. Establish the training dataset as the reference distribution.
2. Collect incoming applicant batches.
3. Compare numerical feature distributions using statistical measures such as Population Stability Index (PSI).
4. Compare categorical feature frequencies between reference and incoming batches.
5. Flag substantial distribution changes for investigation.

Prototype PSI interpretation:

| PSI | Interpretation |
|---|---|
| Below 0.10 | Low distribution change |
| 0.10–0.25 | Moderate distribution change |
| Above 0.25 | Significant distribution change |

These are indicative monitoring thresholds, not universal guarantees of model performance.

## 3. Prediction Drift Monitoring

Prediction drift occurs when model outputs change over time.

Monitor:
- Average approval probability.
- Distribution of approval probabilities.
- Percentage of positive predicted classes.
- Distribution of decision-support tiers.
- Frequency of abstentions and manual reviews.

Compare incoming batches against the validation reference results.

A change in predictions does not automatically indicate model degradation. It may reflect a genuine change in applicant composition.

## 4. Out-of-Distribution Monitoring

Track the proportion of applicants classified as:

- IN_DISTRIBUTION
- ELEVATED_UNUSUALNESS
- POTENTIAL_OOD

Monitor changes in the numerical distance distribution and investigate unusual increases in OOD cases.

## 5. Automation-Bias Monitoring

Automation bias occurs when human officers rely excessively on automated recommendations without independently reviewing the available evidence.

Monitor:
- Recommendation acceptance rate.
- Officer override rate.
- Override reasons.
- Acceptance and override patterns for borderline cases.
- Officer decisions on abstained cases.

The system should preserve independent human decision authority.

## 6. Monitoring Dashboard

The proposed dashboard should display:

- Data drift indicators.
- Prediction drift indicators.
- OOD classification distribution.
- Abstention rate.
- Manual-review rate.
- Decision-support tier distribution.
- Officer override rate.

## 7. Simulated Monitoring

If real future applicant batches or officer interaction logs are unavailable, synthetic batches and simulated officer actions may be used for demonstration.

All simulated information must be visibly labelled as simulated.

## 8. Limitations

- Distribution changes do not necessarily imply reduced predictive performance.
- Historical approval labels do not measure actual repayment performance.
- Prediction drift cannot establish model accuracy without reliable outcome labels.
- PSI thresholds require context and validation.
- Monitoring alerts require investigation rather than automatic model retraining.

## 9. Current Implementation Status

The monitoring methodology is documented as a prototype specification.

Actual drift calculations, dashboard integration, and automation-bias metrics remain to be implemented and tested.

### Initial Data Drift Assessment — Train vs Validation

The training and validation datasets were compared using feature-level mean shifts across six numerical model inputs.

| Feature | Training Mean | Validation Mean | Mean Shift |
|---|---:|---:|---:|
| Person Income | 79,947.50 | 81,617.56 | +2.09% |
| Employee Experience | 5.408 | 5.424 | +0.29% |
| Loan Amount | 9,558.80 | 9,558.80 | 0.00% |
| Loan percentage | 0.140 | 0.13864 | -0.97% |
| Credit History | 5.872 | 5.8539 | -0.31% |
| Credit Score | 632.872 | 632.246 | -0.10% |

**Preliminary observation:** The observed feature-level mean shifts are small, with Person Income showing the largest relative change (+2.09%).

**Limitations:**
- Mean comparisons do not capture changes in distribution shape, variance, or tails.
- These are validation-versus-training comparisons, not evidence of production drift.
- This assessment does not establish that the model is free from drift.
- Further monitoring should include PSI or other distribution-sensitive measures and prediction drift.
- The Loan Amount validation mean must be verified against the actual Aggregate output before treating this table as final.

### Population Stability Index (PSI) — Person Income

**Reference dataset:** CREDITWISE_Train.csv (31,500 records)

**Comparison dataset:** CREDITWISE_Validation.csv (6,750 records)

**Methodology:**
- Person Income was divided into 10 bins using decile boundaries derived from the training dataset.
- The same fixed boundaries were applied to both datasets.
- PSI was calculated using the difference in proportions between corresponding bins.

**Result:**

Person Income PSI = **0.001615**

**Interpretation:**

The PSI is below the conventional 0.10 threshold, indicating little or no significant distribution shift in Person Income between the training and validation datasets.

**Limitations:**
- This is a comparison between training and validation datasets, not production drift monitoring.
- PSI measures distribution changes, not model performance degradation.
- The result covers Person Income only; other numerical features still require separate PSI calculations.
- Conventional PSI thresholds are monitoring guidelines, not statistical guarantees.