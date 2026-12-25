---
layout: default
title: Crizotinib
parent: Model Prediction Only (L5)
nav_order: 213
evidence_level: L5
indication_count: 9
monitor_inn: "Crizotinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "junctional epidermolysis bullosa", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
last_modified_at: 2026-11-24
description: "Crizotinib: predicted new indication Gingival fibromatosis (fibromatosis, gingival) (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Crizotinib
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

## Crizotinib: ALK/ROS1/MET tyrosine kinase inhibitor → Gingival fibromatosis (fibromatosis, gingival)
{: .text-alpha }

## One-Sentence Summary

Crizotinib is an oral kinase inhibitor that blocks ALK, ROS1 and MET.
The TxGNN model predicts it may be relevant to **gingival fibromatosis (fibromatosis, gingival)**,
but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Gingival fibromatosis (fibromatosis, gingival) |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Crizotinib inhibits the receptor tyrosine kinases ALK, ROS1 and MET. This description relies on the drug's generally known targets. According to the Mechanism of Action section of the US FDA-approved prescribing information for crizotinib: "Crizotinib is an inhibitor of receptor tyrosine kinases including ALK, Hepatocyte Growth Factor Receptor (HGFR, c-Met), ROS1 (c-ros), and Recepteur d'Origine Nantais (RON). Translocations can affect the ALK gene resulting in the expression of oncogenic fusion proteins." ([DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7), label version 2026-10-29; accessed 2026-11-19.)

No pathway has been shown that connects these targets to gingival fibromatosis, a condition of gum tissue overgrowth. The high TxGNN score (0.9981) is a computational output only. The analysis found no identified mechanistic link, and no similarity analysis with the drug's current use has been completed.

The prediction should therefore be treated as a hypothesis for screening, not as a supported repurposing direction.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-crizotinib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Crizotinib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03052608](https://clinicaltrials.gov/study/NCT03052608) | A Study Of Lorlatinib Versus Crizotinib In First Line Treatment Of Patients With ALK-Positive NSCLC | Phase 3 | Active Not Recruiting | 296 | Artemis Hospital · Manipal Hospital · Srinivasam Cancer Care Multispeciality Hospitals India Pvt Ltd and 2 more | 2017-04-27 – 2028-12-31 |
| [NCT04603807](https://clinicaltrials.gov/study/NCT04603807) | A Study to Compare the Efficacy and Safety of Entrectinib and Crizotinib in Participants With Advanced or Metastatic ROS1 Non-small Cell Lung Cancer (… | Phase 3 | Active Not Recruiting | 217 | MVR Cancer Centre and Research Institute · MOC Cancer Care & Research Centre (Unit of Cellcure Cancer Centre Pvt Ltd) · All India Institute Of Medical Sciences (AIIMS) and 2 more | 2021-09-30 – 2028-01-29 |
| [NCT06140836](https://clinicaltrials.gov/study/NCT06140836) | A Study of Repotrectinib Versus Crizotinib in Participants With Locally Advanced or Metastatic Tyrosine Kinase Inhibitor (TKI)-naïve ROS1-positive Non… | Phase 3 | Active Not Recruiting | 190 | Local Institution - 0102 · Local Institution - 0118 · Local Institution - 0044 and 5 more | 2023-12-21 – 2028-01-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-crizotinib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 48988 | Crizalk 200mg Capsule | Box of 60 capsules | Valid |
| 48989 | Crizalk 250mg Capsule | Box of 60 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, crizotinib is recorded as oral capsules (Crizalk). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-crizotinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both registrations are single-ingredient products from Pfizer Ltd and both are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-crizotinib-1 -->

<!-- review:begin in-lf-20261225-crizotinib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Crizotinib the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | box of 60 capsules | 2 |
| Strength (first ingredient only, as recorded) | Crizotinib (250mg) | 1 |
| Strength (first ingredient only, as recorded) | Crizotinib (200mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-crizotinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; liver function and cardiac monitoring are generally advised for this class |
| Handling Protection | Please refer to the package insert and local cytotoxic drug handling rules |

## Safety Considerations

- **Drug Interactions**: 566 interactions were identified in total. Major-level examples include clarithromycin, cisapride, dolasetron, eliglustat and granisetron. Moderate-level examples include famotidine, metformin, loperamide, bupropion, aprepitant and dexamethasone.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no clinical trials, no literature and no identified mechanistic link, so the evidence level is L5. There is no basis yet to move toward development.

**To proceed, the following is needed:**
- Preclinical or mechanistic evidence linking ALK, ROS1 or MET signalling to gingival fibromatosis
- Detailed mechanism-of-action data for crizotinib
- Package insert warnings and contraindications from the local regulator
- A route and formulation assessment, since the available product is an oral capsule

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the data compiled for this report, so this description relies on the drug's generally known targets" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Xalkori (crizotinib) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a51b0de-47d6-455e-a94c-d2c737b04ff7) |
| 2026-12-01 | "Both registrations are single-ingredient products from Pfizer Ltd and both are currently v" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

