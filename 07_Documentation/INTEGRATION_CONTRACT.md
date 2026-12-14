# CREDITWISE AI — Integration Contract (Provisional)

This contract connects Team 1's ML exports, Team 2's decision-engine outputs and Team 3's Mendix entities. Finalise exact fields after inspecting the downloaded dataset.

## Identifiers
- `Application_ID`: text, unique and stable across every export.
- Never rely on CSV row order as the identifier.

## Source applicant fields
| Field | Type | Notes |
|---|---|---|
| Applicant_Income | Decimal | Map from verified source column |
| Loan_Amount | Decimal | Map from verified source column |
| Credit_Score | Integer/Decimal | Only if present |
| Gender | Text/category | Audit use where appropriate; exclude from primary model initially |
| Actual_Label | Text/category | Offline evaluation only; never live scoring input |

## Model outputs
| Field | Type | Owner |
|---|---|---|
| LR_Probability | Decimal | Team 1 |
| RF_Probability | Decimal | Team 1 |
| GBT_Probability | Decimal | Team 1 |
| Predicted_Class | Text/category | Team 1 |
| Selected_Model | Text | Team 1 |
| Model_Disagreement_PP | Decimal | Team 2 |

## Decision-engine outputs
| Field | Type | Owner |
|---|---|---|
| Risk_Appetite | Text: Conservative/Balanced/Growth | Team 2 |
| Risk_Tier | Text | Team 2 |
| Recommended_Action | Text | Team 2 |
| OOD_Flag | Boolean | Team 2 |
| Low_Confidence_Flag | Boolean | Team 2 |
| Abstention_Flag | Boolean | Team 2 |
| Reason_Codes | Text or associated list | Team 2 |
| Fairness_Flag | Text | Team 2 |
| Counterfactual_Amount | Decimal, nullable | Team 2 |
| Counterfactual_Term | Decimal, nullable | Team 2; only if source or explicitly simulated |

## Human workflow fields
| Field | Type | Notes |
|---|---|---|
| Officer_Decision | Text/category | Final human decision |
| Officer_ID | Text | Demo-safe identifier |
| Decision_Timestamp | DateTime | Audit timestamp |
| Override_Reason | Text | Required when overriding |
| CAM_Text / CAM_Record | Text or entity relation | Generated memo |

## Integration rules
1. Team 1 exports one row per application and includes all three model scores where available.
2. Team 2 joins outputs using `Application_ID`, never row number.
3. Team 3 imports the combined output and keeps model fields separate from human decision fields.
4. `Actual_Label` is excluded from live inference and officer decision logic.
5. Missing fields are nullable or omitted; do not fabricate them.
6. Any simulated value must have a visible simulation marker and be documented.
7. Abstention takes precedence over ordinary risk tiering.
8. Agree on probability scale (0–1 or 0–100) and document it. Prefer 0–1 in CSV, display as percentage in UI.
9. Use UTF-8 CSV and stable decimal formatting.
