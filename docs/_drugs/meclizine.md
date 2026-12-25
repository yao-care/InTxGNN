---
layout: default
title: Meclizine
parent: Model Prediction Only (L5)
nav_order: 517
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Meclizine: predicted new indication Allergic urticaria (evidence level L5). Approved use: Central nervous system origin vertigo"
monitor_inn: "Meclizine"
predicted_indications: ["allergic urticaria", "common cold", "nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "cold urticaria"]
---

# Meclizine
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

## Meclizine: From Central Nervous System Vertigo and Motion Sickness to Allergic Urticaria
{: .text-alpha }

## One-Sentence Summary

Meclizine is a first-generation antihistamine, originally used to treat vertigo of central nervous system origin and motion sickness.
The TxGNN model predicts it may be effective for **Allergic Urticaria**, but **no clinical trials and no publications** were found to support this direction, so the prediction rests on model output and drug-class reasoning alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Central nervous system origin vertigo; motion sickness (the licence records contain no approved indication text) |
| Predicted New Indication | Allergic urticaria |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (16 of 16) – CDSCO approval status is not included in this data |
| Number of Listed Products | 16 (valid: 16) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for meclizine: "The precise mechanism by which meclizine exerts its therapeutic effect is unknown but is presumed to involve antagonism of the histamine H1 receptor." ([DailyMed: Meclizine Hydrochloride (meclizine) prescribing information, St. Mary's Medical Park Pharmacy](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d2ff762-041d-74ed-e063-6394a90ac588), label version 2026-10-06; accessed 2026-11-19.) Based on known information, meclizine is a first-generation piperazine H1-antihistamine with anticholinergic activity. Its efficacy in vertigo and motion sickness is established, and mechanistically it may be applicable to histamine-mediated conditions such as urticaria.

H1-antihistamines are the standard first-line therapy for urticaria, so the mechanistic link is plausible. However, this link rests on drug-class knowledge and the TxGNN prediction, not on any meclizine-specific data supplied for this report. Better-characterized antihistamines are already established for this condition, and non-sedating second-generation agents are generally preferred. The incremental value of meclizine is therefore unclear. Its sedation and anticholinergic burden are also relevant.

### Other Predicted Indications

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Comment |
|---|---|---|---|---|
| 2 | Common cold | 0.9949 | L5 | Possible symptomatic relief only (rhinorrhoea, sneezing); not disease-modifying |
| 3 | Nasal cavity disease | 0.9948 | L5 | Term too broad to test; a specific condition must be defined first |
| 4 | Pharyngitis | 0.9945 | L5 | No antimicrobial or anti-inflammatory action; at most symptom relief |
| 5 | Acute laryngopharyngitis | 0.9937 | L5 | Anticholinergic drying could worsen throat irritation |
| 6 | Cold urticaria | 0.9922 | L5 | Most direct mechanistic rationale; flagged as a research question |

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records contain no approved indication text.

<!-- review:begin in-lic-20261106-meclizine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sixteen valid single-ingredient registrations exist and none are cancelled." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-meclizine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 27140 | Bouquet M Tablet | Strip of 10 tablets | Valid |
| 30704 | Biozine 25mg/50mg Tablet | Strip of 10 tablets | Valid |
| 58351 | Diligan 25 Tablet | Strip of 15 tablets | Valid |
| 60901 | Diligan 50mg Tablet | Strip of 15 tablets | Valid |
| 94575 | Gladvert 25mg Tablet | Strip of 15 tablets | Valid |
| 135283 | Meczine Tablet SR | Strip of 10 tablet sr | Valid |
| 135377 | Meclicure SR Tablet | Strip of 10 tablet sr | Valid |
| 135625 | Meclisafe 50mg/5mg Tablet SR | Strip of 10 tablet sr | Valid |
| 136278 | Mevert 25mg Tablet | Strip of 10 tablets | Valid |
| 137269 | Mecbli SR Tablet | Strip of 10 tablet sr | Valid |
| 152787 | Nvp-Mac Tablet SR | Strip of 10 tablet sr | Valid |
| 173921 | PNV Tablet | Strip of 10 tablets | Valid |
| 177030 | Pregnitab Mcz Tablet | Strip of 10 tablets | Valid |
| 178034 | Pnv Plus 25 mg/2.5 mg Tablet | Strip of 10 tablets | Valid |
| 207611 | Suva 25mg/50mg Tablet | Strip of 10 tablets | Valid |
| 233644 | Vominos 25mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All products are oral tablets, including sustained-release forms.

---

<!-- review:begin in-lf-20261225-meclizine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Meclizine the data hold 16 product entries; entries not marked as discontinued: 16; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | strip of 10 tablet sr | 5 |
| Pack and dosage form | strip of 15 tablets | 3 |
| Strength (first ingredient only, as recorded) | Meclizine (25mg) | 10 |
| Strength (first ingredient only, as recorded) | Meclizine (50mg) | 5 |
| Strength (first ingredient only, as recorded) | Meclizine (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 16 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-meclizine-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: benign prostatic hyperplasia, angle-closure (closed-angle) glaucoma, pyloric stenosis, and bladder neck obstruction. These are consistent with the drug's anticholinergic activity.
- **Drug Interactions**: 252 interactions are recorded. Most are Moderate, mainly with other anticholinergic or antispasmodic agents (hyoscyamine, atropine, glycopyrronium, dicyclomine, trospium, clidinium, mepenzolate, methscopolamine), opioids and antidiarrhoeals (morphine, opium, loperamide, eluxadoline), and others such as metoclopramide, nabilone, and eliglustat. Two **Major** interactions are listed: **potassium citrate** and **potassium chloride**.
- **Other**: Sedation and anticholinergic burden are relevant, particularly in combination with the agents above.

Please refer to the package insert for the full warnings and contraindications, as these were not available for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a high model score and class-level pharmacology, with no clinical trials or literature (Evidence Level L5). Established, better-tolerated antihistamines already exist for urticaria, and the package insert safety information was not available.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- A literature search for any meclizine data in allergic, chronic, or physical (including cold) urticaria. Cold urticaria is the best-supported candidate for follow-up.
- A comparison against second-generation antihistamines to determine whether meclizine adds value
- A specific condition definition if "nasal cavity disease" is to be pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Meclizine Hydrochloride (meclizine) prescribing information, St. Mary's Medical Park Pharmacy](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5d2ff762-041d-74ed-e063-6394a90ac588) |
| 2026-12-25 | Registration facts for India (counted over 16 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

