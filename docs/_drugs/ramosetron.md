---
layout: default
title: Ramosetron
parent: Model Prediction Only (L5)
nav_order: 723
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Ramosetron: predicted new indication Insomnia (evidence level L5). Approved use: Not listed in the Indian license records compiled for this report"
monitor_inn: "Ramosetron"
drugbank_id: DB09290
predicted_indications: ["insomnia (disease)", "migraine disorder"]
---

# Ramosetron
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Ramosetron: From Its Marketed Use to Insomnia
{: .text-alpha }

## One-Sentence Summary

Ramosetron is a selective 5-HT3 receptor antagonist that is marketed in India as tablets and an injection.
The TxGNN model predicts it may be effective for **insomnia**, with a second prediction for **migraine disorder**.
Currently **no clinical trials and no publications** support either prediction, so this is a model-only signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not listed in the Indian license records compiled for this report |
| Predicted New Indication | Insomnia |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of ramosetron as: Serotonin 3 (5-HT3) receptor antagonist ([ChEMBL CHEMBL3181841 (ramosetron hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3181841), CC BY-SA 3.0; accessed 2026-12-01.) Ramosetron is known to be a selective 5-HT3 receptor antagonist, a class used for nausea and vomiting and for diarrhoea-predominant irritable bowel syndrome. Mechanistically, it may be applicable to insomnia, but this has not been demonstrated.

A plausible link is serotonergic signalling. 5-HT3 receptors are found in brain regions involved in sleep-wake regulation, and gut-brain axis signalling may influence sleep quality. However, preclinical data on 5-HT3 antagonism and sleep architecture are mixed, and there is no direct evidence for ramosetron.

The second-ranked prediction, **migraine disorder** (score 0.9906), rests on similar reasoning. Serotonin is involved in trigeminovascular activation, and 5-HT3 antagonists already relieve migraine-associated nausea and vomiting. Other drugs in the class have shown limited or inconsistent effects on migraine pain itself. Like insomnia, this prediction is also at evidence level L5 with a Hold recommendation.

<!-- review:begin in-lt-20261225-ramosetron-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ramosetron is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02803788](https://clinicaltrials.gov/study/NCT02803788) | Post-operative Nausea Vomiting in Laparoscopic Cholecystectomy | Phase 4 | Unknown | 100 | GMC Haldwani | 2015-07 – 2016-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ramosetron-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 107757 | Ibset Tablet | Strip of 15 tablets | Valid |
| 150936 | Nozia Tablet | Strip of 2 tablets | Valid |
| 151215 | Nozia Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, ramosetron is recorded as oral tablets and an injection. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-ramosetron-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three are single-ingredient products from Zydus Cadila and are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-ramosetron-1 -->

<!-- review:begin in-lf-20261225-ramosetron-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ramosetron the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 2 tablets | 1 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Ramosetron (0.1mg) | 1 |
| Strength (first ingredient only, as recorded) | Ramosetron (5mcg) | 1 |
| Strength (first ingredient only, as recorded) | Ramosetron (0.3mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ramosetron-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The insomnia prediction has a high model score but no clinical trials or publications behind it, so it stays at evidence level L5. The migraine prediction is in the same position. Package insert safety data is also missing, which blocks safety screening.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator's product information
- Confirmed approved indications for the three registered products
- Mechanism of action data for ramosetron
- Literature and trial searches specific to ramosetron in insomnia (and migraine)
- Assessment of whether the available routes (oral, injectable) suit the intended use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All three are single-ingredient products from Zydus Cadila and are currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3181841 (ramosetron hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3181841) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

