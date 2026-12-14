# CREDITWISE AI
**Governed, Explainable & Responsible Loan Decision Intelligence System**

A student-built, human-governed loan decision-support prototype for the Siemens AI Datathon. The system uses historical loan approval outcomes to support (not replace) loan officers.

## Project status
- Problem statement: Loan Approval (selected from the organiser-provided list).
- Current phase: setup and implementation.
- Team: 3 members.
- Target demo: 18 December 2026.
- Core tools: Altair AI Studio (formerly RapidMiner) and Mendix.
- Dataset candidate: [Loan Approval Dataset (Kaggle)](https://www.kaggle.com/datasets/muhammadmusharraf444/loan-approval-dataset), reported as approximately 45,002 rows and 14 features. Verify the downloaded file's actual schema before building workflows. Treat it as a synthetic/community benchmark, not real bank data.

## Repository structure
```text
CREDITWISE_AI/
├── 01_Dataset/          # Original and cleaned data; do not overwrite raw source
├── 02_RapidMiner/       # AI Studio processes, models, evaluation outputs
├── 03_Decision_Engine/  # Rules, thresholds, fairness, OOD, counterfactual logic
├── 04_Mendix/           # Mendix app notes, exports, screenshots and implementation
├── 05_Exports/          # Scored applicant CSVs and integration-ready files
├── 06_Presentation/     # Demo script, slides, screenshots
├── 07_Documentation/    # Data dictionary, architecture, assumptions, test evidence
├── MASTER_CONTEXT.md
├── TEAM1_CONTEXT_ML.md
├── TEAM2_CONTEXT_DECISION_INTELLIGENCE.md
└── TEAM3_CONTEXT_MENDIX.md
```

## Team responsibilities
- **Team Member 1 (you): ML & Data Engineering** — dataset, preprocessing, Logistic Regression, Random Forest, Gradient Boosted Trees, evaluation, probability exports.
- **Team Member 2: Advanced Decision Intelligence** — data dictionary, risk appetite, uncertainty/OOD, fairness, reason codes, counterfactuals, dynamic offer simulations, drift and automation-bias monitoring.
- **Team Member 3: Mendix Application** — responsive workbench, dashboards, applicant review, CAM, human override/audit and monitoring pages.

## First shared rules
1. Keep the raw CSV unchanged in `01_Dataset/`.
2. Never use the target label (`Actual_Label`) as an input to live applicant scoring.
3. Check feature availability timing and remove post-decision leakage. In particular, investigate whether `loan_int_rate` is only assigned after approval.
4. Keep demographic attributes such as Gender out of the primary prediction model initially, but use suitable available fields for a carefully described fairness audit.
5. Historical approval labels are not repayment/default labels. Do not claim default prediction.
6. Human officers make final decisions. AI outputs are recommendations, not binding decisions.
7. Label simulated batches, simulated officer activity, and assumed offer terms as simulations.
8. Every member must commit their work to the appropriate folder and update `07_Documentation/PROGRESS_LOG.md`.

## How to collaborate
- Create branches such as `team1-ml`, `team2-decision-engine`, `team3-mendix`.
- Commit small, descriptive changes.
- Do not commit passwords, API keys, private applicant data, or credentials.
- Before merging, pull the latest `main`, resolve conflicts, and add a short progress-log entry.
- Use the three role-specific context files as the starting prompt/context in each member's ChatGPT.

## Integration contract
The shared application-level field contract is in `07_Documentation/INTEGRATION_CONTRACT.md`. Agree on exact column names and types before exporting/importing data. If the dataset does not contain a field (for example, loan tenure), do not fabricate it as an observed fact; either omit it or mark it explicitly as a simulation assumption.
