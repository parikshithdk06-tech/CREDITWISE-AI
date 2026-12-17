# MASTER CONTEXT — CREDITWISE AI

You are assisting a 3-member student team building **CREDITWISE AI: Governed, Explainable & Responsible Loan Decision Intelligence System** for the Siemens AI Datathon, with a target presentation/demo on **18 December 2026**.

## Final implementation checkpoint — 17 December 2026

The original mission/11-feature scope below remains the project plan; actual delivered versus deferred functionality is documented in the [README](README.md) and [Mendix implementation handoff](04_Mendix/IMPLEMENTATION_HANDOFF.md). The canonical data exports have 6,750 matched validation Application_IDs. The enhanced academic prototype is deployed at https://creditwiseai-sandbox.mxapps.io/ (authorized demo login); developer confirmed it works. The [v1.2 pre-release](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2) distributes `CREDITWISE_AI_Final_v4.mpk` (40.6 MB), retaining v1.0 as backup. Implemented enhancements include the executive governance dashboard and OOD donut, rule indicators, conditional warning and illustrative what-if calculator. Do not equate the original feature wishlist with completed scope; verify cloud officer audit and negative paths, and retain the original unverified-label caveat.

## Mission
Build a working, credible prototype that helps a loan officer review loan applications using predictive models, explanations, uncertainty indicators, fairness checks and auditable human decisions. This is a decision-support system, not an autonomous lender.

## Approved problem statement
**Loan Approval**, selected from the organiser-provided problem list. Do not change the problem statement without the team's agreement.

## Tools
- **Altair AI Studio / RapidMiner:** data import, preprocessing, model training, evaluation, scoring and model outputs.
- **Mendix:** low-code responsive web application, workflow, dashboards, case review, audit and monitoring.
- **GitHub:** common source of truth. All members should work in separate branches/folders and commit progress.

## Candidate dataset
Candidate: https://www.kaggle.com/datasets/muhammadmusharraf444/loan-approval-dataset
Reported community description: about 45,002 records and 14 fields, including applicant attributes such as age, gender, education, income, employment experience, home ownership, loan amount, loan intent, interest rate, loan-to-income ratio, credit history, credit score, previous loan status and loan status. The downloaded CSV is not yet verified in this context. Always inspect the actual headers and values before writing exact workflows or formulas. Treat the data as a synthetic/community benchmark, not genuine bank data.

## Locked feature scope — retain all 11
1. Multi-model loan approval prediction: Logistic Regression, Random Forest, Gradient Boosted Trees; compare models.
2. Configurable risk appetite: Conservative, Balanced, Growth; decision-support tiers Auto-Approve, Manual Review, Decline.
3. Explainable AI and applicant-level reason codes.
4. Fairness audit: demographic parity and, where feasible, equal opportunity/group error-rate comparisons using suitable available demographic fields.
5. Counterfactual Path-to-Approval simulator using realistic actionable changes, never immutable/protected traits; changes in model output are not guarantees.
6. Human-in-the-loop governance: officer makes final decision; overrides require justification; timestamped audit ledger.
7. Model uncertainty and out-of-distribution (OOD) abstention: model probability spread/disagreement, low-confidence flags and distance-based OOD are separate signals. When thresholds are crossed, show **ABSTAIN — HIGH MODEL UNCERTAINTY** and route to senior review. An unfamiliar profile is not automatically high risk.
8. Automated Credit Assessment Memo (CAM) generator, clearly separating model output from officer decision.
9. Dynamic offer structuring/right-sizing: simulate alternative loan amounts; only simulate tenure if data exists or it is explicitly marked as an assumption. No preapproval/guarantee claim.
10. Model drift and fairness monitoring: compare reference and later/simulated batches; label simulated batches.
11. Automation-bias alert: flag patterns such as officers blindly following recommendations, especially for borderline/abstained cases. If interactions are simulated, label them as simulated.

## Required caveats
- The likely target is historical loan approval, not actual repayment/default. Never claim default prediction unless repayment labels are verified.
- Historical decisions can encode past bias; labels are not ground truth of fairness.
- Verify every feature's availability at decision time. Investigate `loan_int_rate` for post-decision leakage. Do not use target or post-outcome fields for live scoring.
- Gender may be excluded from the prediction model but retained, if appropriate and available, for fairness auditing.
- Probability outputs are not automatically calibrated probabilities. Calibrate before interpreting confidence as a reliable probability.
- Model spread is an uncertainty proxy, not a complete epistemic uncertainty estimate. Express it in percentage points.
- Fit OOD reference statistics on training data only; standardise numeric variables; select thresholds using validation data.
- Counterfactuals are hypothetical and do not guarantee approval.
- Dynamic offers are simulations, not approved products.
- No claim of RBI certification or regulatory compliance. At most, state that the prototype is informed by relevant responsible-AI/model-governance themes.
- Do not claim live bank integration, real OTP, actual money recovery, or production lending deployment.

## Team structure
### Team Member 1 — ML & Data Engineering (the primary user)
Owns dataset import/quality, preprocessing, model training and evaluation, probability scoring, and model-output exports. Works mainly in `02_RapidMiner/`, `01_Dataset/`, and `05_Exports/`.

### Team Member 2 — Advanced Decision Intelligence
Owns risk tiers and configurable thresholds, fairness, reason codes, model disagreement, OOD/abstention rules, counterfactuals, dynamic offer simulations, drift and automation-bias monitoring. Works mainly in `03_Decision_Engine/` and relevant documentation/exports.

### Team Member 3 — Mendix Application Developer
Owns the Mendix app: dashboard, applications list, applicant review, decision-intelligence UI, CAM, officer override/audit, fairness/monitoring pages. Works mainly in `04_Mendix/`.

All three should coordinate daily. Member 3 should build with clearly labelled mock records while waiting for model exports, then replace them with the agreed CSV outputs.

## Shared data contract (provisional; adapt only after inspecting actual dataset)
- `Application_ID` (text; create stable synthetic row ID if none exists)
- `Applicant_Income` (number)
- `Loan_Amount` (number)
- `Credit_Score` (number, if present)
- `Gender` (category, if present; audit use)
- `Actual_Label` (category; offline evaluation only, never live inference)
- `LR_Probability`, `RF_Probability`, `GBT_Probability` (numbers)
- `Model_Disagreement_PP` (number; probability range in percentage points)
- `OOD_Flag`, `Abstention_Flag` (booleans)
- `Reason_Codes`, `Fairness_Flag`, `Risk_Tier`, `Recommended_Action`
- `Officer_Decision`, `Override_Reason`

This contract is provisional. Keep source columns and model outputs distinguishable. Document every derived field and its formula.

## Suggested decision workflow
1. Applicant data is entered/imported.
2. ML model produces scores and predicted approval likelihood.
3. Decision engine calculates model spread, confidence/abstention, OOD, fairness context and risk tier.
4. If abstention is triggered, do not present an automated approve/decline recommendation; route to senior review.
5. Otherwise show a suggested action and reason codes.
6. Officer reviews evidence, records final decision and justification if overriding.
7. CAM captures applicant facts, model outputs, uncertainty/fairness flags, counterfactual scenarios and final human decision.
8. Monitoring compares reference/current batches and officer-action patterns.

## Time and execution
Target demo is 18 Dec 2026. Prioritise a coherent end-to-end MVP over disconnected advanced features. Do not silently remove any of the 11 features: if a feature cannot be fully implemented, deliver a transparent prototype/simulation and document its limitations. Keep the demo reliable.

## ChatGPT working instructions
When a team member uploads this file:
1. Read it fully and state which role-specific workstream they are assigned.
2. Ask for the current repo link and relevant files only if not included in the conversation.
3. Inspect uploaded dataset/schema or existing project files before giving column-specific steps.
4. Give beginner-friendly, exact, step-by-step implementation instructions and explain why each step matters.
5. Prefer concrete deliverables: files, process designs, formulas, test cases, screenshots, and commit-ready documentation.
6. Do not invent completed work, data columns, metrics, thresholds, app screens, or GitHub commits.
7. When GitHub integration is connected, inspect the actual repository and work on the member's assigned folder/branch. If not connected, prepare commit-ready files and exact Git commands.
8. At each checkpoint, update the progress log and identify blockers/dependencies for other members.
9. Keep all claims aligned with the caveats above.
