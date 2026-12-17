# CREDITWISE AI
### Governed, explainable and human-supervised loan decision intelligence

**Siemens AI Datathon 2026 | Academic prototype | Demo: 18 December 2026**

CREDITWISE AI combines three machine-learning models, an uncertainty-aware decision-support layer and a Mendix officer workbench. Instead of silently automating lending decisions, the prototype identifies potentially unfamiliar applicants and model disagreement, presents source scores and governance evidence, and records the human officer's decision and rationale.

> **Scope:** Working batch-integration prototype, not a production lending system. Class-label semantics remain unverified; raw False/True scores are preserved without swapping them. Human oversight is mandatory.

## Get started

| Resource | Link |
|---|---|
| Live Mendix demonstration | [Open CREDITWISE AI](https://creditwiseai-sandbox.mxapps.io/) (authorized login required) |
| Enhanced submission package (Mendix, 40.6 MB) | [Download CREDITWISE_AI_Final_v4.mpk from pre-release v1.2](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2) |
| Earlier backup package | [Release v1.0](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.0) |
| Model prediction CSV | [05_Exports/model_predictions.csv](05_Exports/model_predictions.csv) |
| Governance CSV | [01_Dataset/CREDITWISE_Final_Decision_Intelligence.csv](01_Dataset/CREDITWISE_Final_Decision_Intelligence.csv) |
| Technical implementation and demo | [Mendix handoff](04_Mendix/IMPLEMENTATION_HANDOFF.md) |
| Runtime screenshot evidence | [Screenshot gallery](04_Mendix/screenshots/README.md) |
| ML evaluation / model card | [ML evaluation report](02_RapidMiner/ML_EVALUATION_REPORT.md) |
| Governance and responsible-AI evidence | [Governance validation report](03_Decision_Engine/GOVERNANCE_VALIDATION_REPORT.md) |

The v1.2 pre-release contains the enhanced native Mendix application package `CREDITWISE_AI_Final_v4.mpk`, alongside the GitHub source archive. The earlier v1.0 package was exported without data; if a fresh v1.2 installation is empty, import the two canonical CSVs once to reconstruct the demonstration dataset. The live Sandbox was populated with both canonical exports (6,750 applications imported and 6,750 governance updates, zero skipped in each) and the developer confirmed the enhanced deployment is working. Local and cloud databases are separate. The earlier handoff describes the original export checkpoint. Repository and release access require appropriate permissions; obtain demo credentials privately from the team.

## System architecture

```mermaid
flowchart LR
    A["Loan-status benchmark"] --> B["Altair AI Studio: preprocess and score"]
    B --> C["LR, RF, GBT raw scores"]
    C --> D["Decision Intelligence: OOD and disagreement"]
    C --> E["Model predictions CSV"]
    D --> F["Governance CSV"]
    E --> G["Mendix: join by Application_ID"]
    F --> G
    G --> H["Applicant review and CAM"]
    H --> I["Human officer decision"]
    I --> J["Timestamped audit trail"]
    H --> K["Illustrative what-if calculator"]
    G --> L["Executive dashboard: live counts and OOD chart"]
    H --> M["Conditional AI Confidence Shield"]
```

**Technology:** Altair AI Studio (formerly RapidMiner), Mendix Studio Pro **11.12.9 Beta**, CSV batch integration, Git/GitHub, and Python 3.9+ standard-library scripts for offline reproducibility.

## Demonstrated capabilities

| Feature | Current status |
|---|---|
| Logistic Regression, Random Forest and Gradient Boosted Trees | Imported validation predictions and raw class confidence pairs displayed; GBT selected by the ML workstream |
| Decision Intelligence | Numerical OOD, disagreement, final support status and senior-review abstention imported |
| Applicant review | Implemented; applicant-level review tested with normal and OOD examples |
| Executive Dashboard | Database-derived application, OOD, abstention and pending-officer counts; two-category OOD donut chart tested locally |
| AI Confidence Shield | Conditional CAM warning appears for OOD or abstention flags; demonstrated on ID 44221; warning, not an enforced approval restriction |
| Human-in-the-loop | Senior referral with reason and separate officer decision tested |
| Audit trail | Officer referral success and associated audit record confirmed by developer |
| Credit Assessment Memo (CAM) | Applicant-linked, read-only on-screen preview tested |
| Counterfactual what-if | Tested preset loan reduction arithmetic at 10% and 20%; no ML re-scoring or approval promise |
| Explainability and monitoring | On-screen rule-based indicators and database-derived governance dashboard; offline subgroup diagnostics and training-reference comparisons |
| Risk-appetite profiles, calibrated confidence scoring, live inference and dynamic offers | Partial, deferred or unverified; not claimed as production-ready |

## Executive Dashboard — enhanced v1.2

The home dashboard presents governance KPIs from current application records and the OOD Detection Overview donut chart. In the latest reported local runtime test, it showed:

| Metric | Local test result |
|---|---:|
| Total applications | 6,753 |
| Potential OOD (flagged) | 338 |
| AI abstentions | 69 |
| Pending officer decisions | 6,749 |
| Not flagged as OOD | 6,415 (94.99%) |
| Potential OOD | 338 (5.01%) |

These are local runtime observations, not the canonical 6,750-row validation statistics or guaranteed cloud counts. A record not flagged as OOD is not necessarily in-distribution, low risk, evaluated, or approved; OOD and abstention may overlap. The amber Confidence Shield in the CAM is displayed when `OOD_Flag` or `Abstention_Flag` is true. It reminds the officer that high model confidence alone does not establish decision reliability. Model labels remain unverified, and human review remains required.

## Data and integration evidence

The community benchmark is the [Loan Approval Dataset](https://www.kaggle.com/datasets/muhammadmusharraf444/loan-approval-dataset). The repository's verified split files contain 45,000 records (31,500 train, 6,750 validation and 6,750 test), with disjoint application IDs. Source permission and exact class semantics require confirmation.

- Both canonical validation exports contain **6,750 unique matching Application_ID values**; zero blank, duplicate or unmatched IDs.
- All six model score columns are finite and within [0,1]; complementary score pairs sum to one within numerical tolerance.
- Numerical distance, raw prediction disagreement, score spread and final governance routing were independently cross-checked on all 6,750 rows.
- 16 synthetic governance logic checks and five deterministic ML metric checks passed. These are offline checks, not comprehensive Mendix runtime or production tests.

### Model comparison (validation export, raw True class)

| Model | Accuracy | ROC-AUC | F1 | Brier score ↓ |
|---|---:|---:|---:|---:|
| Logistic Regression | 81.60% | 0.7853 | 0.5507 | 0.1297 |
| Random Forest | **87.76%** | 0.8567 | 0.6269 | 0.0969 |
| Gradient Boosted Trees | 86.86% | **0.8771** | **0.6810** | **0.0917** |

GBT was selected for stronger validation discrimination and F1, not highest accuracy alone. The original ML team separately reported held-out GBT test accuracy of **87.47%** and ROC-AUC of **0.891**; held-out scores were not available for independent recomputation. Neither set establishes calibrated loan-approval or default probabilities.

### Decision-support outcomes (6,750 validation applicants)

| Final support status | Count | Share |
|---|---:|---:|
| Eligible for normal evaluation | 5,189 | 76.87% |
| Manual review — high disagreement | 1,223 | 18.12% |
| Manual review — elevated unusualness | 270 | 4.00% |
| Abstain — high OOD | 68 | 1.01% |
| **Total** | **6,750** | **100.00%** |

Normal-evaluation eligibility is **not an approval**. High OOD takes precedence over disagreement. A low-confidence cutoff was investigated offline; it was not independently calibrated or deployed to the Mendix runtime.

![Validation governance route distribution and rule indicators](03_Decision_Engine/governance_validation_chart.svg)

Full evidence: [ML evaluation report](02_RapidMiner/ML_EVALUATION_REPORT.md) · [Governance validation report](03_Decision_Engine/GOVERNANCE_VALIDATION_REPORT.md).

## Run the Mendix demonstration

For the hosted demonstration, open [the live application](https://creditwiseai-sandbox.mxapps.io/) using authorized demo access. Do not reimport the CSVs if records are already present.

For a local demonstration:

1. Download `CREDITWISE_AI_Final_v4.mpk` from [pre-release v1.2](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2). Import/open it in Mendix Studio Pro **11.12.9 Beta**.
2. Run the application locally and select **View App**. Do not assume the developer's localhost is remotely hosted.
3. If the local database is empty, from Loan Applications use the existing model import workflow to upload [model_predictions.csv](05_Exports/model_predictions.csv) (**comma delimiter**).
4. Use the Decision Intelligence import workflow to upload [CREDITWISE_Final_Decision_Intelligence.csv](01_Dataset/CREDITWISE_Final_Decision_Intelligence.csv) (**semicolon delimiter**).
5. Import/join by `Application_ID`, never row order. Verify raw-score and governance presence on a known ID. If audit history is absent, reproduce an officer action using a designated academic test record.

A fresh-machine import of the exact v1.2 package has not been independently smoke-tested. Local dashboard and Confidence Shield tests were reported before export, and the developer confirmed the enhanced cloud deployment is working. Comprehensive cloud negative-path, role and audit testing remains unverified.

### Suggested 3-minute judge demonstration

1. **Executive overview:** show the live KPI cards and OOD donut chart. Explain that flagged cases require review and the non-flagged group is not an approval category.
2. **Normal case — ID 61:** show three model confidence pairs, both import-presence flags, no abstention and manual review despite low disagreement. Label mapping is UNVERIFIED.
3. **Unusual case — ID 44221:** show the amber Confidence Shield in CAM, purple abstention warning, numerical distance 7.47, POTENTIAL_OOD, ABSTAIN_HIGH_OOD and Senior Review. Contrast high GBT class confidence with unfamiliarity.
4. **Human oversight:** use Record Officer Decision to refer for senior review with a reason; open the Officer Decision Audit Trail. A prior referral can already exist in the developer's local database.
5. **CAM:** Generate CAM opens the selected applicant's memo preview, not an automatically generated PDF.
6. **What-if:** return to Review and show the arithmetic scenarios; 20,000 original loan, 35.85% loan-to-income ratio, 18,000/32.27% after 10% reduction and 16,000/28.68% after 20% reduction. This does not change the original record, scores or review route.

### Runtime screenshot gallery

These are genuine developer-captured screenshots from 17 December 2026. Environment and checkpoint are indicated below. The enhanced dashboard and Confidence Shield were captured locally; the other cloud screenshots document the earlier successfully deployed and populated prototype. They are evidence of observed UI behavior, not an independent end-to-end test of the released v1.2 package.

**Executive dashboard — local enhanced prototype**

![Executive dashboard with four governance KPIs and OOD detection donut chart](04_Mendix/screenshots/executive-dashboard-local.webp)

**AI Confidence Shield — local CAM, before final styling**

![Confidence Shield human-review warning and abstention badge](04_Mendix/screenshots/confidence-shield-cam-local.webp)

**Decision Intelligence — cloud applicant review**

![Cloud review shows OOD flags, abstention and senior-review routing](04_Mendix/screenshots/decision-intelligence-cloud.webp)

**Additional runtime evidence**

| Screenshot | Environment / checkpoint | Evidence |
|---|---|---|
| [Explainability and what-if simulator](04_Mendix/screenshots/explainability-what-if-cloud.webp) | Cloud, earlier checkpoint | Imported model and governance presence, unverified labels, rule-based indicators and illustrative 10%/20% loan reductions; no ML re-scoring. |
| [Officer Decision Audit Trail](04_Mendix/screenshots/officer-audit-trail-local.webp) | Local, earlier checkpoint | Demo officer referral records, prior recommendations, reasons and dates. Earlier demo-only recommendations do not establish verified class semantics. |
| [ML predictions import](04_Mendix/screenshots/ml-import-cloud.webp) | Cloud, earlier checkpoint | 6,750 rows detected and imported, zero skipped. |
| [Decision Intelligence import](04_Mendix/screenshots/governance-import-cloud.webp) | Cloud, earlier checkpoint | 6,750 rows updated, zero skipped. |

[Browse all screenshots and evidence captions](04_Mendix/screenshots/README.md).

### Earlier local runtime screenshots

The following images preserve the earlier tested prototype checkpoint.

**Normal applicant review**

![Normal applicant review — ID 61](04_Mendix/screenshots/normal-review.jpg)

**Officer decision and audit creation confirmation**

![Senior review referral success confirmation](04_Mendix/screenshots/officer-referral.jpg)

**CAM with OOD abstention**

![Credit Assessment Memo for ID 44221 with purple abstention warning](04_Mendix/screenshots/cam-ood-preview.jpg)

**Illustrative what-if scenario calculator**

![Runtime test of original and reduced loan amount ratios](04_Mendix/screenshots/what-if-calculator.jpg)

## Reproduce offline validation

From the repository root, with Python 3.9+:

```bash
python 02_RapidMiner/evaluate_exports.py --dataset-dir 01_Dataset --predictions 05_Exports/model_predictions.csv --out 02_RapidMiner
```

See the commands in the [governance validation report](03_Decision_Engine/GOVERNANCE_VALIDATION_REPORT.md) for its independent checks and output chart. These scripts evaluate already exported predictions; they do not retrain or serve the models. The Altair live process depends on the original trained repository object; portability and live API inference are unverified.

## Repository map

| Folder | Contents |
|---|---|
| [01_Dataset](01_Dataset/) | Source/data splits and governance export |
| [02_RapidMiner](02_RapidMiner/) | ML artifacts, evaluation scripts and reports |
| [03_Decision_Engine](03_Decision_Engine/) | Governance/rule documentation and validation scripts |
| [04_Mendix](04_Mendix/) | Technical handoff and genuine runtime screenshots; native package in Releases |
| [05_Altair_Processes](05_Altair_Processes/) | Altair process artifacts |
| [05_Exports](05_Exports/) | Canonical model prediction export |
| [06_Presentation](06_Presentation/) | Presentation workstream |
| [07_Documentation](07_Documentation/) | [Integration contract](07_Documentation/INTEGRATION_CONTRACT.md), [progress log](07_Documentation/PROGRESS_LOG.md), and shared documentation |

Original workstream context: [Project master context](MASTER_CONTEXT.md) · [Member 1 — ML](TEAM1_CONTEXT_ML.md) · [Member 2 — Decision Intelligence](TEAM2_CONTEXT_DECISION_INTELLIGENCE.md) · [Member 3 — Mendix](TEAM3_CONTEXT_MENDIX.md).

## Responsible use and limitations

- **Unverified class semantics:** the team demo convention (False/0 = simulated approval, True/1 = simulated rejection) conflicts with reported source information. Preserve raw scores and predictions; do not silently invert values or use demo labels for automatic decisions.
- Historical loan status is not repayment/default risk. No calibrated real-world probability, legally validated fairness claim or binding loan decision is supported.
- OOD and disagreement thresholds are prototype rules. Rule indicators describe inputs, not causal model contributions or SHAP values. Age/gender are used for offline audit only; do not apply protected attributes to determine individual decisions.
- The what-if calculator is illustrative arithmetic only. No live re-scoring, automated offers, loan tenure assumptions or automated PDF generation.
- The earlier Mendix build showed **0 errors, 0 deprecations, 29 warnings** before its runtime test. Full role enforcement, negative-path coverage, production security, exact v1.2 package re-import and comprehensive cloud verification remain unverified. The Confidence Shield is an informational warning, not a transaction or authorization control.
- Keep raw data immutable, exclude target labels from live inference, investigate feature timing/leakage, do not expose credentials or private applicant data, and preserve human review and audit history.

**Enhanced submission snapshot:** [v1.2 academic pre-release](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.2), 17 December 2026, with `CREDITWISE_AI_Final_v4.mpk`. [v1.0](https://github.com/parikshithdk06-tech/CREDITWISE-AI/releases/tag/v1.0) remains an earlier backup.
