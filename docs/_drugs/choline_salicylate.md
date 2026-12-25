---
layout: default
title: Choline Salicylate
parent: Model Prediction Only (L5)
nav_order: 180
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Choline salicylate"
predicted_indications: ["Prinzmetal angina", "hypertensive disorder", "migraine disorder", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "malignant renovascular hypertension", "Raynaud disease", "pulmonary hypertension"]
description: "Choline Salicylate: predicted new indication Prinzmetal angina (evidence level L5). In India: at least 20 listed products"
---

# Choline Salicylate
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

## Choline Salicylate: Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Choline salicylate is a salicylate-class anti-inflammatory compound, marketed in India mainly as topical oral and dental gels and related oral products.
The TxGNN model predicts it for **Prinzmetal angina**, but there are **no clinical trials and no publications** supporting this direction, so the prediction remains a model output only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of choline salicylate as: Diagnostic agent ([ChEMBL CHEMBL2095207 (choline c-11): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2095207), CC BY-SA 3.0; accessed 2026-12-01.) As a salicylate, it is generally expected to inhibit prostaglandin synthesis, which explains its anti-inflammatory and analgesic use.

No clear mechanistic link to Prinzmetal angina was identified. This condition is driven by coronary vasospasm, and its standard therapies are calcium channel blockers and nitrates. Salicylates are not established vasodilators, and high-dose NSAID-type drugs can have adverse cardiovascular or renal effects.

The high prediction score is therefore not backed by clinical or mechanistic evidence, and it should be read as a statistical association from the model rather than a reasoned therapeutic hypothesis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-choline_salicylate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Choline Salicylate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01769950](https://clinicaltrials.gov/study/NCT01769950) | Choline-PET for Evaluating the Incidence of Nodal Metastases Among Newly Diagnosed Patients of Prostate Cancer | N/A | Unknown | 120 | HealthCare Global- Bangalore Institute of Oncology | 2013-01 – 2014-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-choline_salicylate-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records may be partial. The approved indication text is not recorded for any of them.

<!-- review:begin in-lic-20261124c-choline_salicylate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The data compiled for this report list 20 valid single-ingredient licences, and none are cancelled." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-choline_salicylate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26324 | B-Folcin Gel | Tube of 10 gm Dental Gel | Valid |
| 40921 | Curasil Gel | Tube of 10 gm Dental Gel | Valid |
| 63218 | Dentocare Liquid | Bottle of 15 ml Liquid | Valid |
| 85017 | Fitgel Mouth Gel | Tube of 15 gm Dental Gel | Valid |
| 95485 | G-Cure Mouth Ulcers Gel | Tube of 10 gm Dental Gel | Valid |
| 161817 | Oracool Gel | Tube of 10 gm Dental Gel | Valid |
| 163462 | Orawin Gel | Tube of 10 gm Dental Gel | Valid |
| 164166 | Orosoothe Gel | Tube of 10 gm Dental Gel | Valid |
| 166376 | Orturm Dental Gel | Tube of 35 gm Dental Gel | Valid |
| 167998 | Orasia Dental Gel | Tube of 15 gm Dental Gel | Valid |
| 168414 | Oragone Dental Gel | Tube of 10 gm Dental Gel | Valid |
| 170509 | Orazox Dental Gel | Tube of 10 gm Dental Gel | Valid |
| 171279 | Ora-Time Gel | Tube of 10 gm Dental Gel | Valid |
| 200486 | Seleno Tablet | Strip of 10 tablets | Valid |
| 215761 | Tess CS Oral Gel | Bottle of 10 ml Dental Gel | Valid |
| 230723 | Ulciwok Gel | Tube of 10 gm Dental Gel | Valid |
| 236766 | Viloral Mouth Paint | Bottle of 20 ml Paint | Valid |
| 244768 | Xerosore Gel | Tube of 10 gm Dental Gel | Valid |
| 246395 | Zytee RB Gel | Tube of 10 ml Dental Gel | Valid |
| 246420 | Zytee Dental Gel | Tube of 10 ml Dental Gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-choline_salicylate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Choline Salicylate the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 10 gm Dental Gel | 11 |
| Pack and dosage form | tube of 10 ml Dental Gel | 2 |
| Pack and dosage form | tube of 15 gm Dental Gel | 2 |
| Pack and dosage form | bottle of 15 ml Liquid | 1 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Pack and dosage form | bottle of 20 ml Paint | 1 |
| Pack and dosage form | tube of 35 gm Dental Gel | 1 |
| Pack and dosage form | bottle of 10 ml Dental Gel | 1 |
| Strength (first ingredient only, as recorded) | Choline Salicylate (NA) | 9 |
| Strength (first ingredient only, as recorded) | Choline Salicylate (8.7% w/w) | 7 |
| Strength (first ingredient only, as recorded) | Choline Salicylate (9% w/v) | 2 |
| Strength (first ingredient only, as recorded) | Choline Salicylate (8.7%) | 1 |
| Strength (first ingredient only, as recorded) | Choline Salicylate (8.70% w/w) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-choline_salicylate-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were found in the interaction databases. Examples include:
  - Moderate: corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide), sulfonylurea antidiabetics (chlorpropamide, acetohexamide, glimepiride, glipizide, glyburide), insulins, antacids (aluminum hydroxide, calcium carbonate), activated charcoal, and fenfluramine/dexfenfluramine.
  - Minor: proton pump inhibitors (rabeprazole, dexlansoprazole).
- **Predicted-indication concern**: NSAID-class drugs can interfere with blood pressure control and renal perfusion, which matters for patients with cardiovascular disease.

Please refer to the package insert for warnings and contraindications, as none were available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score (0.9984) but no clinical trials, no publications and no plausible mechanistic link to coronary vasospasm. Evidence stays at L5.

**To proceed, the following is needed:**
- Mechanism of action data for choline salicylate
- Package insert warnings and contraindications from the India licences
- Any preclinical or clinical study directly addressing Prinzmetal angina
- A cardiovascular safety assessment, given the known effects of NSAID-class drugs on blood pressure and renal function

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2095207 (choline c-11): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2095207) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

