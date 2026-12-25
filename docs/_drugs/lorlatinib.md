---
layout: default
title: Lorlatinib
parent: Model Prediction Only (L5)
nav_order: 502
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Lorlatinib: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Non-small cell lung carcinoma / lung cancer"
monitor_inn: "Lorlatinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "pulmonary sulcus neoplasm", "lung germ cell tumor", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Lorlatinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Lorlatinib: From ALK-Positive Non-Small Cell Lung Cancer to Fibromatosis, Gingival
{: .text-alpha }

## One-Sentence Summary

Lorlatinib is a third-generation ALK/ROS1 tyrosine kinase inhibitor, originally used to treat non-small cell lung cancer (NSCLC).
The TxGNN model (deep learning) ranks **gingival fibromatosis** as its top predicted new indication (score 0.9981), but **no clinical trials and no publications** support this prediction, so it is a model-only signal.
The strongest evidence found for other top-ranked candidates in this list actually concerns the already approved NSCLC use, or ALK-driven neuroblastoma, not the predicted diseases themselves.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Non-small cell lung carcinoma / lung cancer |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lorlatinib: "Lorlatinib is a kinase inhibitor with in vitro activity against ALK and ROS1 as well as TYK1, FER, FPS, TRKA, TRKB, TRKC, FAK, FAK2, and ACK. Lorlatinib demonstrated in vitro activity against multiple mutant forms of the ALK enzyme, including some mutations detected in tumors at the time of disease progression on crizotinib and other ALK inhibitors." ([DailyMed: Lorbrena (lorlatinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b34d62d-e02a-4af3-bc0d-1571dd4ee76d), label version 2026-06-26; accessed 2026-11-19.) Based on known information, lorlatinib is a brain-penetrant, third-generation ALK/ROS1 kinase inhibitor. Its efficacy in ALK-positive NSCLC has been established in the Phase 3 CROWN trial, but there is no established link between ALK/ROS1 inhibition and gingival fibromatosis.

The prediction for gingival fibromatosis comes from the TxGNN model (deep learning) only, and its score may reflect similarities the model learned between related diseases, not biological evidence. There are no trials, no publications, and no plausible mechanistic rationale, so it should be treated as a hypothesis-generating signal at best.

Other highly ranked predictions show the same weakness:
- **Fibroma of lung, hamartoma of lung, pulmonary sulcus neoplasm, lung benign neoplasm:** these have no direct evidence. The literature attached to lung benign neoplasm is about malignant ALK-positive NSCLC, the already approved indication, and does not transfer to benign tumours. This appears to be a disease-ontology artifact.
- **Lung hilum carcinoma:** a single 2023 case report described a pathological complete response after neoadjuvant lorlatinib in ALK-positive lung cancer. This falls under the existing NSCLC indication, not a new one.
- **Lung germ cell tumor:** the literature is about ALK-driven neuroblastoma (including a Phase 1 trial), not lung germ cell tumors. It supports ALK-inhibition biology in ALK-aberrant tumours, and ALK-driven neuroblastoma may merit separate assessment.
- **Genetic disorders (VCP-related inclusion body myopathy, junctional epidermolysis bullosa, leukomelanoderma syndrome):** no plausible link to ALK/ROS1 inhibition. The literature retrieved for the last one concerns lorlatinib adverse effects, not efficacy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for gingival fibromatosis. No clinical trials were found for any of the top 10 predicted indications either. Related trial evidence appears only in the publications below (for example, the Phase 3 CROWN trial in NSCLC and a Phase 1 neuroblastoma trial, NCT03107988).

---

## Literature Evidence

No publications were found for the top predicted indication, gingival fibromatosis. The table below lists the most relevant publications retrieved for the other predicted indications; they relate to the approved NSCLC indication or to ALK-driven neuroblastoma, **not** to the predicted diseases.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33207094](https://pubmed.ncbi.nlm.nih.gov/33207094/) | 2020 | RCT (Phase 3 CROWN) | N Engl J Med | First-line lorlatinib vs crizotinib in advanced ALK-positive NSCLC (approved indication) |
| [38819031](https://pubmed.ncbi.nlm.nih.gov/38819031/) | 2024 | RCT (5-year follow-up) | J Clin Oncol | Long-term progression-free survival and intracranial benefit of lorlatinib vs crizotinib |
| [42217582](https://pubmed.ncbi.nlm.nih.gov/42217582/) | 2026 | RCT (7-year update) | Ann Oncol | Continued long-term PFS benefit in first-line ALK-positive NSCLC |
| [36535300](https://pubmed.ncbi.nlm.nih.gov/36535300/) | 2023 | RCT (CROWN analysis) | Lancet Respir Med | Updated 3-year efficacy and intracranial activity |
| [39368244](https://pubmed.ncbi.nlm.nih.gov/39368244/) | 2024 | Network meta-analysis | Lung Cancer | Lorlatinib compared with other ALK TKIs in first-line ALK-positive NSCLC |
| [37012551](https://pubmed.ncbi.nlm.nih.gov/37012551/) | 2023 | Phase 1 trial | Nat Med | Lorlatinib with or without chemotherapy in ALK-driven relapsed/refractory neuroblastoma showed safety and activity |
| [37147298](https://pubmed.ncbi.nlm.nih.gov/37147298/) | 2023 | Cohort / ctDNA study | Nat Commun | ctDNA reveals lorlatinib resistance mechanisms in ALK-driven neuroblastoma |
| [37934724](https://pubmed.ncbi.nlm.nih.gov/37934724/) | 2023 | Case report | Am J Case Rep | Pathological complete response after neoadjuvant lorlatinib in advanced ALK-positive lung cancer |
| [40287137](https://pubmed.ncbi.nlm.nih.gov/40287137/) | 2025 | Pharmacovigilance study | Endocr Pract | FAERS analysis of lorlatinib-associated metabolic effects (hypercholesterolemia, hypertriglyceridemia, weight gain) |
| [40551396](https://pubmed.ncbi.nlm.nih.gov/40551396/) | 2025 | Case report | Pediatr Blood Cancer | Pulmonary toxicity with concurrent lorlatinib and anti-GD2 antibody in neuroblastoma |

---

<!-- review:begin in-lt-20261225-lorlatinib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Lorlatinib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04541706](https://clinicaltrials.gov/study/NCT04541706) | Lorlatinib in ALK Inhibitor Treated Unresectable Advanced/Recurrent ALK-Positive Non Small Cell Lung Cancer Patients in India | Phase 4 | Completed | 100 | The Gujarat Cancer and Research Institute · Hemato Oncology Clinic Ahmedabad Pvt. Ltd · Artemis hospital and 9 more | 2020-08-27 – 2022-07-20 |
| [NCT05144997](https://clinicaltrials.gov/study/NCT05144997) | Lorlatinib Continuation Study | Phase 4 | Active Not Recruiting | 76 | Healthcare Global Enterprises · Bhaktivedanta Hospital & Research Institute | 2021-12-28 – 2029-10-25 |
| [NCT04362072](https://clinicaltrials.gov/study/NCT04362072) | Study of Lorlatinib In People With ALK-positive Non-small Cell Lung Cancer | Phase 4 | Completed | 71 | Rajiv Gandhi Cancer Institute And Research Centre · Healthcare Global Enterprises · Bhakti Vedanta Hospital and Research Institute | 2020-09-29 – 2024-10-23 |
| [NCT03052608](https://clinicaltrials.gov/study/NCT03052608) | A Study Of Lorlatinib Versus Crizotinib In First Line Treatment Of Patients With ALK-Positive NSCLC | Phase 3 | Active Not Recruiting | 296 | Artemis Hospital · Manipal Hospital · Srinivasam Cancer Care Multispeciality Hospitals India Pvt Ltd and 2 more | 2017-04-27 – 2028-12-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-lorlatinib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 129170 | Lorbriqua 25mg Tablet | Box of 30 tablets | Valid |
| 129171 | Lorbriqua 100mg Tablet | Box of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, lorlatinib is recorded as oral tablets (Lorbriqua). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-lorlatinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are valid single-ingredient oral products from Pfizer Ltd." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-lorlatinib-1 -->

---

<!-- review:begin in-lf-20261225-lorlatinib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lorlatinib the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | box of 30 tablets | 2 |
| Strength (first ingredient only, as recorded) | Lorlatinib (25mg) | 1 |
| Strength (first ingredient only, as recorded) | Lorlatinib (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lorlatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (ALK/ROS1 tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Lipid profile (hypercholesterolaemia and hypertriglyceridaemia are reported), plus routine blood counts and liver and renal function; pulmonary symptoms and CNS effects (see the adverse-event management publications) |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions:** 461 interactions are recorded. Major-level interactions include **dexamethasone** and **clarithromycin**. Moderate-level interactions include hydrocortisone, triamcinolone, betamethasone, bupropion, aprepitant, morphine, cimetidine, and several antidiabetic agents (dapagliflozin, empagliflozin, saxagliptin, linagliptin, glimepiride, chlorpropamide).
- **Adverse-event signals from the literature (not label text):** hyperlipidaemia and dyslipidaemia, acute respiratory distress syndrome (case report), Sweet syndrome (case report), and pulmonary toxicity when combined with anti-GD2 antibody therapy.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, gingival fibromatosis, is supported only by a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no trials, no publications, and no plausible ALK/ROS1 mechanism. The evidence level is L5. Strong evidence exists only for the already approved NSCLC use, and it cannot be carried over to the predicted diseases.

**To proceed, the following is needed:**
- Package insert warnings and contraindications (a blocking data gap for safety screening)
- Mechanism of action data (a high-priority gap)
- A biological rationale linking ALK/ROS1 signalling to gingival fibromatosis, supported by preclinical data
- Separate assessment of ALK-driven neuroblastoma as a distinct candidate indication, given the Phase 1 evidence
- Evaluation of route compatibility and the similarity of the predicted indication to the original one

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lorbrena (lorlatinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2b34d62d-e02a-4af3-bc0d-1571dd4ee76d) |
| 2026-12-01 | "Both licences are valid single-ingredient oral products from Pfizer Ltd." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

