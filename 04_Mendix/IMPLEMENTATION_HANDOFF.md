# CREDITWISE AI — Member 3 Mendix implementation handoff

**Status as of 17 December 2026, 15:53 IST:** working local academic prototype; core batch integration and officer workflow tested. Native app is in the Mendix Team Server repository, not in this GitHub repository. Do not use this prototype for real lending.

## Platform and source control

- App: CREDITWISE AI, Mendix Studio Pro 11.12.9 Beta.
- Main module: `MyFirstModule`. Native branch: `main`.
- At 15:46 IST the developer completed Commit and Push; the Changes panel was empty and the IDE showed 0 incoming/0 outgoing commits. Commit message entered: `Integrate ML predictions, decision intelligence, applicant review, officer decisions and audit trail.` Native revision hash not captured.
- Developer exported a local .mpk backup with **No data** selected. This package is not yet uploaded to GitHub. To reproduce on another machine, import the package, run locally and import the two canonical CSVs in order.
- GitHub documentation branch: `team3-mendix-final`, based on main commit `62eae8ed9388a7b39ddb2b245f2a8aefd1626055` (merged decision engine PR #2); no changes to teammate models, CSVs or main in this update.

## Implemented features

| Area | Status |
|---|---|
| Dashboard and loan application table | Implemented and previously demonstrated |
| Model and governance CSV upload/import | Implemented; matched inputs by Application_ID |
| Applicant review | Tested, displays source scores, governance flags and separate human decision |
| Model disagreement and purple abstention | Tested for normal and potential-OOD records |
| Human decision workflow | Referral tested; prior high-disagreement/missing-governance approval block reported |
| Officer audit trail | Referral confirmation observed; record visible per developer |
| Source control and local app backup | Completed by developer |
| CAM, counterfactual offers, additional monitoring | Teammate work pending integration; not claimed complete |
| Production security, exhaustive negative tests | Not verified; local demo only |

## Existing implementation — do not rebuild

Pages: `Home_Web`, `LoanApplication_Overview`, `LoanApplication_NewEdit`, `LoanApplication_Review`, `PredictionUpload_New`, `OfficerDecisionInput_Decision`, `AuditRecord_Overview`.

Persistent entities: `LoanApplication`, `AuditRecord`, `PredictionUpload` (System.FileDocument specialization). Nonpersistent helper entities: `OfficerDecisionInput`, `DashboardSummary`, `RiskDistribution`. Associations: `AuditRecord_LoanApplication`, `OfficerDecisionInput_LoanApplication`. Officer input uses `ENUM_OfficerDecision` captions Approve, Reject and Refer to Senior Review. Verify internal enum identifiers in the IDE.

Microflows: `ACT_ImportModelPredictions`, `ACT_ImportDecisionIntelligence`, `DS_DashboardSummary`, `DS_RiskDistribution`, `ACT_OpenOfficerDecision`, `ACT_SubmitOfficerDecision`. Active import definitions: `DI_ModelPredictions_Direct` and `DI_DecisionIntelligence`. Earlier mapping artifacts also exist; do not replace active import with old mapping.

The model import creates only new Application_ID records and skips existing IDs. Governance import updates matching existing records without creating applicants; repeat import must preserve officer decisions and audits. Officer workflow associates a temporary input object with applicant, validates decision and non-empty reason, applies referral gate, then records decision and associated timestamped audit record. Verify server authorization and atomic transaction handling before production use.

## Reproducible data integration

1. Upload [model_predictions.csv](../05_Exports/model_predictions.csv) using model import. Comma delimiter; 6,750 validation rows.
2. Upload [CREDITWISE_Final_Decision_Intelligence.csv](../01_Dataset/CREDITWISE_Final_Decision_Intelligence.csv) using governance import. Semicolon delimiter; 6,750 matching rows.
3. Join only by Application_ID. Both source files independently checked: 6,750 unique IDs each, zero blank or unmatched IDs, 100% source matching coverage. Local database may also contain synthetic/test records. Prior full import reported 6,750 new then 6,750 duplicate skips; governance update reported 6,750 matches and zero skips.
4. Preserve all six raw LR/RF/GBT False and True scores, raw predictions, GBT_Max_Confidence and Model_Disagreement_PP (percentage points). Match Model_Disagreement_Pct from governance to Model_Disagreement_PP. Populate OOD_Status, Numerical_Distance, Decision_Support_Status, Disagreement_Status, Final_Decision_Support_Status and governance presence. Do not infer loan tenure or EMI.
5. See [integration contract](../07_Documentation/INTEGRATION_CONTRACT.md) for the upstream schema. Use exact current CSV headers rather than old generic field names.

### Critical model-label limitation

All model CSV rows are **UNVERIFIED**. Member 1's reversed demo-only convention uses False/0 as simulated approval and True/1 as simulated rejection, but conflicts with reported documented dataset meaning. Preserve original labels/classes and confidence scores unchanged. No verified lending probabilities or automatic approval claims. The runtime observed ID 61 with Demo Mapping Enabled = No, Is Demo Data = Yes (imported validation used for demonstration, not evidence of a synthetic row), and Data Source = ML and Decision Intelligence CSV. Raw True/False scores are displayed. Manual review remains the recommendation even with ordinary governance eligibility. Distinguish source data from mock samples using Data_Source and ID; do not change demo scope flags without testing the officer gate.

## Evidence and tests (17 December 2026)

| Case | Expected | Observed / status |
|---|---|---|
| 44221, 15:48 | High OOD, purple warning, senior review | **PASS**: distance 7.47, POTENTIAL_OOD, ABSTAIN_HIGH_OOD, moderate disagreement, OOD/abstention flags Yes. |
| 44221, 15:49 | Save senior referral with reason, audit | **PASS**: success dialog, Officer Decision changed Pending → Referred to Senior Review. Developer confirmed audit row visible. |
| 61, 15:51 | Normal evaluation, raw scores, manual review | **PASS**: IN_DISTRIBUTION, LOW_DISAGREEMENT, distance 3.60, no abstention, manual review, pending officer decision; LR False/True .90/.10, RF .84/.16, GBT .86/.14 (rounded), GBT max .86, spread 6.47 pp, UNVERIFIED. Both raw and governance presence Yes. |
| 6, earlier test | High disagreement, referral only | Prior approval-block and referral reported; high spread 92.47 pp; repeat after merge. |
| Duplicate import | No new duplicate applicants | Prior test reported passed; source ID uniqueness independently checked. |
| Blank/unmatched ID, corrupt CSV, full role enforcement, restart persistence | Reject safely / retain history | Not exhaustively verified; do not claim pass. |

Source distribution: 5,189 ELIGIBLE_FOR_NORMAL_EVALUATION; 1,223 MANUAL_REVIEW_HIGH_DISAGREEMENT; 270 MANUAL_REVIEW; 68 ABSTAIN_HIGH_OOD. These are source counts, not an assertion that every record was individually runtime-tested. GBT reported held-out test accuracy 87.47% and ROC-AUC .891 on original labels; not metrics for reversed demo recommendations.

## Remaining integration and submission

- Teammates finish their separate native Mendix branches; coordinate merge into native main, not GitHub main. Avoid concurrent edits to shared MyFirstModule documents/navigation.
- Original developer checks model consistency, runs combined app, verifies normal ID 61, high-disagreement ID 6, OOD ID 44221/576 and referral audit. Keep unverified mapping and human review gates.
- Export final .mpk (no database for sharing); include canonical CSVs, instructions, screenshots and actual test log. Do not publish the prototype without appropriate security and data controls.
- Known deferred/partial features: validated label semantics, live prediction API, real-time monitoring, automated counterfactual re-scoring, production-grade authorization, comprehensive fairness audit and end-to-end tests after merge. Do not report these as completed unless demonstrated.
- Final submission deadline supplied by developer: 4:15 PM IST, 17 Dec 2026. Native backup is ready; prioritize working tested build over risky last-minute enhancements.

Receiving developer/AI: reuse existing app, follow actual screenshot/IDE identifiers, guide one step at a time, and avoid inventing missing features or treating demo scores as validated.
