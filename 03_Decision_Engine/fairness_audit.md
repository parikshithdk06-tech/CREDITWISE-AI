# CREDITWISE AI — Fairness Audit

## 1. Purpose

The fairness audit evaluates whether model predictions and decision-support outcomes differ across demographic groups.

The objective is to identify potential disparities, not to claim that a model is automatically fair because a metric is within a particular range.

## 2. Protected Attributes

The audit will consider:
- Gender
- Age groups, where reliable age data is available

These attributes are retained for auditing and must not be introduced into the primary model's decision inputs.

## 3. Evaluation Metrics

### Demographic Parity

Compare the positive prediction rate across groups:

`Positive Prediction Rate = Number of positive predictions / Total group applications`

Report the difference between group rates.

### Equal Opportunity

Compare true positive rates across groups:

`TPR = True Positives / (True Positives + False Negatives)`

This measures whether actual historically approved applications receive positive predictions at comparable rates.

### Additional Metrics

Where sample sizes permit, also report:
- False positive rate by group.
- False negative rate by group.
- Selection-rate ratios.
- Group sample sizes.

## 4. Evaluation Procedure

1. Obtain the complete audit dataset containing demographic attributes.
2. Join model predictions using Application_ID.
3. Define age groups before inspecting group outcomes.
4. Calculate metrics separately for each group.
5. Report group sample sizes alongside every metric.
6. Investigate substantial disparities and possible data-quality issues.

## 5. Important Limitations

- The original dataset's historical approval decisions may contain historical bias.
- Demographic parity and equal opportunity measure different concepts and may conflict.
- Small groups produce unstable estimates.
- Historical approval labels are not equivalent to actual repayment outcomes.
- A lack of observed disparity does not prove the absence of discrimination.
- Protected attributes must not be used to recommend adverse individual decisions.

## 6. Current Implementation Status

The split datasets inspected so far do not contain Age or Gender. A complete audit dataset is required before demographic fairness metrics can be calculated.

This document defines the proposed audit methodology. No fairness result or certification is claimed until the audit has been executed and reviewed.
### Historical Approval Rate Audit — Gender

The complete dataset contains 45,000 applicants.

| Gender | Applicants | Historical Approval Rate |
|---|---:|---:|
| Male | 24,841 | 22.2012% |
| Female | 20,159 | 22.2481% |

**Observed difference:** Female historical approval rate is approximately 0.047 percentage points higher than the male rate.

**Interpretation:** The observed historical approval rates are very similar across the two gender groups.

**Limitations:**
- This compares historical decisions, not model predictions.
- Similar approval rates do not establish fairness or absence of discrimination.
- Equal opportunity and group error-rate comparisons require model predictions and suitable outcome labels.
- Historical decisions may themselves contain bias.
- This analysis does not establish causal effects of gender on loan approval.

### Historical Approval Rate Audit — Age Groups

| Age Group | Applicants | Historical Approval Rate |
|---|---:|---:|
| 18–25 | 20,441 | 23.3942% |
| 26–35 | 20,073 | 21.3122% |
| 36–50 | 4,158 | 20.6109% |
| Above 50 | 328 | 25.3049% |

**Observations:**
- The 18–25 group has a 23.39% historical approval rate.
- The 36–50 group has the lowest rate at 20.61%.
- The above-50 group has the highest rate at 25.30%, but its small sample size (328) limits confidence in this comparison.
- The maximum observed difference between age groups is approximately 4.69 percentage points.

**Limitations:**
- These are historical approval-rate comparisons, not model fairness metrics.
- Differences may reflect other applicant characteristics and historical decision patterns.
- Small groups require cautious interpretation.
- Equal opportunity and group error-rate comparisons remain pending model predictions.
- Age and gender are retained for audit purposes and must not be used as counterfactual improvement recommendations.