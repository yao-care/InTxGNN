---
layout: default
title: Ixabepilone
parent: Model Prediction Only (L5)
nav_order: 460
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ixabepilone: predicted new indication Ewing sarcoma (evidence level L5). Approved use: Breast carcinoma / breast neoplasm"
monitor_inn: "Ixabepilone"
predicted_indications: ["Ewing sarcoma", "salivary gland type cancer of the breast", "breast papillomatosis", "breast leiomyoma", "breast lipoma", "diabetic mastopathy", "benign neoplasm of male breast", "giant adenofibroma of the breast", "infiltrating nipple syringomatous adenoma", "subareolar duct papillomatosis"]
---

# Ixabepilone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Ixabepilone: From Breast Carcinoma to Ewing Sarcoma
{: .text-alpha }

## One-Sentence Summary

Ixabepilone is an epothilone B analog (a microtubule-stabilizing chemotherapy) originally used to treat breast carcinoma.
The TxGNN model predicts it may be effective for **Ewing sarcoma**,
with **2 clinical trials** (1 Phase 1, 1 Phase 2) and **1 publication** currently supporting this direction. The evidence is early and does not yet show a clear benefit in Ewing sarcoma specifically.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Breast carcinoma / breast neoplasm (the licence text on file for India is blank) |
| Predicted New Indication | Ewing sarcoma |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold (treat as a research question) |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ixabepilone: "Ixabepilone is a semi-synthetic analog of epothilone B. Ixabepilone binds directly to β-tubulin subunits on microtubules, leading to suppression of microtubule dynamics. Ixabepilone suppresses the dynamic instability of αβ-II and αβ-III microtubules." ([DailyMed: Ixempra (ixabepilone) prescribing information, R-Pharm US Operating, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=241f0b1e-8b95-470d-876f-bf1804daaf18), label version 2025-12-04; accessed 2026-11-19.) Based on known information, ixabepilone is an epothilone B analog that stabilizes microtubules, causing mitotic arrest and cell death in rapidly dividing cells. Its efficacy in breast carcinoma is established, and mechanistically it may be applicable to Ewing sarcoma.

Ewing sarcoma is an aggressive, highly proliferative tumour, so an antimitotic agent is plausible. Unlike taxanes, ixabepilone is less affected by some resistance mechanisms, including P-glycoprotein-mediated efflux. It may therefore retain activity in chemoresistant disease. Preclinical pediatric xenograft models resistant to paclitaxel also showed activity.

The very high TxGNN score agrees with the early clinical signal. However, the main support is a Phase 2 trial in a mixed refractory solid tumour population of children and young adults. The published literature does not show a clear objective response benefit in Ewing sarcoma.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00331643](https://clinicaltrials.gov/study/NCT00331643) | Phase 2 | Completed | 120 | Efficacy of ixabepilone in children and young adults with refractory solid tumours, including Ewing sarcoma. This is the most relevant trial, but the cohort is mixed and Ewing-specific results need to be checked. |
| [NCT00030108](https://clinicaltrials.gov/study/NCT00030108) | Phase 1 | Completed | 30 | Dose-finding and pharmacokinetic study in paediatric patients with refractory solid tumours and leukaemia. It informs safety and dosing, not Ewing sarcoma efficacy. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20068084](https://pubmed.ncbi.nlm.nih.gov/20068084/) | 2010 | Phase II trial (single-arm) | Clin Cancer Res | Ixabepilone given daily for 5 days in children and young adults with refractory solid tumours (Children's Oncology Group). Neutropenia was the main dose-limiting toxicity, and the study assessed response rates across six tumour strata. |

<!-- review:begin in-lt-20261225-ixabepilone-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ixabepilone is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00455533](https://clinicaltrials.gov/study/NCT00455533) | Study to Assess Effectiveness of Giving Combination of Standard Chemotherapy Drugs Versus Combination of Standard Chemotherapy and New Drug Ixabepilon… | Phase 2 | Completed | 384 | Local Institution | 2007-10 – 2009-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ixabepilone-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 111143 | Ixempra 15mg Injection | Vial of 1 Injection | Valid |
| 111336 | Ixempra 45mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-ixabepilone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ixabepilone the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 2 |
| Strength (first ingredient only, as recorded) | Ixabepilone (15mg) | 1 |
| Strength (first ingredient only, as recorded) | Ixabepilone (45mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ixabepilone-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (epothilone, microtubule stabilizer) |
| Myelosuppression Risk | High (neutropenia was the main dose-limiting toxicity in paediatric studies) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential, liver function, and neuropathy assessment |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindications / risk conditions (from the TxGNN model (deep learning), not label text; these may reflect similarities the model learned between related diseases, not biological evidence)**: liver failure and liver disease, hyperbilirubinaemia (including Gilbert syndrome), gallbladder disease, thrombocytopenia, neutropenia, agranulocytosis, anaemia, peripheral neuropathy and other peripheral nervous system disease, heart disease (including coronary artery disease, myocardial ischaemia, heart conduction disease and sudden cardiac arrest), cardiovascular disease, diabetes mellitus and diabetic ketoacidosis.
- **Drug Interactions**: 276 interactions were identified. The major-level ones include deferiprone and samarium (153Sm) lexidronam. Moderate-level ones include aprepitant, dexamethasone, cimetidine, clarithromycin, clotrimazole, metronidazole, miconazole, rosuvastatin, simvastatin, tinidazole, troglitazone, cobicistat, deferasirox, palifermin, strontium chloride Sr-89, fostamatinib, lusutrombopag and chloroquine. Many of these likely involve CYP3A4 or myelosuppression effects.
- **Known toxicity from the literature**: Peripheral neuropathy is usually mild to moderate, sensory and cumulative. Neutropenia is the main dose-limiting toxicity.

The package insert warnings for the India products were not available, so please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold (treat as a research question)**

**Rationale:**
The evidence is L2. It rests on one completed Phase 2 trial in a mixed refractory paediatric and young-adult solid tumour population and a supporting Phase 1 study. Neither shows Ewing sarcoma-specific efficacy, and the literature does not show a clear objective response benefit. Safety screening cannot proceed without the India package insert.

**To proceed, the following is needed:**
- Ewing sarcoma-specific response data from NCT00331643 and the Children's Oncology Group study (PMID 20068084)
- India package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data (MOA) from DrugBank
- A safety monitoring plan for paediatric and young-adult patients, covering neutropenia, neuropathy and hepatic impairment

**Other predicted indications:** The remaining nine predictions (salivary gland-type breast cancer, breast papillomatosis, breast leiomyoma, breast lipoma, diabetic mastopathy, giant adenofibroma of the breast, benign neoplasm of male breast, subareolar duct papillomatosis and infiltrating nipple syringomatous adenoma) are at L5 with **Hold** recommendations. They have no supporting trials, and the literature listed for benign neoplasm of male breast concerns malignant disease and does not support that indication. Most are benign conditions where the toxicity of a cytotoxic agent is not justified. The high scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ixempra (ixabepilone) prescribing information, R-Pharm US Operating, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=241f0b1e-8b95-470d-876f-bf1804daaf18) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

