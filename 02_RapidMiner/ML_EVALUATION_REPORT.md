# CREDITWISE AI — ML export evaluation and model card

Reproduced from GitHub's existing validation predictions and three dataset splits. Python 3.9+ standard library only. No new training or held-out scoring.

## Provenance and data integrity

- Community benchmark: https://www.kaggle.com/datasets/muhammadmusharraf444/loan-approval-dataset (permission and original class meaning require source confirmation). Historical loan-status classification, not repayment/default probability.
- Stable Application_ID used for matching, not scoring. Exact features listed in CSV; training/preprocessing steps reported by original ML member: categorical encoding for three models, LR normalization. Original handover reports excluded Age/Gender, loan interest rate and previous-loan indicator. Actual fitted preprocessing, random seed, model binary and training reproducibility not independently restored or run.
- Split ID uniqueness and pairwise disjoint IDs verified; validation export matches every ID, raw label and all nine input features. This detects ID leakage, not every possible training/preprocessing leak.

| Split | Rows | Raw False | Raw True |
|---|---:|---:|---:|
| Train | 31,500 | 24,500 | 7,000 |
| Validation | 6,750 | 5,250 | 1,500 |
| Test | 6,750 | 5,250 | 1,500 |

- Validation rows: 6,750; unique IDs and exact matching coverage 100%; every required field nonempty; all six scores finite [0,1] and pairs sum to one (tolerance 1e-8). Raw mapping statuses: {'UNVERIFIED': 6750}.
- Prediction SHA-256: `ae85c4e47e3725e07ffd7c39e7a6004446510ac91b47badd25ab32a1c3957ede`.
- Features: Education, Person Income, Employee Experience, Home Onwership, Loan Amount, Loan Intent, Loan percentage, Credit History, Credit Score. Loan percentage is documented as loan-to-income ratio; confirm original provenance and timing. Person Income/Employee Experience contain extreme values; OOD flags are provisional, not data corrections.

## Independently calculated validation metrics (raw True positive)

Use exported predicted classes for confusion-matrix metrics (do not regenerate from argmax). Use exported True scores for ranking and Brier; AP is step-integrated average precision; PR-AUC is trapezoidal integral of grouped PR curve. Lower Brier is better. Raw True class does not establish approval semantics.

| Model | Accuracy | ROC-AUC | AP | PR-AUC | Precision | Recall | F1 | Brier | TN | FP | FN | TP |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LR | 0.8160 | 0.7853 | 0.6123 | 0.6120 | 0.6021 | 0.5073 | 0.5507 | 0.1297 | 4747 | 503 | 739 | 761 |
| RF | 0.8776 | 0.8567 | 0.7623 | 0.7623 | 0.9720 | 0.4627 | 0.6269 | 0.0969 | 5230 | 20 | 806 | 694 |
| GBT | 0.8686 | 0.8771 | 0.7873 | 0.7873 | 0.7393 | 0.6313 | 0.6810 | 0.0917 | 4916 | 334 | 553 | 947 |

GBT was selected by the original ML team based on validation discrimination and balanced precision/recall (not highest accuracy alone).

## Held-out test (team-reported only)

The original ML handover reported selected GBT test accuracy **87.47%**, ROC-AUC **0.891**, TN 4923, FP 327, FN 519, TP 981 on 6,750 test rows; precision 75.00%, recall 65.40%, F1 69.87% from that matrix. Raw held-out scored predictions were not located at checked repository paths, so independent test AP/PR-AUC/Brier cannot be established. Do not substitute validation metrics for test metrics.

## Calibration diagnostic

![Validation reliability diagram](validation_reliability.svg)

The chart is generated from actual validation scores (not test or production), with bin counts available in the script's metric results. No calibrated probabilities or true approval/default likelihood claimed.

## Reproduction and operational limitations

- Existing Altair live process: `CREDITWISE_Live_Prediction.rmp`. It references a local repository trained GBT object (CREDITWISE_GBT_Trained_Model), constructs an example set, applies the model and generates/selects output attributes. The process alone is not a portable trained-model artifact or API; verify the trained objects and preprocessing in original Altair workspace. Training was not repeated for the submission.
- The canonical batch prediction export `05_Exports/model_predictions.csv` stays unchanged and is used by Mendix with the matched governance CSV. See integration contract and governance validation report. This script rejects malformed required fields, invalid scores and duplicate/unmatched IDs; it performs no online prediction.
- Demographic group audit on raw True predictions is available in `03_Decision_Engine/GOVERNANCE_VALIDATION_REPORT.md`; protected fields are audit only. No validated approval or default semantics. Do not use reversed simulated scores as real probabilities.
- Metric sanity: 5 deterministic checks passed (perfect, reversed and tied AUC, tied AP and Brier). Actual split/export checks passed; training leakage beyond ID separation, independent calibration, live prediction reproducibility and permission review remain open.

```bash
python 02_RapidMiner/evaluate_exports.py --dataset-dir 01_Dataset --predictions 05_Exports/model_predictions.csv --out 02_RapidMiner
```
