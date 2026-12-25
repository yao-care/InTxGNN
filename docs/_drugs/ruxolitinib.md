---
layout: default
title: Ruxolitinib
parent: Model Prediction Only (L5)
nav_order: 758
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Ruxolitinib"
predicted_indications: ["uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lymphangiomyoma", "lymphangioleiomyomatosis", "liposarcoma", "familial rhabdoid tumor", "lung PEComa", "ovarian myxoid liposarcoma", "acquired hemophagocytic lymphohistiocytosis associated with malignant disease", "hemophagocytic syndrome associated with an infection"]
description: "Ruxolitinib: predicted new indication Uterine corpus perivascular epithelioid cell tumor (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Ruxolitinib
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

## Ruxolitinib: Uterine corpus perivascular epithelioid cell tumor
{: .text-alpha }

## One-Sentence Summary

Ruxolitinib is an oral JAK1/2 inhibitor originally used for myeloproliferative neoplasms such as myelofibrosis and polycythemia vera.
The TxGNN model predicts it may be effective for **uterine corpus perivascular epithelioid cell tumor (PEComa)**, with a very high score.
However, this is a **model prediction only**: **no clinical trials and no publications** were found for this specific indication.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Uterine corpus perivascular epithelioid cell tumor |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ruxolitinib: "Ruxolitinib, a kinase inhibitor, inhibits Janus Associated Kinases (JAKs), JAK1 and JAK2, which mediate the signaling of a number of cytokines and growth factors that are important for hematopoiesis and immune function. JAK signaling involves recruitment of STATs (signal transducers and activators of transcription) to cytokine receptors, activation, and subsequent localization of STATs to the nucleus leading to modulation of gene expression." ([DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b), label version 2026-07-20; accessed 2026-11-19.) Ruxolitinib is a JAK1/2 inhibitor, and its efficacy in myeloproliferative neoplasms is established. Mechanistically, it may be applicable to tumours in which JAK-STAT signalling plays a role.

For uterine PEComa, the link is speculative. PEComas are generally driven by mTOR/PI3K pathway activation, and possible crosstalk with JAK-STAT signalling is a hypothesis rather than an established finding. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence of JAK1/2 biology in this tumour.

The same pattern appears across the related PEComa-family predictions: benign PEComa, lung PEComa, lymphangiomyoma and lymphangioleiomyomatosis. These carry similarly high scores but no supporting studies.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin in-lt-20261225-ruxolitinib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ruxolitinib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02386800](https://clinicaltrials.gov/study/NCT02386800) | CINC424A2X01B Rollover Protocol | Phase 4 | Active Not Recruiting | 279 | Novartis Investigative Site | 2015-03-05 – 2032-04-05 |
| [NCT07357727](https://clinicaltrials.gov/study/NCT07357727) | A Phase 3 Study of Pelabresib (DAK539) and Ruxolitinib in Myelofibrosis (MF) | Phase 3 | Recruiting | 460 | Novartis Investigative Site | 2026-05-27 – 2030-12-27 |
| [NCT03112603](https://clinicaltrials.gov/study/NCT03112603) | A Study of Ruxolitinib vs Best Available Therapy (BAT) in Patients With Steroid-refractory Chronic Graft vs. Host Disease (GvHD) After Bone Marrow Tra… | Phase 3 | Completed | 330 | Novartis Investigative Site | 2017-06-29 – 2022-12-15 |
| [NCT02038036](https://clinicaltrials.gov/study/NCT02038036) | Ruxolitinib Efficacy and Safety in Patients With HU Resistant or Intolerant Polycythemia Vera vs Best Available Therapy. | Phase 3 | Completed | 149 | Novartis Investigative Site | 2014-03-25 – 2020-04-07 |
| [NCT03774082](https://clinicaltrials.gov/study/NCT03774082) | Activity, Safety and Pharmacokinetics in Pediatric Subjects With Moderate and Severe Chronic Graft vs. Host Disease After Allogeneic Stem Cell Transpl… | Phase 2 | Completed | 46 | Novartis Investigative Site | 2020-05-20 – 2024-08-26 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ruxolitinib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 113919 | Jakavi 5mg Tablet | Strip of 14 tablets | Valid |
| 113944 | Jakavi 20mg Tablet | Strip of 14 tablets | Valid |
| 114043 | Jakavi 15mg Tablet | Strip of 14 tablets | Valid |
| 114073 | Jakavi 20mg Tablet | Strip of 10 tablets | Valid |
| 114253 | Jakavi 15mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, ruxolitinib is recorded as oral tablets (Jakavi). The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records do not include approved indication text.

<!-- review:begin in-lic-20261201s-ruxolitinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient oral products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-ruxolitinib-1 -->

---

<!-- review:begin in-lf-20261225-ruxolitinib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ruxolitinib the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 14 tablets | 3 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Strength (first ingredient only, as recorded) | Ruxolitinib (15mg) | 2 |
| Strength (first ingredient only, as recorded) | Ruxolitinib (20mg) | 2 |
| Strength (first ingredient only, as recorded) | Ruxolitinib (5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ruxolitinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (kinase inhibitor), not a conventional cytotoxic agent |
| Myelosuppression Risk | Medium. Cytopenias such as thrombocytopenia, anaemia and neutropenia are recognised with JAK inhibitors; please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Low |
| Monitoring Items | CBC with differential, liver and renal function |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 338 interactions were recorded. The most clinically important are those rated **Major**:
  - Clarithromycin
  - Cobicistat
  - Deferasirox
  - Deferiprone
  - Ibritumomab tiuxetan
  - Tositumomab and Tositumomab (I-131)
  - Samarium (153Sm) lexidronam
- **Moderate** interactions include dexamethasone, rosuvastatin, fenfluramine, dexfenfluramine, sibutramine, troglitazone, palifermin and strontium chloride Sr-89.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for uterine PEComa rests on the model score alone (L5), with no trials, no literature and no established mechanistic rationale. The drug is marketed in India, but not for this indication.

Among the other predicted indications, **hemophagocytic lymphohistiocytosis (HLH)** is the best supported. It has a mechanistic rationale (JAK/STAT-driven cytokine storm), a response-stratified paediatric study, case series and retrospective cohorts, and is rated L3. It is a more promising repurposing candidate to prioritise. Myxoid liposarcoma has only preclinical JAK-STAT data.

**To proceed, the following is needed:**
- Evidence of JAK-STAT dependence in uterine PEComa (preclinical or case-level data)
- Detailed mechanism of action data (MOA)
- Package insert warnings and contraindications for the India-marketed products
- A decision on whether to re-prioritise the HLH indication, which would require a prospective trial design

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jakafi (ruxolitinib) prescribing information, Incyte Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f1c82580-87ae-11e0-bc84-0002a5d5c51b) |
| 2026-12-01 | "All five registrations are valid single-ingredient oral products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

