# CREDITWISE AI — Member 3 Mendix implementation handoff

**Status as of 17 December 2026, enhanced v1.2 release:** academic prototype deployed to Mendix Cloud; the developer confirmed the enhanced application works. Core batch integration and local officer workflow demonstrated. Native source remains in Mendix Team Server, with the exported package attached to the GitHub release. Do not use this prototype for real lending.

- **Live application:** https://creditwiseai-sandbox.mxapps.io/ (authorized demo login required).
- **Final enhanced package:** [`CREDITWISE_AI_Final_v4.mpk` (40.6 MB), pre-release v1.2](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2). Release asset confirmed in the developer's GitHub screenshot at 20:47 IST; exact package contents and fresh-machine import not independently verified.
- **Backup:** [v1.0 academic pre-release](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.0).

## Platform and source control

- App: CREDITWISE AI, Mendix Studio Pro 11.12.9 Beta.
- Main module: `MyFirstModule`. Native branch: `main`.
- At 15:46 IST the developer completed Commit and Push; the Changes panel was empty and the IDE showed 0 incoming/0 outgoing commits. Commit message entered: `Integrate ML predictions, decision intelligence, applicant review, officer decisions and audit trail.` Native revision `fd46c90` was visible in the IDE History at 15:45. A later CAM commit and push completed by 16:53 (empty Changes and 0 incoming/0 outgoing; latest revision hash not captured).
- Developer exported a local .mpk backup and subsequently reported exporting `CREDITWISE_AI_Final.mpk` with **No data** selected after the CAM commit. After the simulator test, the developer reported another native Commit and Push and export of the requested `CREDITWISE_AI_Final_v2.mpk` (No data); latest native SHA and actual exported filename/content have not been independently checked. The v2 package is now attached to v1.0; the enhanced v4 package is attached to v1.2. The developer reported final enhanced publish and successful app access. A fresh-machine import of v4 and the export data-selection setting have not been independently verified. If the database is empty, import the two canonical CSVs once in order.
- GitHub documentation branch `team3-mendix-final` was merged through PR #3 into `main`. Canonical teammate models and CSVs are preserved; supplemental offline ML and governance validation reports/scripts remain available. GitHub release v1.2 is the enhanced binary distribution; README on `main` includes the updated deployment and demonstration instructions.

## Implemented features

| Area | Status |
|---|---|
| Dashboard and loan application table | Implemented; live database KPI counters and OOD donut chart demonstrated locally; enhanced cloud app working per developer |
| Model and governance CSV upload/import | Implemented; matched inputs by Application_ID |
| Applicant review | Tested, displays source scores, governance flags and separate human decision |
| Model disagreement and purple abstention | Tested for normal and potential-OOD records |
| Human decision workflow | Referral tested; prior high-disagreement/missing-governance approval block reported |
| Officer audit trail | Referral confirmation observed; record visible per developer |
| Source control and local app backup | Completed by developer |
| Credit Assessment Memo (CAM) | Read-only applicant-linked memo page, successfully opened for ID 44221; automatic PDF generation not implemented or tested |
| Counterfactual what-if calculator | Implemented and runtime-tested with preset 10% and 20% loan amount reductions; no ML re-scoring, interactive inputs or offers |
| Rule-based explainability UI | Implemented on applicant review; conditional prototype indicators, not ML attribution |
| AI Confidence Shield | Conditional amber CAM warning for OOD or abstention; positive test demonstrated; not an enforced transaction restriction |
| Advanced fairness/drift monitoring and risk appetite | Deferred or partial; offline validation is not a live monitoring or scoring pipeline |
| Production security, exhaustive negative tests | Not verified; academic cloud Sandbox only |

## Existing implementation — do not rebuild

Pages: `Home_Web`, `LoanApplication_Overview`, `LoanApplication_NewEdit`, `LoanApplication_Review`, `LoanApplication_CAM`, `PredictionUpload_New`, `OfficerDecisionInput_Decision`, `AuditRecord_Overview`.

Persistent entities: `LoanApplication`, `AuditRecord`, `PredictionUpload` (System.FileDocument specialization). Nonpersistent helper entities: `OfficerDecisionInput`, `DashboardSummary`, `RiskDistribution`. Associations: `AuditRecord_LoanApplication`, `OfficerDecisionInput_LoanApplication`. Officer input uses `ENUM_OfficerDecision` captions Approve, Reject and Refer to Senior Review. Verify internal enum identifiers in the IDE.

Microflows: `ACT_ImportModelPredictions`, `ACT_ImportDecisionIntelligence`, `DS_DashboardSummary`, `DS_RiskDistribution`, `ACT_OpenOfficerDecision`, `ACT_SubmitOfficerDecision`. Active import definitions: `DI_ModelPredictions_Direct` and `DI_DecisionIntelligence`. Earlier mapping artifacts also exist; do not replace active import with old mapping.

The model import creates only new Application_ID records and skips existing IDs. Governance import updates matching existing records without creating applicants; repeat import must preserve officer decisions and audits. Officer workflow associates a temporary input object with applicant, validates decision and non-empty reason, applies referral gate, then records decision and associated timestamped audit record. Verify server authorization and atomic transaction handling before production use.

### Final CAM implementation

`MyFirstModule.OverviewPages_2` contains `LoanApplication_Review` and new `LoanApplication_CAM`. The CAM is a duplicate of the read-only review page, uses the selected `LoanApplication` parameter, and retains existing model/governance fields and conditional abstention display. Heading: Credit Assessment Memo (CAM); subtitle: Academic prototype — model labels unverified. Final decision requires human review. Officer decision button removed from CAM only (decision field remains). `btnGenerateCAM` on the original review page uses Show a page → `LoanApplication_CAM`, passing the selected object. The developer added `margin-left: 12px;` to the button Style after the successful test; visual spacing not independently retested. No new entity or microflow required. This is a dynamic on-screen memo, not an automatically generated or persisted PDF. Browser print-to-PDF may be attempted manually; print output not verified.

### Final illustrative what-if calculator

On `MyFirstModule.LoanApplication_Review`, the developer inserted a heading Counterfactual What-if Simulator and text widget `text3` within the existing LoanApplication data view, above Back. Text template parameter is a conditional Mendix expression using Applicant_Income and Loan_Amount; with positive income, it computes the original loan/income percentage and the amount and ratio after 10% and 20% reductions, rounded to two decimals. For nonpositive income the intended fallback is Simulation unavailable: income must be positive. The screen explicitly states: Illustrative scenarios only. Not re-scored by the ML model. Human review required. No new entity, microflow, mutation, or automated decision is required for this display. The original applicant and audit history are unchanged.

At 17:05 the IDE showed zero errors, zero deprecations and 29 warnings. At 17:06 the local runtime showed original ratio 35.85%, reduced amount 18,000 (32.27%), and reduced amount 16,000 (28.68%), consistent with the test applicant's income 55,787 and loan 20,000. The zero-income branch was not runtime-tested. This is a tested arithmetic scenario preview, not an individualized lending recommendation, model-based counterfactual, or a guarantee of approval. Developer reported the native commit/push and final export completed after testing; final native SHA not captured.

### Enhanced live governance dashboard (v1.2)

`DashboardSummary` retains existing fields and adds Integer `OODCount` and `AbstentionCount`. `DS_DashboardSummary` retrieves LoanApplication records with `[OOD_Flag = true()]` and `[Abstention_Flag = true()]`, counts the lists and sets the corresponding summary attributes. `Home_Web` binds four KPI cards to TotalApplications, OODCount, AbstentionCount and PendingDecisions. The nonpersistent summary is calculated from the application database, not hardcoded.

`DS_RiskDistribution` reuses the existing chart helper entity and groups application records by OOD_Flag false/true. The two categories are Not flagged as OOD and Potential OOD; the medium-risk grouping was removed. This avoids equating non-OOD with low risk. A false flag can include unassessed/test records; OOD and abstention may overlap.

Reported local runtime at 20:23 IST: 6,753 applications, 338 OOD flags, 69 abstentions, 6,749 pending officer decisions. Donut chart: 6,415 not flagged (94.99%), 338 potential OOD (5.01%). These numbers reflect the local database, not the canonical validation count or necessarily the cloud database.

### Rule-based indicators and AI Confidence Shield

Review displays prototype input indicators and the explicit notice that these are not ML feature attributions. CAM contains the conditional warning heading and description for `OOD_Flag or Abstention_Flag`, with amber styling to distinguish review warnings from rejection decisions. Application 44221 displayed the warning in the local positive test. The warning communicates that high raw model confidence does not establish reliability; it neither changes the applicant nor computes a new score nor automatically determines an officer decision. Complete single-flag/negative-path and cloud audit tests remain unverified.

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
| 44221, 16:48 | Generate CAM for selected applicant | **PASS**: opened actual CAM with ID 44221, income 55,787, loan 20,000, purple warning, POTENTIAL_OOD, ABSTAIN_HIGH_OOD, distance 7.47 and Senior Review; lower fields and print output not separately checked in this screenshot. |
| 44221 scenario, 17:06 | Preset reductions and disclaimer | **PASS**: 35.85%, 18,000 / 32.27%, 16,000 / 28.68%; disclaimer visible. ID not shown in cropped screenshot, amounts match prior ID 44221. |
| 6, earlier test | High disagreement, referral only | Prior approval-block and referral reported; high spread 92.47 pp; repeat after merge. |
| Duplicate import | No new duplicate applicants | Prior test reported passed; source ID uniqueness independently checked. |
| Blank/unmatched ID, corrupt CSV, full role enforcement, restart persistence | Reject safely / retain history | Not exhaustively verified; do not claim pass. |

Source distribution: 5,189 ELIGIBLE_FOR_NORMAL_EVALUATION; 1,223 MANUAL_REVIEW_HIGH_DISAGREEMENT; 270 MANUAL_REVIEW; 68 ABSTAIN_HIGH_OOD. These are source counts, not an assertion that every record was individually runtime-tested. GBT reported held-out test accuracy 87.47% and ROC-AUC .891 on original labels; not metrics for reversed demo recommendations.

## Final submission and demo instructions

- The developer reported submitting the live link, later publishing the enhanced version to the same Sandbox and confirming it works. Any post-submission changes must be permitted by the organizers. Do not delete the Sandbox or repeatedly import populated data.
- Use the live application and [v1.2 package](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2) with the two canonical CSVs and this repository/documentation. Share authorized demo credentials privately; never publish passwords. GitHub release assets are separate from the source archive.
- The initial cloud import results showed 6,750 model applications created and 6,750 Decision Intelligence updates, zero skipped for each. Verify the deployed data and use the existing records if present. Cloud and local databases are separate.
- On a fresh machine: import the v4 package using matching Studio Pro 11.12.9 Beta, run locally, and import both CSVs only if the database is empty. Recreate absent test audit records through the actual workflow. The exact v4 clean-machine import has not been independently tested.
- Suggested demo: Home dashboard (live counts and OOD donut) → Loan Applications → ID 61 (raw scores, manual review) → ID 44221 (purple abstention and CAM Confidence Shield despite high GBT confidence) → Record Officer Decision (senior referral with reason on a designated pending demo record) → audit trail → Generate CAM → return to Review and show rule indicators and illustrative what-if calculator.
- See [ML evaluation](../02_RapidMiner/ML_EVALUATION_REPORT.md) and [governance validation](../03_Decision_Engine/GOVERNANCE_VALIDATION_REPORT.md) for offline reproducibility, group metrics, rule indicators, calibration diagnostics and limitations.
- Deferred or unverified: verified dataset-label semantics, live prediction API and model portability, live model-drift/fairness monitoring beyond the governance flags, interactive what-if inputs, ML-based counterfactual re-scoring and dynamic offers, calibrated confidence thresholds, production authorization, fully integrated risk appetite and comprehensive runtime tests. Do not claim these as completed. No production deployment or real lending use.

Receiving developer/AI: reuse existing app, follow actual screenshot/IDE identifiers, guide one step at a time, and avoid inventing missing features or treating demo scores as validated.
