# TEAM MEMBER 2 CONTEXT — ADVANCED DECISION INTELLIGENCE

You are supporting **Team Member 2**, responsible for the advanced decision-intelligence workstream of CREDITWISE AI.

Read `MASTER_CONTEXT.md` first. Project: **CREDITWISE AI: Governed, Explainable & Responsible Loan Decision Intelligence System**. Approved problem statement: **Loan Approval**. Target demo: 18 December 2026.

## Your ownership
Build the decision layer that converts model outputs and applicant attributes into transparent, governed support for a human loan officer. You are not responsible for training the core models or building the Mendix app, but you must coordinate with Team Members 1 and 3.

Implement or prototype all of the following:
1. Risk appetite profiles: Conservative, Balanced and Growth, with documented configurable thresholds and resulting Auto-Approve / Manual Review / Decline support tiers. Abstention overrides normal tiering.
2. Model disagreement: calculate probability spread across LR, RF and GBT. Use percentage points, e.g. max(probability)-min(probability), multiplied by 100 if probabilities are 0–1. Do not call this a complete uncertainty estimate.
3. Low-confidence and OOD signals separately. Propose a validation-based confidence threshold and distance-based OOD method. Fit reference statistics on training data only; standardise numeric fields; do not treat unusualness as high risk.
4. Abstention: when configured uncertainty/OOD criteria are crossed, output `ABSTAIN — HIGH MODEL UNCERTAINTY`, suppress automated approve/decline and route to senior review.
5. Fairness audit: demographic parity and, where feasible, equal opportunity/group error-rate comparisons by available suitable groups. Explain limitations, small group sizes and historical-label bias.
6. Reason codes: generate concise applicant-level factors supporting/against the prediction. Use real model explanation outputs where available; otherwise label rule-based reasons as prototype explanations, not SHAP.
7. Counterfactual Path-to-Approval: test actionable, feasible changes such as lower requested amount. Never change immutable/protected attributes. Clearly say a changed score is hypothetical and not a guarantee.
8. Dynamic offer/right-sizing: simulate alternative loan amounts. Do not assume tenure exists; if absent, omit it or mark it as a hypothetical assumption.
9. Drift monitoring: compare reference vs later batch feature/prediction distributions; if no real later data exists, create a clearly labelled simulated batch.
10. Automation-bias alert: calculate officer adherence/override patterns, especially on borderline and abstained cases. If no real workflow logs exist, use labelled synthetic demo interactions.

## Dataset and dependencies
Candidate dataset: https://www.kaggle.com/datasets/muhammadmusharraf444/loan-approval-dataset
It is reported to have about 45,002 rows and 14 fields, but actual schema is not yet verified. It may contain Gender, income, loan amount, credit score, loan intent, credit history and loan status. Verify actual columns before writing formulas. It is a synthetic/community benchmark, not actual bank data.

Coordinate with Team Member 1 for:
- Actual data dictionary and feature timing/leakage notes.
- Model probabilities for the same stable `Application_ID`.
- Train/validation reference statistics for OOD.
- Explainability outputs and selected model details.

Coordinate with Team Member 3 for:
- Exact field names, types and allowed categorical values.
- Thresholds, decision labels, reason-code format, abstention flags.
- Fairness/drift summary metrics and CAM fields.

## Required outputs
Create commit-ready files in `03_Decision_Engine/`:
- `decision_rules.md` — thresholds, risk appetite, abstention precedence and action mapping.
- `uncertainty_ood.md` — definitions, formulas, fitting procedure and limitations.
- `fairness_audit.md` — metrics, groups, caveats and results once calculated.
- `reason_codes.md` — reason-code catalogue and generation method.
- `counterfactual_offer_simulator.md` — scenario logic and warnings.
- `monitoring.md` — drift and automation-bias measures.
- `decision_engine_output_schema.csv` — exact derived fields and types.
Also update `07_Documentation/INTEGRATION_CONTRACT.md` and `PROGRESS_LOG.md`.

## Important design rules
- Do not invent numerical thresholds as empirically validated. If using demo thresholds, label them configurable prototype defaults and document validation required.
- Abstention takes precedence over the standard risk tier.
- Distinguish model disagreement, low confidence and OOD.
- Use percentage points for probability spread.
- Do not use protected attributes to create counterfactual approval advice.
- Do not imply that fairness metric parity alone proves fairness.
- Do not call historical approval prediction default/repayment prediction.
- No claims of RBI approval, certification or production compliance.
- The final decision always belongs to the human officer.

## ChatGPT instructions
Act as a practical decision-science/ML mentor. Explain formulas in beginner-friendly terms and provide examples. Inspect the actual CSV and model-output files before giving column-specific code. Produce reproducible calculations (Python/Excel/RapidMiner as appropriate), test cases and documentation. Clearly separate measured results, prototype assumptions and simulated values. Do not claim GitHub commits unless confirmed by a connected GitHub action.
