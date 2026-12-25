---
layout: default
title: Amantadine
parent: Model Prediction Only (L5)
nav_order: 44
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Amantadine: predicted new indication Rasmussen subacute encephalitis (evidence level L5). Approved use: Parkinson disease and related parkinsonian and dystonic disorders"
monitor_inn: "Amantadine"
predicted_indications: ["Rasmussen subacute encephalitis", "transaldolase deficiency", "myelitis", "PLA2G6-associated neurodegeneration"]
---

# Amantadine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Amantadine: From Parkinson Disease to Rasmussen Subacute Encephalitis
{: .text-alpha }

## One-Sentence Summary

Amantadine was originally used to treat Parkinson disease and related movement disorders.
The TxGNN model predicts it may be effective for **Rasmussen subacute encephalitis**,
but **no clinical trials and no publications** currently support this specific prediction (the signal is model-based only).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Parkinson disease and related parkinsonian and dystonic disorders (the approved indication text for the Indian licences is not available) |
| Predicted New Indication | Rasmussen subacute encephalitis |
| TxGNN Prediction Score | 0.9948 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (12 of 12) – CDSCO approval status is not included in this data |
| Number of Listed Products | 12 (valid: 12) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for amantadine: "The mechanism by which amantadine exerts efficacy in the treatment of dyskinesia in patients with Parkinson's disease or as adjunctive treatment to levodopa/carbidopa in patients with Parkinson's disease experiencing 'off' episodes is unknown. Amantadine is a weak uncompetitive antagonist of the NMDA receptor." ([DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28), label version 2026-10-05; accessed 2026-11-19.) Based on known information, amantadine is an NMDA receptor antagonist with dopaminergic activity, and its efficacy in Parkinson disease and related movement disorders is established. Mechanistically, it may be applicable to Rasmussen encephalitis.

Rasmussen encephalitis is a rare, progressive inflammatory brain disease that causes severe seizures and loss of function on one side of the brain. Glutamate receptor-mediated excitotoxicity and autoimmune mechanisms have been proposed in this disease. NMDA receptor antagonism could therefore plausibly be relevant. This link is theoretical and unverified, and the prediction rests on the model score alone.

For context, other top-ranked predictions are myelitis (score 0.9924, indirect evidence from post-polio syndrome fatigue studies) and PLA2G6-associated neurodegeneration (score 0.9923, extrapolated from a case report in a related disorder). Both rank below Rasmussen encephalitis by score but have some literature, whereas Rasmussen encephalitis has none.

---

<!-- review:begin in-lt-20261225-amantadine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Amantadine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04936126](https://clinicaltrials.gov/study/NCT04936126) | Comparison of Antidepressant Augmentation With Amantadine vs Pramipexole vs Quetiapine in Treatment Resistant Depression | Phase 4 | Unknown | 150 | All India Institute of Medical Sciences | 2021-08-07 – 2024-09-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-amantadine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 141 | Amantrel Tablet | Strip of 15 tablets | Valid |
| 545 | Amantex Tablet | Strip of 15 tablets | Valid |
| 6509 | Amantide Capsule | Strip of 15 capsules | Valid |
| 38074 | Comantrel-T Tablet | Strip of 10 tablets | Valid |
| 39651 | Comantrel 100 Capsule | Strip of 10 capsules | Valid |
| 73243 | Ensorex 50mg Tablet | Strip of 15 tablets | Valid |
| 73591 | Ensorex 100mg Capsule | Strip of 15 capsules | Valid |
| 137606 | Manotrel 100mg Tablet | Strip of 10 tablets | Valid |
| 154636 | Neaman 100mg Capsule | Strip of 10 capsules | Valid |
| 173707 | Parkitidin Tablet | Strip of 10 tablets | Valid |
| 174170 | Parkitidin ER 129 Tablet | Strip of 10 tablet er | Valid |
| 174876 | Parkitidin ER 193 Tablet | Strip of 10 tablet er | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-amantadine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 12 registrations are valid single-ingredient products (none cancelled)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-amantadine-1 -->

---

<!-- review:begin in-lf-20261225-amantadine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Amantadine the data hold 12 product entries; entries not marked as discontinued: 12; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 3 |
| Pack and dosage form | strip of 15 tablets | 3 |
| Pack and dosage form | strip of 10 capsules | 2 |
| Pack and dosage form | strip of 15 capsules | 2 |
| Pack and dosage form | strip of 10 tablet er | 2 |
| Strength (first ingredient only, as recorded) | Amantadine (100mg) | 9 |
| Strength (first ingredient only, as recorded) | Amantadine (193mg) | 1 |
| Strength (first ingredient only, as recorded) | Amantadine (50mg) | 1 |
| Strength (first ingredient only, as recorded) | Amantadine (129mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 12 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-amantadine-1 -->

## Safety Considerations

- **Contraindications / disease associations flagged in the knowledge graph** (not label text): multiple system atrophy, postural orthostatic tachycardia syndrome, orthostatic hypotension, epilepsy, kidney disease, pyoureter, congestive heart failure, psychotic disorder, schizophreniform disorder, mental disorder, schizoaffective disorder, melanoma, angle-closure glaucoma, closed-angle glaucoma, substance-related disorder, substance abuse/dependence, atopic eczema, dermatitis.
  - Epilepsy is particularly relevant, because seizures are the dominant feature of Rasmussen encephalitis.
- **Drug Interactions**: 93 interactions were identified in total. Notable examples:
  - **Major**: bupropion.
  - **Moderate**: anticholinergic agents (atropine, scopolamine, hyoscyamine, glycopyrronium, dicyclomine, clidinium, mepenzolate, methscopolamine, propantheline, trospium), metoclopramide, and bowel-preparation products (polyethylene glycol with electrolytes, picosulfuric acid, sodium sulfate).

Please refer to the package insert for label warnings, as these were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but there are no clinical trials or publications for Rasmussen encephalitis, so the evidence is model-based only (L5). The knowledge graph also lists epilepsy as a contraindication, which needs careful consideration in a seizure-dominant disease.

**To proceed, the following is needed:**
- Mechanism of action data (MOA) and a documented link to Rasmussen encephalitis pathology
- A targeted literature search for amantadine or NMDA antagonists in Rasmussen encephalitis, and a search for registered trials
- Package insert warnings and contraindications from Indian manufacturers, including approved indication text
- A safety assessment of amantadine in patients with epilepsy
- Consideration of the other predictions (myelitis, PLA2G6-associated neurodegeneration) as research questions, since they have some indirect literature support

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gocovri (amantadine) prescribing information, Adamas Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=82ff865f-78f3-4c94-b6a9-727a54944b28) |
| 2026-12-01 | "All 12 registrations are valid single-ingredient products (none cancelled)." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 12 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

