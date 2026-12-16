# CREDITWISE AI – Model Comparison and Final Evaluation

## 1. Dataset Configuration

- Total records: 45,000
- Training partition: 31,500 (before cleaning)
- Validation records: 6,750
- Testing records: 6,750
- Split ratio: 70:15:15
- Platform: Altair AI Studio (RapidMiner)

## 2. Validation Model Comparison

| Metric | Logistic Regression | Random Forest | Gradient Boosted Trees |
|---|---:|---:|---:|
| Accuracy | 81.60% | 87.76% | 86.86% |
| ROC-AUC | 0.785 | 0.857 | 0.877 |
| Precision | 60.21% | 97.20% | 73.93% |
| Recall | 50.73% | 46.27% | 63.13% |
| F1-score | 55.07% | 62.69% | 68.10% |
| Specificity | 90.42% | 99.62% | 93.64% |

Positive class: true.

## 3. Final Model Selection

Gradient Boosted Trees was selected as the primary predictive model because:

- It achieved the highest validation ROC-AUC.
- It achieved the highest positive-class recall.
- It achieved the highest F1-score.
- It provided a better balance between precision and recall.
- It can capture nonlinear relationships between applicant characteristics.

Random Forest and Logistic Regression remain supporting models for model comparison and the proposed model-disagreement mechanism.

## 4. Final Held-Out Test Performance

| Metric | Gradient Boosted Trees |
|---|---:|
| Accuracy | 87.47% |
| ROC-AUC | 0.891 |
| Precision | 75.00% |
| Recall | 65.40% |
| F1-score | 69.87% |
| Specificity | 93.77% |
| Test records | 6,750 |

## 5. Confusion Matrix

| Prediction | Actual False | Actual True |
|---|---:|---:|
| Predicted False | 4923 | 519 |
| Predicted True | 327 | 981 |

Correct predictions: 5,904

Incorrect predictions: 846

## 6. Responsible AI and Governance

The selected model serves as the predictive foundation of CREDITWISE AI.

The proposed decision intelligence layer incorporates:

- Configurable risk appetite modes
- Three-tier decision recommendations
- Model disagreement and uncertainty-based abstention
- Explainable decision reason codes
- Fairness auditing
- Counterfactual recommendations
- Human oversight and decision audit trails

## 7. Limitations

- The model predicts dataset loan-status labels, not actual repayment or default risk.
- Model confidence scores are not necessarily calibrated probabilities.
- Dataset performance does not guarantee real-world lending performance.
- Fairness requires separate evaluation.
- The system is a decision-support prototype, not an autonomous lending authority.

## 8. Conclusion

Gradient Boosted Trees provides the strongest overall validation performance based on ROC-AUC and F1-score. Its held-out test ROC-AUC of 0.891 demonstrates promising classification performance on the supplied dataset.

CREDITWISE AI combines predictive modelling with a proposed responsible and human-governed decision intelligence framework.
