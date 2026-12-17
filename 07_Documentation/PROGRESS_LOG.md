# CREDITWISE AI — Progress Log

Update this file after each work session. Record actual evidence; do not mark work complete based on intention.

## Current baseline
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
