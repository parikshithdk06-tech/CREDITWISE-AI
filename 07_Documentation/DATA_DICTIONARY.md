# Verified dataset inspection — 14 Dec 2026

Source: user-uploaded creditwise_loan_data_raw.csv. 45,000 rows, 14 columns, zero missing cells, zero exact duplicate rows. 9 numeric and 5 categorical columns. Target Loan Status: 0 = 35,000; 1 = 10,000. Label semantics require source confirmation; do not interpret as repayment/default without evidence.

| Exact source column | Type | Proposed role |
|---|---|---|
| Age | integer | Audit and quality validation |
| Gender | category | Fairness audit |
| Education | category | Review inclusion |
| Person Income | integer | Candidate predictor |
| Employee Experience | integer | Candidate predictor |
| Home Onwership | category | Candidate predictor; preserve raw spelling |
| Loan Amount | integer | Candidate predictor |
| Loan Intent | category | Candidate predictor |
| Loan interest Rate | decimal | Exclude initially pending feature timing review |
| Loan percentage | decimal | Candidate engineered predictor |
| Credit History | integer | Candidate predictor |
| Credit Score | integer | Candidate predictor |
| Previous Loan | category | Verify semantics before inclusion |
| Loan Status | integer | Target only |

## Quality findings
- Maximum age 144, maximum employment experience 125; 7 rows age >100, 9 age >80, 10 experience >60. Investigate and document exclusions; do not equate unusualness with credit risk.
- Income range 8,000–7,200,766; loan amount 500–35,000; credit score 390–850. Currency and units require verification.
- Loan percentage matches loan amount / income within 0.01 for all rows.
- Mean interest rate by label: 0 = 10.478, 1 = 12.857. Association is not proof of leakage. Exclude until decision-time availability confirmed.
- Majority-class accuracy baseline 77.78%. Use stratified splitting, precision, recall, F1, ROC-AUC, PR-AUC and confusion matrices. Fit transformations on training only.
- Preserve Age and Gender for audit; exclude from initial primary model. This does not guarantee fairness.

Raw CSV inspected locally; not yet committed. No models trained. All preprocessing choices remain provisional until source semantics and validation are agreed.
