---
layout: default
title: Durvalumab
parent: Model Prediction Only (L5)
nav_order: 294
evidence_level: L5
indication_count: 6
monitor_inn: "Durvalumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-12-01
description: "Durvalumab: predicted new indication Uterine ligament adenocarcinoma (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Durvalumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
{: .fs-6 .fw-300 }

---

## Table of Contents
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Pharmacist Assessment Report

</div>

## Durvalumab: Uterine ligament adenocarcinoma
{: .text-alpha }

## One-Sentence Summary

Durvalumab is a PD-L1 immune checkpoint antibody. The knowledge graph records transitional cell carcinoma as its original indication (a relation recorded in the knowledge graph, not a confirmed approved indication).
The TxGNN model predicts it may be effective for **uterine ligament adenocarcinoma**, but **no clinical trials and no publications** currently support this specific prediction. The prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Uterine ligament adenocarcinoma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Number of Approvals | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for durvalumab: "Expression of programmed cell death ligand-1 (PD-L1) can be induced by inflammatory signals (e.g., IFN-gamma) and can be expressed on both tumor cells and tumor-associated immune cells in the tumor microenvironment. PD-L1 blocks T-cell function and activation through interaction with PD-1 and CD80 (B7.1). […] Durvalumab is a human immunoglobulin G1 kappa (IgG1κ) monoclonal antibody that binds to PD-L1 and blocks the interaction of PD-L1 with PD-1 and CD80 (B7.1)." ([DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3), label version 2026-08-31; accessed 2026-11-19.) Durvalumab is known as a PD-L1 inhibitor: by blocking PD-L1 it can restore T-cell antitumour activity. Its link to the original indication comes from the TxGNN model (deep learning); the score comes from the model and may reflect similarities the model learned between related diseases, not biological evidence.

Gynaecological adenocarcinomas could, in principle, express PD-L1 and respond to checkpoint blockade. However, this is only a hypothesis. No trial, publication or tumour-specific PD-L1 data for uterine ligament adenocarcinoma was provided, so the very high TxGNN score is a computational prediction only.

### Other Predicted Indications (for context)

| Rank | Predicted Disease | TxGNN Score | Evidence Level |
|------|------|------|------|
| 2 | Endocervical carcinoma | 0.9991 | L5 (see note below) |
| 3 | Adenoid cystic carcinoma of the cervix uteri | 0.9991 | L5 |
| 4 | Uterine ligament serous adenocarcinoma | 0.9991 | L5 |
| 5 | Signet ring cell variant cervical mucinous adenocarcinoma | 0.9990 | L5 |
| 6 | Intestinal variant cervical mucinous adenocarcinoma | 0.9990 | L5 |

Note: the one trial linked to endocervical carcinoma is a Phase 1 study in recurrent or metastatic cervical, vaginal or vulvar cancer. It does not address the top-ranked disease, uterine ligament adenocarcinoma, and does not state which histologies were enrolled. It is therefore not counted as evidence for the top-ranked prediction.

## Clinical Trial Evidence

Currently no related clinical trials registered for uterine ligament adenocarcinoma.

For reference, the nearest related study, listed under the rank-2 prediction (endocervical carcinoma):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03452332](https://clinicaltrials.gov/study/NCT03452332) | Phase 1 | Completed | 20 | Hypofractionated radiotherapy plus durvalumab and tremelimumab in recurrent or metastatic cervical, vaginal or vulvar cancer; early safety and feasibility study, no efficacy results available |

## Literature Evidence

Currently no related literature available for uterine ligament adenocarcinoma.

<!-- review:begin in-lt-20261225-durvalumab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Durvalumab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04078152](https://clinicaltrials.gov/study/NCT04078152) | Durvalumab Long-Term Safety and Efficacy Study | Phase 4 | Completed | 163 | Research Site | 2019-09-05 – 2024-10-31 |
| [NCT04416633](https://clinicaltrials.gov/study/NCT04416633) | Study to Access Safety of Durvalumab in Indian Adult Patients With Locally Advanced NSCLC | Phase 4 | Completed | 100 | Research Site | 2021-11-30 – 2023-10-27 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT05687266](https://clinicaltrials.gov/study/NCT05687266) | Phase III, Open-label, First-line Study of Dato-DXd in Combination With Durvalumab and Carboplatin for Advanced NSCLC Without Actionable Genomic Alter… | Phase 3 | Active Not Recruiting | 1350 | Research Site | 2022-12-29 – 2027-11-01 |
| [NCT03298451](https://clinicaltrials.gov/study/NCT03298451) | Study of Durvalumab and Tremelimumab as First-line Treatment in Patients With Advanced Hepatocellular Carcinoma | Phase 3 | Active Not Recruiting | 1324 | Research Site | 2017-10-11 – 2027-12-31 |
| [NCT03682068](https://clinicaltrials.gov/study/NCT03682068) | Study of Durvalumab Given With Chemotherapy, Durvalumab in Combination With Tremelimumab Given With Chemotherapy, or Chemotherapy in Patients With Unr… | Phase 3 | Active Not Recruiting | 1246 | Research Site | 2018-09-27 – 2027-06-01 |
| [NCT07221253](https://clinicaltrials.gov/study/NCT07221253) | A Study of Rilvegostomig or Durvalumab Plus Chemotherapy for First-Line Treatment of Biliary Tract Cancer (ARTEMIDE-Biliary02) | Phase 3 | Recruiting | 1100 | Research Site | 2025-12-04 – 2029-07-31 |
| [NCT02542293](https://clinicaltrials.gov/study/NCT02542293) | Study of Durvalumab With Tremelimumab Versus SoC as 1st Line Therapy in Metastatic Non Small-Cell Lung Cancer (NSCLC) (NEPTUNE) | Phase 3 | Active Not Recruiting | 953 | Research Site | 2015-11-03 – 2026-12-31 |
| [NCT07720284](https://clinicaltrials.gov/study/NCT07720284) | An Open-label Study to Investigate the Efficacy and Safety of Dato-DXd + Rilvegostomig vs SoC in Adult Participants With High-risk MIUC | Phase 3 | Recruiting | 915 | Research Site | 2026-07-16 – 2032-11-23 |
| [NCT03847428](https://clinicaltrials.gov/study/NCT03847428) | Assess Efficacy and Safety of Durvalumab Alone or Combined With Bevacizumab in High Risk of Recurrence HCC Patients After Curative Treatment | Phase 3 | Completed | 908 | Research Site | 2019-04-29 – 2026-07-27 |
| [NCT07361497](https://clinicaltrials.gov/study/NCT07361497) | A Study to Evaluate Pumitamig Versus Durvalumab Following Concurrent Chemoradiation Therapy in Participants With Unresectable Stage III Non-small Cell… | Phase 3 | Recruiting | 850 | Local Institution - 0840 · Local Institution - 0548 · Local Institution - 0864 and 8 more | 2026-03-16 – 2034-01-13 |
| [NCT03800134](https://clinicaltrials.gov/study/NCT03800134) | A Study of Neoadjuvant/Adjuvant Durvalumab for the Treatment of Patients With Resectable Non-small Cell Lung Cancer | Phase 3 | Active Not Recruiting | 825 | Research Site | 2018-12-06 – 2028-09-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 34 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-durvalumab-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 108392 | Imfinzi Injection | Vial of 2.4 ml Injection | Valid |
| 108524 | Imfinzi Injection | Vial of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-durvalumab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Durvalumab the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Pack and dosage form | vial of 2.4 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Durvalumab (500mg) | 1 |
| Strength (first ingredient only, as recorded) | Durvalumab (120mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-durvalumab-1 -->

## Safety Considerations

- **Drug Interactions**: 81 interactions were recorded. Examples:
  - **Major**: adalimumab
  - **Moderate**: corticosteroids (hydrocortisone, dexamethasone, prednisolone, prednisone, methylprednisolone, budesonide, betamethasone, triamcinolone, deflazacort), roflumilast, alefacept, alemtuzumab, anakinra, anthrax vaccine, tetanus toxoid vaccine
  - **Minor**: zinc salts (acetate, gluconate, sulfate, chloride)

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for uterine ligament adenocarcinoma rests solely on a TxGNN score of 0.9992. No clinical trials or publications address this disease, so the evidence level is L5.

**To proceed, the following is needed:**
- Disease-specific evidence (trials, case series or PD-L1 expression data) for uterine ligament adenocarcinoma
- Mechanism of action data for durvalumab
- Package insert warnings and contraindications, which are required before any safety screening
- Indication text for the two licences, to confirm the approved uses in India
- If cervical cancer is of interest, a more relevant research question than the top-ranked disease, since the Phase 1 trial NCT03452332 offers early safety data in that setting

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Imfinzi (durvalumab) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8baba4ea-2855-42fa-9bd9-5a7548d4cec3) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

