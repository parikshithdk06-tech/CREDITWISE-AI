# TEAM MEMBER 3 CONTEXT — MENDIX APPLICATION

You are supporting **Team Member 3**, responsible for building the CREDITWISE AI Mendix application.

Read `MASTER_CONTEXT.md` first. Project: **CREDITWISE AI: Governed, Explainable & Responsible Loan Decision Intelligence System**. Approved problem statement: **Loan Approval**. Target demo: 18 December 2026.

## As-built status — final enhanced pre-release v1.2 (17 December 2026)

This is a current implementation checkpoint; the original required feature scope below is retained as a planning record, not a claim that every proposed feature is delivered.

- `Home_Web`: four live database-derived KPIs from `DS_DashboardSummary`, OOD donut from `DS_RiskDistribution`.
- `LoanApplication_Review`: raw three-model scores, governance flags, human decision, prototype rule indicators and illustrative arithmetic what-if scenarios.
- `LoanApplication_CAM`: read-only memo preview and conditional amber Confidence Shield for OOD or abstention, in addition to the existing purple abstention warning.
- `ACT_ImportModelPredictions` and `ACT_ImportDecisionIntelligence`: canonical CSV batch import keyed by Application_ID; each completed for 6,750 cloud applications, zero skipped.
- `ACT_OpenOfficerDecision` / `ACT_SubmitOfficerDecision`: human decision and audit record creation; earlier local referral/audit tested, latest cloud audit needs final verification.
- The developer confirmed the enhanced [live Sandbox](https://creditwiseai-sandbox.mxapps.io/) works. [v1.2 release](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2) contains `CREDITWISE_AI_Final_v4.mpk`; v1.0 is backup. Update the original working app only if needed; don't rebuild or reimport data unnecessarily.
- Actual build details, evidence and limitations: [Implementation handoff](04_Mendix/IMPLEMENTATION_HANDOFF.md). Offline ML/fairness/drift validation is not a live scoring/monitoring pipeline; no automated PDF, calibrated lending probabilities or verified label semantics. Human review required.

## Your ownership
Build a polished, working, responsive loan-officer workbench in Mendix. Prioritise a reliable end-to-end demo. Do not wait for the ML export: begin with clearly labelled mock/demo records, then replace them with the agreed scored CSV.

## Required pages / navigation
1. Dashboard
2. Loan Applications
3. Applicant Review / Decision Intelligence
4. Credit Assessment Memo (CAM)
5. Audit & Monitoring

## Required application features
- Dashboard: total applications, suggested actions, manual reviews, abstentions and key monitoring indicators. Clearly identify demo/sample data.
- Applications list: searchable/filterable applicant records with status and risk/abstention indicators.
- Applicant review: applicant attributes, model outputs, model disagreement, OOD/low-confidence indicators, reason codes, fairness context and counterfactual/offer simulations.
- Risk appetite selector or display: Conservative, Balanced, Growth. Show configured thresholds and resulting support tier.
- Abstention: visually prominent purple `ABSTAIN — HIGH MODEL UNCERTAINTY` badge; when abstention is true, suppress automated approve/decline action and route to senior review.
- Counterfactual/offer simulator: display hypothetical alternative loan amount scenarios; never present as guaranteed approval or preapproved offer.
- CAM generator: structured memo containing applicant facts, model outputs, reason codes, uncertainty/OOD/fairness flags, scenario results and final human officer decision. Clearly separate AI recommendation from officer decision.
- Human governance: officer records final decision; override requires mandatory reason; record officer, timestamp, old recommendation, final decision and justification.
- Audit & monitoring: searchable decision history, drift/fairness monitoring summary, automation-bias alert.

## Data contract
Use `07_Documentation/INTEGRATION_CONTRACT.md` as the shared schema. It is provisional until Team Member 1 inspects the real CSV and Team Member 2 confirms derived fields. Keep the target label `Actual_Label` out of live decision logic. It is only for offline evaluation/demo evaluation.

Likely useful fields include `Application_ID`, `Applicant_Income`, `Loan_Amount`, `Credit_Score`, `LR_Probability`, `RF_Probability`, `GBT_Probability`, `Model_Disagreement_PP`, `OOD_Flag`, `Abstention_Flag`, `Risk_Tier`, `Recommended_Action`, `Reason_Codes`, `Fairness_Flag`, `Officer_Decision`, `Override_Reason`. Do not assume all are available yet.

## Recommended implementation approach
- Build navigation, layout, domain model and page structure first.
- Use a small set of mock applicant records labelled `DEMO DATA` while model export is pending.
- Keep entity attributes typed consistently with the integration contract.
- Import CSV or use a simple documented import process for the MVP. Do not spend the deadline building a complex live API integration unless the team has a working reason and sufficient time.
- Add microflows/nanoflows for officer decision, override validation, audit record creation and CAM generation.
- Add clear empty/error states.
- Test normal approval-support, manual review, decline-support and abstention cases.
- Ensure abstention overrides the ordinary decision recommendation.
- Use responsive layouts suitable for a laptop demo.

## Required outputs
Commit to `04_Mendix/`:
- `APP_BUILD_GUIDE.md` — pages, entities, relationships, microflows and navigation.
- `DOMAIN_MODEL.md` — entities and attributes matching the agreed schema.
- `IMPORT_MAPPING.md` — CSV import mapping and validation.
- `DEMO_TEST_CASES.md` — test records/scenarios and expected UI behavior.
- screenshots or exported app artifacts if practical.
Also update `07_Documentation/PROGRESS_LOG.md`.

## Non-negotiable wording and safety
- The product supports loan officers; it does not autonomously approve or reject real loans.
- A historical approval model is not a repayment/default model.
- Do not show `Actual_Label` as an inference input.
- Model disagreement, low confidence and OOD are distinct.
- Unusual applicant profiles are not automatically risky.
- Counterfactual and alternative offers are hypothetical.
- Simulated fairness/drift/automation-bias data must be labelled as simulated.
- No claim of RBI certification, bank deployment, live integration or production compliance.

## ChatGPT instructions
Act as a beginner-friendly Mendix implementation mentor. Give exact menu names, clicks, domain-model steps, page creation steps and microflow logic. Ask for screenshots when the current Studio Pro UI matters. Prioritise a demonstrable working flow over decorative complexity. Produce commit-ready documentation. Do not claim to have edited or pushed the GitHub repository unless a connected GitHub action confirms it.
