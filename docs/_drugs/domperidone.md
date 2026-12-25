---
layout: default
title: Domperidone
parent: Model Prediction Only (L5)
nav_order: 282
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Domperidone: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Dyspepsia, heartburn, epigastric pain, nausea and vomiting"
monitor_inn: "Domperidone"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Domperidone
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

## Domperidone: From Upper Gastrointestinal Symptom Management to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Domperidone is a peripheral dopamine D2/D3 receptor antagonist used to manage dyspepsia, heartburn, epigastric pain, nausea and vomiting.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**,
but **no clinical trials and no publications** currently support this direction; it is a model-based prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Dyspepsia, heartburn, epigastric pain, nausea and vomiting (from general pharmacology information; the approved indication text in the India licences is blank) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9908 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of domperidone as: Dopamine D2 receptor antagonist ([ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, domperidone is a peripheral antagonist of dopamine D2 and D3 receptors (DRD2, DRD3). Its antiemetic and gastric prokinetic effects in dyspepsia and nausea are related to this action.

NSIAD is caused by gain-of-function mutations in the vasopressin V2 receptor gene (AVPR2). The mutated receptor is constitutively active, so the kidney retains water independently of arginine vasopressin. The data compiled for this report do not show a mechanistic link between dopamine D2/D3 blockade and this pathway. A plausible connection would require an effect on V2 receptor signalling or on water handling in the collecting duct, and nothing in the data supports that.

The very high TxGNN score is best read as a network-proximity signal. It may reflect shared associations with water balance, hyponatraemia or dopamine–vasopressin interactions, not a validated pharmacological mechanism. A D2/D3 antagonist would not be expected to correct a constitutively active V2 receptor. Domperidone is also known to cause hyperprolactinaemia and QT prolongation, which are unrelated to NSIAD pathophysiology.

## India Market Information

Domperidone is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is blank in all of them.

<!-- review:begin in-lic-20261124c-domperidone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Domperidone is marketed in India, with 20 valid single-ingredient registrations and no cancelled ones." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-domperidone-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 76048 | Esoclock-DSR Capsule | Strip of 10 capsule sr | Valid |
| 80122 | Esomne-DSR Capsule | Strip of 10 capsule sr | Valid |
| 80235 | Esorna D 30mg/40mg Capsule SR | Strip of 10 capsule sr | Valid |
| 83843 | Emstal 8mg Tablet | Strip of 10 tablets | Valid |
| 137918 | Medzole-DSR Capsule | Strip of 15 capsule sr | Valid |
| 169137 | Ormedol D 10mg/20mg Capsule | Strip of 10 capsules | Valid |
| 171026 | Omestat D 10mg/20mg Capsule | Strip of 15 capsules | Valid |
| 177565 | Pantif-DSR Capsule | Strip of 10 capsule sr | Valid |
| 179889 | Petu D 10mg/40mg Tablet | Strip of 10 tablets | Valid |
| 180451 | Pavocam D 30mg/40mg Capsule SR | Strip of 10 capsule sr | Valid |
| 181124 | Pantar DM 10mg/40mg Tablet | Strip of 10 tablets | Valid |
| 181865 | Pantvin-D Tablet | Strip of 10 tablets | Valid |
| 182614 | Pinto D 10mg/40mg Tablet | Strip of 10 tablets | Valid |
| 188367 | Rabicool D 30mg/20mg Capsule SR | Strip of 10 capsule sr | Valid |
| 189637 | Rabecall D 30mg/20mg Capsule | Strip of 10 capsules | Valid |
| 191842 | Ralpan DSR Capsule | Strip of 10 capsule sr | Valid |
| 192147 | Rabsol D 10mg/20mg Tablet | Strip of 10 tablets | Valid |
| 198391 | Rabceaz-DSR Capsule | Strip of 10 capsule sr | Valid |
| 231706 | Uxl D 40mg/40mg Capsule | Strip of 10 capsules | Valid |
| 247682 | Zool DSR 30 mg/20 mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All registered forms are oral (tablets, capsules and sustained-release capsules).

<!-- review:begin in-lf-20261225-domperidone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Domperidone the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsule sr | 8 |
| Pack and dosage form | strip of 10 tablets | 6 |
| Pack and dosage form | strip of 10 capsules | 4 |
| Pack and dosage form | strip of 15 capsule sr | 1 |
| Pack and dosage form | strip of 15 capsules | 1 |
| Strength (first ingredient only, as recorded) | Domperidone (30mg) | 11 |
| Strength (first ingredient only, as recorded) | Domperidone (10mg) | 7 |
| Strength (first ingredient only, as recorded) | Domperidone (8mg) | 1 |
| Strength (first ingredient only, as recorded) | Domperidone (40mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-domperidone-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: long QT syndrome, familial long QT syndrome, torsades de pointes, liver disease, gallbladder disease. These come from drug–disease contraindication links in the TxGNN knowledge graph and should be confirmed against the product labelling.
- **Drug Interactions**: The interaction query completed, but it returned only pharmacological target entries, not drug–drug interactions. These are the dopamine D2 receptor (DRD2) and D3 receptor (DRD3), which are domperidone's primary targets.
- **Other known risks**: Domperidone is known to cause QT prolongation and hyperprolactinaemia. Its benefit-risk balance has been under review by the European Medicines Agency (reported in March 2013).

Package insert warnings and contraindications for the Indian products have not been obtained. Please refer to the package insert for complete safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials, no publications and no supported mechanism linking D2/D3 antagonism to the constitutively active V2 receptor in NSIAD. The knowledge graph also flags QT-related and hepatic concerns, and the Indian package insert safety data are still missing.

**To proceed, the following is needed:**
- Mechanism of action data for domperidone, and a mechanistic rationale connecting D2/D3 blockade (or another action) to V2 receptor signalling or collecting-duct water handling
- Package insert warnings and contraindications for the Indian products
- Approved indication text for the Indian licences
- Preclinical or literature evidence in NSIAD or related disorders of water balance
- A QT and cardiac risk assessment for the proposed patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL219916 (domperidone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL219916) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

