---
layout: default
title: Diethylcarbamazine
parent: Model Prediction Only (L5)
nav_order: 266
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Diethylcarbamazine: predicted new indication Syndromic lymphedema (evidence level L5). Approved use: Filariasis and related conditions (elephantiasis, lymphedema, loiasis…"
monitor_inn: "Diethylcarbamazine"
predicted_indications: ["syndromic lymphedema", "primary lymphedema"]
---

# Diethylcarbamazine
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

## Diethylcarbamazine: From Filarial Lymphedema and Elephantiasis to Syndromic Lymphedema
{: .text-alpha }

## One-Sentence Summary

Diethylcarbamazine is an established antifilarial drug, originally used to treat filariasis and its complications such as lymphedema and elephantiasis, as well as loiasis, onchocerciasis and tropical pulmonary eosinophilia.
The TxGNN model predicts it may be effective for **syndromic lymphedema**, but there are **no clinical trials** and only **2 publications**, both on filarial infections and therefore only indirectly related.
The prediction most likely reflects network proximity to the approved filarial lymphedema indication rather than a real therapeutic signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Filariasis and related conditions (elephantiasis, lymphedema, loiasis, onchocerciasis, pulmonary eosinophilia) |
| Predicted New Indication | Syndromic lymphedema |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of diethylcarbamazine as: Nematode GABA-A receptor positive modulator ([ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937), CC BY-SA 3.0; accessed 2026-12-01.) The literature does describe diethylcarbamazine as predominantly a microfilaricide that affects the parasite's neuromuscular system and promotes immune-mediated cellular cytotoxicity. Its benefit in filarial lymphedema comes from killing microfilariae and reducing parasite-driven lymphatic damage.

Syndromic lymphedema is a genetic condition caused by developmental defects in lymphatic vessels. It has no parasitic cause, so the antiparasitic mechanism does not apply. The two retrieved publications concern tropical pulmonary eosinophilia and filariasis with chyluria. Both are infectious conditions and give only indirect support.

The high TxGNN score most likely arises from the shared "lymphedema" label with the approved filarial indication. It should be read as a network-proximity signal, not as evidence of mechanistic fit.

Other predictions follow the same pattern. They include primary lymphedema (score 0.9925). The score comes from the TxGNN model (deep learning), is driven by the lymphedema association, and has no direct supporting studies.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for syndromic lymphedema.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1580599](https://pubmed.ncbi.nlm.nih.gov/1580599/) | 1992 | Review | Annual Review of Medicine | Tropical pulmonary eosinophilia is caused by immune hyperresponsiveness to filarial parasites; describes clinical presentation (nocturnal cough, wheezing, eosinophilia) |
| [24772754](https://pubmed.ncbi.nlm.nih.gov/24772754/) | 2013 | Case report | J Assoc Physicians India | A woman with filarial chyluria and nephrotic-range proteinuria was treated with renal pelvic sclerotherapy plus diethylcarbamazine and remained asymptomatic at 19 months |

Neither publication studies syndromic lymphedema. Both address infectious filarial disease.

---

<!-- review:begin in-lt-20261225-diethylcarbamazine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Diethylcarbamazine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02005653](https://clinicaltrials.gov/study/NCT02005653) | Alternate Chemotherapy Regimens for the Clearance of W.Bancrofti Infection | Phase 4 | Completed | 146 | Vector Control Research Centre | 2009-02 – 2013-08 |
| [NCT00511004](https://clinicaltrials.gov/study/NCT00511004) | Effect of Albendazole Dose on Treatment of Lymphatic Filariasis | Phase 2 | Completed | 40 | Filariasis Chemotherapy Unit (FCU), T.D. Medical Hospital | 2007-07 – 2014-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-diethylcarbamazine-1 -->

## India Market Information

Diethylcarbamazine is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not recorded for these products.

<!-- review:begin in-lic-20261124c-diethylcarbamazine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Diethylcarbamazine is widely marketed in India, with 20 valid single-ingredient registrations and no cancelled ones." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-diethylcarbamazine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25862 | Benocide 100mg Forte Tablet | Strip of 30 tablets | Valid |
| 29062 | Bocet-BD 150mg/5mg Tablet | Strip of 10 tablets | Valid |
| 35444 | Carbamyl Forte 150 mg/2.5 mg Tablet | Strip of 10 tablets | Valid |
| 41774 | Carbarem Forte 250mg/5mg Tablet | Strip of 10 tablets | Valid |
| 58464 | Deecee Forte 150 mg/2.5 mg Tablet | Strip of 10 tablets | Valid |
| 58514 | Dec Tablet | Strip of 10 tablets | Valid |
| 58584 | Dec Forte Tablet | Strip of 10 tablets | Valid |
| 59242 | Deecee 50mg Syrup | Bottle of 60 ml Syrup | Valid |
| 59257 | Deecee 100mg Tablet | Strip of 10 tablets | Valid |
| 59978 | Delcar Forte 250 mg/5 mg Tablet | Strip of 10 tablets | Valid |
| 60109 | Decee Syrup | Bottle of 100 ml Syrup | Valid |
| 60467 | Deecee 120mg Syrup | Bottle of 100 ml Syrup | Valid |
| 73682 | Eofiles OD Tablet | Strip of 10 tablets | Valid |
| 75453 | Esnotone Tablet | Strip of 10 tablets | Valid |
| 81614 | Esnocof XP Tablet | Strip of 10 tablets | Valid |
| 103661 | Hetrazan 100 Tablet | Strip of 30 tablets | Valid |
| 114862 | Jilosyn 150mg/5mg Tablet | Strip of 10 tablets | Valid |
| 218711 | Trozan OD 120mg/5mg Syrup | Bottle of 60 ml Syrup | Valid |
| 246975 | Zinofil Forte Tablet | Strip of 10 tablets | Valid |
| 247129 | Zinofil Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available forms include oral tablets and syrups.

---

<!-- review:begin in-lf-20261225-diethylcarbamazine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Diethylcarbamazine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 14 |
| Pack and dosage form | bottle of 60 ml Syrup | 2 |
| Pack and dosage form | strip of 30 tablets | 2 |
| Pack and dosage form | bottle of 100 ml Syrup | 2 |
| Strength (first ingredient only, as recorded) | Diethylcarbamazine (150mg) | 5 |
| Strength (first ingredient only, as recorded) | Diethylcarbamazine (100mg) | 5 |
| Strength (first ingredient only, as recorded) | Diethylcarbamazine (120mg) | 3 |
| Strength (first ingredient only, as recorded) | Diethylcarbamazine (250mg) | 3 |
| Strength (first ingredient only, as recorded) | Diethylcarbamazine (300mg) | 2 |
| Strength (first ingredient only, as recorded) | Diethylcarbamazine (NA) | 1 |
| Strength (first ingredient only, as recorded) | Other items: 1 | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-diethylcarbamazine-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

The retrieved literature notes one relevant class warning: diethylcarbamazine can cause severe adverse ocular events in people with onchocerciasis, which limits its use in areas where onchocerciasis or loiasis is present.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output and a shared lymphedema label. There are no trials, the literature is only indirectly relevant, and syndromic lymphedema is a genetic developmental disorder with no plausible antiparasitic mechanism. The drug is already widely marketed, so access is not the obstacle. The lack of supporting evidence is.

**To proceed, the following is needed:**
- A plausible mechanism for non-infectious lymphedema (for example anti-inflammatory or immunomodulatory effects), supported by preclinical data
- Mechanism of action data for diethylcarbamazine
- Package insert warnings and contraindications for the Indian products
- Preclinical or early clinical studies directly in syndromic or other non-filarial lymphedema
- Review of whether other high-scoring predictions have any stronger direct evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL937 (diethylcarbamazine citrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL937) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

