# CREDITWISE AI — Progress Log

Update this file after each work session. Record actual evidence; do not mark work complete based on intention.

## Initial baseline (14 December 2026; historical)
- [x] GitHub repository created (private): https://github.com/parikshithdk06-tech/CREDITWISE-AI
- [ ] Repository shared with all three members
- [ ] Candidate CSV downloaded and original preserved
- [ ] Actual CSV schema inspected and data dictionary created
- [ ] Altair AI Studio installed and launched
- [ ] Mendix Studio Pro installed and app created
- [ ] Shared integration schema confirmed

## Daily updates
### 14 December 2026
- Status: Starter repository structure and role context files prepared; initial repository commit underway.
- Dataset/software setup: pending confirmation by team.
- Blockers: actual dataset inspection and team collaborator access pending.

### Add future entries
Use:
- Date / member:
- Work completed:
- Files changed:
- Evidence (screenshots, metrics, process names, test results):
- Blockers:
- Next action:
- Dependencies for another member:

## 16 December 2026 — Final Decision Intelligence Integration

**Completed:**
- Integrated numerical OOD detection with LR, RF and GBT model disagreement.
- Joined applicant records and model disagreement using `Application_ID`.
- Implemented final decision-support status with OOD priority.
- Exported `CREDITWISE_Final_Decision_Intelligence.csv`.
- Verified all 6,750 validation records.
- Updated `07_Documentation/INTEGRATION_CONTRACT.md`.

**Final validation distribution:**
- ABSTAIN_HIGH_OOD: 68
- MANUAL_REVIEW: 270
- MANUAL_REVIEW_HIGH_DISAGREEMENT: 1,223
- ELIGIBLE_FOR_NORMAL_EVALUATION: 5,189

**Remaining:**
- Share the integrated CSV and updated integration contract with the team.
- Confirm Mendix imports the semicolon-delimited CSV correctly.
- Export and share the final Altair AI Studio processes.
- Complete the end-to-end demonstration test.

**Limitations:** Prototype thresholds; validation data only; human officer retains final decision authority.


## 17 December 2026 — Member 3 Mendix integration and testing

**Developer status (15:53 IST):** Core Mendix implementation committed and pushed to native Mendix Team Server main; local no-data .mpk backup exported. The native app package is not included in this GitHub update.

**Completed / evidence:**
- Dashboard, applicant table and applicant review; import pipelines for canonical model CSV (comma) and governance CSV (semicolon).
- Source data independently checked: 6,750 unique Application_ID values in each CSV, zero blank/unmatched IDs. Earlier local imports reported successful 6,750 model records and governance matches.
- Application 44221: potential OOD, purple abstention, distance 7.47, senior review; referral saved successfully at 15:49 IST and audit row confirmed by developer.
- Application 61: in distribution, low disagreement (6.47 pp), GBT max confidence 0.86, no abstention, raw scores for three models, manual review and pending officer decision. Label mapping UNVERIFIED; demo mapping disabled.
- Mendix Commit and Push completed at 15:46 IST; Changes panel empty and 0 incoming/0 outgoing.
- Implementation and test handoff: [04_Mendix/IMPLEMENTATION_HANDOFF.md](../04_Mendix/IMPLEMENTATION_HANDOFF.md).

**Remaining:** teammate native branches and feature integration (CAM, offer/monitoring where implemented), combined smoke test, final export/package and submission by 16:15 IST. Do not claim missing features or production security completed; original dataset label interpretation is unresolved and reversed demo scores must remain clearly separate from human decisions. No automatic credit decision.

**GitHub:** documentation-only branch `team3-mendix-final`, based on main after Team 2 PR #2. Teammate data/model files preserved.


## 17 December 2026 — supplemental responsible-AI validation

Member 3's existing Altair decision engine and canonical governance CSV remain unchanged. The integration developer took over the remaining validation/documentation work; all additional checks are offline, reproducible and not deployed to the Mendix runtime.

- [Validation script](../03_Decision_Engine/validate_governance.py), [executed report](../03_Decision_Engine/GOVERNANCE_VALIDATION_REPORT.md) and [chart](../03_Decision_Engine/governance_validation_chart.svg) added.
- Recomputed numerical distance, same-class score spread, raw class disagreement and all final route classifications on 6,750 matched rows: zero inconsistencies. 16 synthetic routing/validation tests passed.
- Supplemental low-confidence prototype: descriptive validation 10th-percentile cutoff 0.71515134; 675 raw maximum-confidence scores at or below it; 373 otherwise-normal records would be flagged for review. Not independently calibrated, not imported or used to make lending decisions.
- Reproduced four documented rule indicators and descriptive group metrics on raw True labels; no SHAP or causal attribution. Age/gender used for audit only. Small >50 subgroup has unusually high abstention; investigate without using it in individual decisions.
- Recomputed mean shifts from exported values: Loan Amount validation mean 9,647.63 vs reported rounded training mean 9,558.804 (+0.93%); supersedes the unverified zero shift in monitoring.md. Not live drift.
- Revised submission deadline communicated by developer: 16:45 IST, 17 Dec. Preserve existing native app and raw CSVs; final merged runtime and packaging to be checked by team. No production deployment or real lending claims.


## 17 December 2026 — supplemental ML evaluation

Revised task allocation: busy teammate is the ML workstream owner; the Mendix integrator has supplied supplementary reproducible evidence rather than rerun the existing Altair training.

- [Evaluation script](../02_RapidMiner/evaluate_exports.py), [ML model card and evaluation report](../02_RapidMiner/ML_EVALUATION_REPORT.md), [comparison CSV](../02_RapidMiner/validation_model_comparison.csv), [validation reliability diagram](../02_RapidMiner/validation_reliability.svg) added.
- Checked 31,500/6,750/6,750 train/validation/test rows, disjoint IDs, exact match of validation prediction IDs, labels and nine features. All six score columns finite within [0,1], complementary score pairs; five deterministic metric checks passed. This does not prove preprocessing leakage absent.
- Raw-True validation ROC-AUC/F1/Brier: LR 0.7853/0.5507/0.1297, RF 0.8567/0.6269/0.0969, GBT 0.8771/0.6810/0.0917. GBT best validation AUC/F1/Brier; RF highest accuracy. Held-out GBT 87.47% accuracy and .891 ROC-AUC remain original team-reported; held-out score-level AP/calibration not independently verified.
- No model retraining, label reversal, canonical input changes or newly generated test scores. Live Altair process depends on original trained repository object. All raw label semantics remain UNVERIFIED; no default probability or real lending claim.
- Latest submission deadline communicated by developer: 17:00 IST, 17 Dec. Final Mendix native merge and package remain separate from GitHub documentation branch.


## 17 December 2026 — final CAM and Mendix export

- Added `MyFirstModule.LoanApplication_CAM` and `btnGenerateCAM` on `LoanApplication_Review`; original human-decision workflow preserved. CAM contains the existing selected-applicant read-only fields, explicit unverified-label notice and purple abstention warning.
- Runtime test at 16:48 IST: Generate CAM opened ID 44221, with OOD/abstention flags, distance 7.47 and Senior Review recommendation. Automated PDF/document generation not implemented; this is a memo display.
- Native Commit and Push at 16:53 IST confirmed by empty Changes panel and zero incoming/outgoing. Commit message: Add Credit Assessment Memo and integrate applicant review workflow. Latest native hash not captured. Developer subsequently reported final no-data .mpk export complete; binary remains local, not verified in GitHub. Inline styling change was not separately runtime-tested.
- Final deadline revised to 17:15 IST. Counterfactual, dynamic offers and advanced monitoring UI remain deferred. Supplemental ML/governance validation artifacts are offline; original label semantics remain unverified. No automated credit decisions or production deployment.
- Final instructions and evidence: [Mendix handoff](../04_Mendix/IMPLEMENTATION_HANDOFF.md).


## 17 December 2026 — final what-if calculator and submission freeze

- Implemented preset loan-reduction scenario display on the existing `LoanApplication_Review` data view using text widget `text3` and a conditional expression; no record changes or ML re-scoring. The original review/CAM and officer/audit workflow remain in place.
- IDE screenshot at 17:05 IST: 0 errors, 0 deprecations, 29 warnings. Runtime screenshot at 17:06 IST: original loan-to-income ratio 35.85%, 10% reduction to 18,000 (32.27%), 20% reduction to 16,000 (28.68%), with visible illustrative-only, no-re-scoring and human-review notice. Values match the earlier ID 44221 inputs; the screenshot is cropped below the ID. Nonpositive income fallback not runtime-tested.
- Developer reported final native Commit and Push and export completed after the test. Requested final package filename: `CREDITWISE_AI_Final_v2.mpk`, No data; confirm actual filename. Final native commit hash not available; binary not uploaded to GitHub or independently reopened. Package must be submitted separately (along with canonical CSVs), or manually uploaded if repository permissions and size allow.
- Submission deadline: 17:15 IST. Freeze optional features. Final prototype supports batch predictions, decision intelligence, human decision/audit, CAM preview and illustrative what-if arithmetic. Advanced monitoring remains offline; no live inference, automated PDF generation, model-based counterfactual, verified label semantics, or production lending claim.
- For exact startup and demo sequence, see [Mendix handoff](../04_Mendix/IMPLEMENTATION_HANDOFF.md).


## 17 December 2026 — enhanced Mendix Cloud deployment and v1.2 release

**Completed, based on developer screenshots and confirmations:**
- Initial Sandbox deployment and submitted application link: https://creditwiseai-sandbox.mxapps.io/. Both canonical CSV imports completed in the cloud: 6,750 new model applications, 6,750 governance updates, zero skipped for both. Application 44221 was shown in the hosted review/CAM with POTENTIAL_OOD, ABSTAIN_HIGH_OOD and Senior Review.
- Added visible rule-based indicators to Review with a prototype/no-ML-attribution disclaimer; illustrative what-if calculator retained.
- Enhanced `DashboardSummary` and `DS_DashboardSummary` with calculated OOD and abstention counts. Reused `Home_Web` for four live KPI cards. Updated `DS_RiskDistribution` to a two-category OOD donut chart instead of misleading low/medium/high risk classifications.
- Added amber conditional AI Confidence Shield in `LoanApplication_CAM` for OOD or abstention. Positive local test on ID 44221 reported successful; not an approval gate or recalibrated confidence score.
- Local 20:23 IST test: 6,753 total, 338 OOD flagged, 69 abstentions, 6,749 pending decisions; donut chart 6,415 not flagged (94.99%), 338 flagged (5.01%). These are local runtime counts, not canonical export or independently verified cloud counts.
- Developer reported enhanced publish succeeded and live application works. Published [v1.2 pre-release](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2) with `CREDITWISE_AI_Final_v4.mpk` (40.6 MB), release screenshot 20:47 IST. The earlier v1.0 package remains a backup. Latest native revision and fresh-machine package import not independently verified.
- Updated README and Mendix handoff to match enhanced release; canonical ML and governance files preserved unchanged.

**Final checks:** Verify latest cloud dashboard, selected CAM, officer decision/audit on an authorized designated demo record, and judge login; capture actual enhanced screenshots. Do not reimport populated cloud data or claim the warning enforces lending eligibility. No further feature development recommended for this academic demonstration. Organizers must permit any post-submission updates. Model labels remain unverified; no live ML scoring, model-based counterfactual or production readiness claim.
