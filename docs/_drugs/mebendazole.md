---
layout: default
title: Mebendazole
parent: Model Prediction Only (L5)
nav_order: 516
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Mebendazole"
predicted_indications: ["acne (disease)"]
description: "Mebendazole: predicted new indication Acne (disease) (evidence level L5). In India: at least 20 listed products"
---

# Mebendazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Mebendazole: Acne (disease)
{: .text-alpha }

## One-Sentence Summary

Mebendazole is an anthelmintic (anti-worm) drug, originally used for intestinal worm infections such as pinworm (enterobiasis), roundworm (ascariasis) and whipworm (trichuriasis).
The TxGNN model predicts it may be effective for **acne**, but the data compiled for this report contain **no clinical trials** and **only 1 publication**, an unrelated case report, so the prediction is essentially unsupported.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Acne (disease) |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for mebendazole: "Mebendazole, a benzimidazole, is an anthelmintic. […] Mebendazole interferes with cellular tubulin formation in the helminth and causes ultrastructural degenerative changes in its intestine. As a result, its glucose uptake and the digestive and reproductive functions are disrupted, leading to immobilization, inhibition of egg production and death of the helminth." ([DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f), label version 2021-10-05; accessed 2026-11-19.) Based on general knowledge, mebendazole is a benzimidazole anthelmintic that is understood to bind parasite tubulin, disrupting microtubule-dependent processes such as glucose uptake. This is well established for intestinal worm infections.

That mechanism does not map onto acne. Acne is driven by excess sebum, follicular blockage, *Cutibacterium acnes* and inflammation, and none of these is a recognised target of tubulin-binding anthelmintics. The high TxGNN score (0.9920) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The only retrieved publication is an unrelated parasitic case report that mentions acne-like skin lesions, which looks like a spurious match.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7072899](https://pubmed.ncbi.nlm.nih.gov/7072899/) | 1982 | Case report (unrelated condition) | The American Journal of Tropical Medicine and Hygiene | Report of human proliferative sparganosis in Venezuela. The patient had acne-like skin lesions as a symptom of the parasitic infection, which does not support mebendazole as an acne treatment. |

---

<!-- review:begin in-lt-20261225-mebendazole-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Mebendazole is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04443049](https://clinicaltrials.gov/study/NCT04443049) | To Study the Effects of Addition of Mebendazole to Lenvatinib in Cirrhotics With Advanced Hepatocellular Carcinoma. | N/A | Unknown | 170 | Institute of Liver & Biliary Sciences | 2020-07-10 – 2022-06-19 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-mebendazole-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The registration data supplied no approved-indication text.

<!-- review:begin in-lic-20261124c-mebendazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-mebendazole-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 18317 | Acavom 100mg Tablet | Strip of 6 tablets | Valid |
| 60290 | D Worm Tablet | Strip of 1 Tablet | Valid |
| 78136 | Emzol 100mg Suspension | Bottle of 30 ml Suspension | Valid |
| 105930 | H R T 100mg Tablet | Strip of 10 tablets | Valid |
| 123391 | Levasol M 100 mg/150 mg Tablet | Strip of 1 Tablet | Valid |
| 124960 | Levasol M Syrup | Bottle of 10 ml Syrup | Valid |
| 134860 | Mebex 500mg Tablet | Strip of 1 Tablet | Valid |
| 136436 | Min Min 100mg Tablet | Strip of 10 tablets | Valid |
| 136932 | Mebenth 100mg Tablet | Strip of 6 tablets | Valid |
| 137205 | Mabel 100mg Tablet | Strip of 6 tablets | Valid |
| 138278 | Mebidex 100mg Tablet | Strip of 6 tablets | Valid |
| 140115 | Mex 100mg Tablet | Strip of 10 tablets | Valid |
| 153261 | Nuzole 100mg Tablet | Strip of 6 tablets | Valid |
| 185356 | Raid 100mg/150mg Tablet | Strip of 1 Tablet | Valid |
| 193683 | Raid Suspension | Bottle of 10 ml Suspension | Valid |
| 202221 | StayHappi Mebendazole 100mg Tablet | Strip of 6 tablets | Valid |
| 202362 | Sta 500mg Tablet | Strip of 1 Tablet | Valid |
| 206648 | Sandin 100mg Tablet | Strip of 6 tablets | Valid |
| 241478 | Wormin 100mg Tablet | Strip of 6 tablets | Valid |
| 242781 | W Ban Suspension | Bottle of 30 ml Suspension | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-mebendazole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mebendazole the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 6 tablets | 8 |
| Pack and dosage form | strip of 1 Tablet | 5 |
| Pack and dosage form | strip of 10 tablets | 3 |
| Pack and dosage form | bottle of 30 ml Suspension | 2 |
| Pack and dosage form | bottle of 10 ml Suspension | 1 |
| Pack and dosage form | bottle of 10 ml Syrup | 1 |
| Strength (first ingredient only, as recorded) | Mebendazole (100mg) | 17 |
| Strength (first ingredient only, as recorded) | Mebendazole (500mg) | 2 |
| Strength (first ingredient only, as recorded) | Mebendazole (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mebendazole-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: liver disease and gallbladder disease.
- **Drug Interactions (10 recorded)**:
  - Moderate: metronidazole, iodide I-131, iodide I-123, phenobarbital, carbamazepine, ritonavir, fosphenytoin, phenytoin, primidone.
  - Minor: cimetidine.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no trials, the single retrieved publication is irrelevant to acne, and there is no plausible mechanistic link between mebendazole and acne pathophysiology.

**To proceed, the following is needed:**
- Any preclinical or clinical evidence that mebendazole affects acne-relevant pathways (sebum production, *C. acnes*, inflammation)
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India registrations
- Route and formulation assessment (the current products are oral or suspension forms)

**Other predictions in the same data set (for reference):**
- Support comes from observational studies, reviews and the WHO guideline. Benzimidazoles, mainly albendazole with mebendazole as an alternative, are already standard antiparasitic therapy, so these are existing-use confirmations rather than new repurposing. Long-term use requires liver function and blood count monitoring.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data are not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vermox (mebendazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a720c424-517a-461b-8e13-6c37caf8aa3f) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

