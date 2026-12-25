---
layout: default
title: Lomefloxacin
parent: Model Prediction Only (L5)
nav_order: 497
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Lomefloxacin"
predicted_indications: ["laryngotracheitis", "heart valve disease", "heart conduction disease", "congenital anomaly of ventricular septum", "heart neoplasm", "pericardium disease", "myocardial rupture", "cardiac anomalies-heterotaxy syndrome", "carcinoid heart disease", "heart aneurysm"]
description: "Lomefloxacin: predicted new indication Laryngotracheitis (evidence level L5). In India: 15 listed products (15 not discontinued)"
---

# Lomefloxacin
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

## Lomefloxacin: Laryngotracheitis
{: .text-alpha }

## One-Sentence Summary

Lomefloxacin is a fluoroquinolone antibacterial, originally used to treat urinary tract infection and bronchitis.
The TxGNN model predicts it may be effective for **laryngotracheitis**,
but there are currently **no clinical trials** and **no publications** supporting this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Laryngotracheitis |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (15 of 15) – CDSCO approval status is not included in this data |
| Number of Listed Products | 15 (valid: 15) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of lomefloxacin as: Bacterial DNA gyrase inhibitor ([ChEMBL CHEMBL1728 (lomefloxacin hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1728), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, lomefloxacin is a fluoroquinolone, a class that inhibits bacterial DNA gyrase and topoisomerase IV. Its use in bronchitis is established, and a respiratory-tract infection indication may be mechanistically applicable to laryngotracheitis.

The link is limited, however. Laryngotracheitis (croup) is mostly viral, so an antibacterial agent has little relevance except in bacterial tracheitis. The high TxGNN score is most likely driven by network proximity to respiratory infection indications rather than by direct biological evidence.

Other predictions in the top 10 are mostly cardiac conditions (heart valve disease, heart conduction disease, heart aneurysm, myocardial rupture and others). These have no plausible mechanistic basis, and some conflict with known fluoroquinolone safety signals. The scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. They are not recommended for further evaluation:
- Fluoroquinolones are associated with QT prolongation and arrhythmia risk.
- They are associated with aortic aneurysm/dissection and valve regurgitation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 87421 | Floxaday 400mg Tablet | Strip of 6 tablets | Valid |
| 92188 | Floxaquin LA 400mg Tablet | Strip of 4 tablets | Valid |
| 100528 | Gynalom 400mg Tablet | Strip of 5 tablets | Valid |
| 124626 | Lomef 400mg Tablet | Strip of 10 tablets | Valid |
| 125913 | Lomin 400mg Tablet | Strip of 10 tablets | Valid |
| 126983 | Loflox Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 127266 | Lomedon 400mg Tablet | Strip of 5 tablets | Valid |
| 130215 | Lomibact 3mg Drop | Packet of 5 ml Drop | Valid |
| 130531 | Lomexel 400mg Tablet | Strip of 10 tablets | Valid |
| 130619 | Lom 0.3% Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 130631 | Lomegen 400mg Tablet | Strip of 10 tablets | Valid |
| 211833 | Soloflox 400mg Tablet | Strip of 4 tablets | Valid |
| 228185 | Taurlom 400mg Tablet | Strip of 10 tablets | Valid |
| 234724 | Vivo 400mg Tablet | Strip of 10 tablets | Valid |
| 236811 | Vivo 400mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, lomefloxacin is recorded mostly as 400 mg oral tablets, with additional drop and eye drop formulations. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-lomefloxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 15 registrations are valid single-ingredient products. Most are 400 mg oral tablets, with additional drop and eye drop formulations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-lomefloxacin-1 -->

<!-- review:begin in-lf-20261225-lomefloxacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lomefloxacin the data hold 15 product entries; entries not marked as discontinued: 15; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 7 |
| Pack and dosage form | strip of 4 tablets | 2 |
| Pack and dosage form | strip of 5 tablets | 2 |
| Pack and dosage form | packet of 5 ml Eye Drop | 2 |
| Pack and dosage form | strip of 6 tablets | 1 |
| Pack and dosage form | packet of 5 ml Drop | 1 |
| Strength (first ingredient only, as recorded) | Lomefloxacin (400mg) | 12 |
| Strength (first ingredient only, as recorded) | Lomefloxacin (0.3% w/v) | 2 |
| Strength (first ingredient only, as recorded) | Lomefloxacin (3mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 15 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lomefloxacin-1 -->

## Safety Considerations

- **Drug Interactions**: 238 interacting drugs were identified. Examples of **Major** interactions include:
  - Corticosteroids: hydrocortisone, dexamethasone, betamethasone, triamcinolone
  - Bupropion
  - Chlorpropamide

  Examples of **Moderate** interactions include:
  - Antidiabetic agents: metformin, pioglitazone, acarbose, alogliptin, albiglutide, canagliflozin
  - Famotidine
  - Loperamide
  - Acetylsalicylic acid
  - Calcium-containing products

- **Class-level cardiovascular signals**: Fluoroquinolones are associated with QT prolongation, aortic aneurysm/dissection and valve regurgitation. These are relevant for any cardiac-related repurposing and argue against it.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score, with no clinical trials or literature (Evidence Level L5). Laryngotracheitis is mostly viral, which limits the relevance of an antibacterial. Fluoroquinolone safety concerns also argue for caution.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Literature and trial searches on fluoroquinolone use in bacterial tracheitis or laryngotracheobronchitis
- A comparison against current standard-of-care antibacterials for respiratory infections, plus a benefit-risk review given the class safety signals

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All 15 registrations are valid single-ingredient products. Most are 400 mg oral tablets, w" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1728 (lomefloxacin hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1728) |
| 2026-12-25 | Registration facts for India (counted over 15 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

