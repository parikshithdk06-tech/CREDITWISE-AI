# CREDITWISE AI — Data Dictionary

**Version:** 1.0  
**Date:** 15 December 2026  
**Source:** CREDITWISE_Train.csv, CREDITWISE_Validation.csv, CREDITWISE_Test.csv  
**Owner:** Team Member 2 — Decision Intelligence

## 1. Dataset Overview

The project uses a cleaned dataset divided into three separate subsets.

| Dataset | Records | Split |
|---|---:|---:|
| Training | 31,500 | 70% |
| Validation | 6,750 | 15% |
| Test | 6,750 | 15% |
| **Total** | **45,000** | **100%** |

All three datasets contain 11 columns with matching schemas.

## 2. Data Quality Assessment

| Quality Check | Training | Validation | Test |
|---|---:|---:|---:|
| Missing values | 0 | 0 | 0 |
| Duplicate rows | 0 | 0 | 0 |
| Duplicate Application IDs | 0 | 0 | 0 |
| Unique Application IDs | 31,500 | 6,750 | 6,750 |

No Application_ID overlaps were detected between the three datasets.

## 3. Column Definitions

| Column | Data Type | Classification | Intended Use |
|---|---|---|---|
| Loan Status | Boolean | Target | Offline model evaluation |
| Education | Categorical | Input candidate | Applicant context and subgroup analysis |
| Person Income | Integer | Numeric input | Risk assessment and OOD |
| Employee Experience | Integer | Numeric input | Risk assessment and OOD |
| Home Onwership | Categorical | Input candidate | Applicant context and subgroup analysis |
| Loan Amount | Integer | Numeric input | Risk assessment, counterfactual and offer simulation |
| Loan Intent | Categorical | Input candidate | Risk assessment and OOD |
| Loan percentage | Float | Input candidate; definition pending | Conditional use after timing verification |
| Credit History | Integer | Numeric input | Risk assessment and OOD |
| Credit Score | Integer | Numeric input | Risk assessment and OOD |
| Application_ID | Integer | Identifier | Record identification and joining |

## 4. Categorical Values

**Education**
- High School
- Associate
- Bachelor
- Master
- Doctorate

**Home Onwership**
- RENT
- MORTGAGE
- OWN
- OTHER

**Loan Intent**
- EDUCATION
- MEDICAL
- VENTURE
- PERSONAL
- DEBTCONSOLIDATION
- HOMEIMPROVEMENT

All listed categories are present across the three dataset splits.

## 5. Training Set Numerical Reference Statistics

| Feature | Minimum | Median | Maximum |
|---|---:|---:|---:|
| Person Income | 8,000 | 66,972.5 | 7,200,766 |
| Employee Experience | 0 | 4 | 125 |
| Loan Amount | 500 | 8,000 | 35,000 |
| Loan percentage | 0.00 | 0.12 | 0.62 |
| Credit History | 2 | 4 | 30 |
| Credit Score | 390 | 640 | 850 |

These statistics are descriptive and are not yet approved OOD reference parameters.

## 6. Target Distribution

Training:
- False: 24,500 (77.78%)
- True: 7,000 (22.22%)

Validation:
- False: 5,250 (77.78%)
- True: 1,500 (22.22%)

Test:
- False: 5,250 (77.78%)
- True: 1,500 (22.22%)

The exact business interpretation of the Boolean target values must be confirmed by the ML team.

## 7. Data Quality Observations and Pending Verification

1. The column `Home Onwership` contains a spelling error. Preserve the source field until the team agrees on a canonical name such as `Home_Ownership`.

2. `Loan percentage` requires a formal definition. Confirm whether it represents loan-to-income ratio, interest rate or another measure.

3. `Loan percentage` must be checked for decision-time availability before being used for live prediction. Its correlation with the training target is approximately 0.383, which warrants further investigation but does not independently establish leakage.

4. Extreme values were observed in Person Income and Employee Experience. The training set includes Person Income of 7,200,766 and Employee Experience of 125. Their validity and treatment require confirmation from the ML team.

5. The dataset does not contain Gender, Age, Race or Marital Status. Demographic fairness analysis is therefore limited. Education and home ownership can be examined as available subgroups but should not be treated as substitutes for protected-demographic auditing.

6. No Loan Tenure field is available. Tenure must be omitted from actual loan simulations unless explicitly introduced as a hypothetical assumption.

## 8. Intended Use by Decision Intelligence Engine

| Feature | Intended Application |
|---|---|
| Person Income | Risk explanations, OOD |
| Employee Experience | Risk explanations, OOD |
| Loan Amount | Risk assessment, counterfactuals, right-sizing |
| Credit History | Risk explanations, OOD |
| Credit Score | Risk explanations, OOD |
| Education | Subgroup analysis |
| Home Onwership | Subgroup analysis |
| Loan Intent | Applicant context, OOD |
| Loan Status | Offline evaluation only |
| Application_ID | Identification and joining only |

## 9. Dataset Split Usage

- Training: Fit reference statistics for OOD detection.
- Validation: Select confidence and OOD thresholds.
- Test: Independent evaluation of the final decision engine.

Application_ID must not be used as a predictive feature or as an OOD distance variable.

Loan Status must never be used as a live inference input.

## 10. Outstanding Dependencies

- ML team confirmation of target-label meaning.
- ML team confirmation of Loan percentage definition and feature timing.
- ML team investigation of extreme numerical values.
- ML team confirmation of the actual model feature list.
- Agreement on canonical field names with the Mendix developer.

---

**Important:** This dataset is a synthetic/community benchmark and must not be represented as actual bank applicant data.D