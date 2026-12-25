---
layout: default
title: Isopropamide
parent: Model Prediction Only (L5)
nav_order: 451
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Isopropamide"
predicted_indications: ["gastroduodenitis", "overactive bladder (disease)"]
description: "Isopropamide: predicted new indication Gastroduodenitis (evidence level L5). In India: 6 listed products (6 not discontinued)"
---

# Isopropamide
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

## Isopropamide: Gastroduodenitis
{: .text-alpha }

## One-Sentence Summary

Isopropamide is an antimuscarinic (anticholinergic) drug originally used to treat peptic ulcer disease.
The TxGNN model predicts it may be effective for **gastroduodenitis**,
but currently there are **0 clinical trials** and **0 publications** supporting this prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Gastroduodenitis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of isopropamide as: Muscarinic acetylcholine receptor M3 antagonist; Muscarinic acetylcholine receptor M1 antagonist ([ChEMBL CHEMBL1200347 (isopropamide iodide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200347), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, isopropamide is a quaternary ammonium antimuscarinic agent. Its use in peptic ulcer disease is established, and mechanistically it may be applicable to gastroduodenitis.

Blocking muscarinic receptors can reduce gastric acid secretion and gastrointestinal motility and spasm. These effects are plausibly relevant to inflammatory conditions of the stomach and duodenum. Gastroduodenitis is also closely related to the approved use, peptic ulcer disease, since both affect the same part of the upper gastrointestinal tract.

This link is inferred from the drug class and has not been confirmed. The very high TxGNN score is likely driven by how close this disease is to the existing peptic ulcer indication.

**A second prediction** is overactive bladder (score 0.9988). Antimuscarinics are an established class for this condition, because they reduce involuntary bladder muscle contractions. However, isopropamide is a quaternary ammonium compound with limited tissue penetration, and no bladder-specific data are available. It would also need to be compared against better-characterised approved antimuscarinics such as oxybutynin, tolterodine and solifenacin. It also has no supporting trials or literature and is rated L5 / Hold.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 96257 | Gastobid Tablet | Strip of 10 tablets | Valid |
| 199806 | Stelbid Tablet | Strip of 10 tablets | Valid |
| 200066 | Stelbid 2 Tablet | Strip of 10 tablets | Valid |
| 201096 | Stelabid 5mg/1mg Tablet | Strip of 10 tablets | Valid |
| 202024 | Stelbid 5mg/2mg Tablet | Strip of 10 tablets | Valid |
| 202131 | Spascol 5mg/1mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. All are oral tablets.

<!-- review:begin in-lic-20261106-isopropamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 6 registrations are valid single-ingredient entries (the table lists the first 5)." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-isopropamide-1 -->

<!-- review:begin in-lic-20261124b-isopropamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The remaining registration is Stelbid 2 Tablet (200066). All are oral tablets." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-isopropamide-1 -->

<!-- review:begin in-lf-20261225-isopropamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Isopropamide the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 6 |
| Strength (first ingredient only, as recorded) | Isopropamide (5mg) | 6 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-isopropamide-1 -->

## Safety Considerations

- **Conditions flagged in the knowledge graph as contraindications** (from drug-disease relationships in the TxGNN knowledge graph, not from package insert text):
  - Cardiovascular: hypertension, orthostatic hypotension, postural orthostatic tachycardia syndrome, multiple system atrophy, long QT syndrome (including familial), torsades de pointes, coronary artery disease, myocardial infarction, coronary thrombosis
  - Neurological: epilepsy, basal ganglia disease, focal hand dystonia, blepharospasm
  - Gastrointestinal, hepatic and renal: gastric ulcer, kidney disease, pyoureter, liver disease, gallbladder disease
  - Haematological: thrombocytopenia, neutropenia, agranulocytosis
  - Other: hyperglycaemia, benign prostatic hyperplasia, obesity disorders (including monogenic obesity), substance abuse/dependence, female breast carcinoma
- **Class-related adverse effects** to consider: dry mouth, constipation, urinary retention, and cognitive effects.

Please refer to the package insert for label-based warnings, contraindications and drug interaction information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a computational score and class-level mechanistic reasoning. No clinical trials or publications support it, and neither label-based safety data nor mechanism of action data are available. Gastroduodenitis is closely related to the approved peptic ulcer use, which makes the prediction plausible but not yet evidence-backed.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator, to enable safety screening
- Detailed mechanism of action data (for example from DrugBank)
- Clinical or observational evidence for gastroduodenitis (trials or literature)
- Approved indication text for the registered products
- Route and dosing compatibility assessment for the new indication
- For overactive bladder, a comparison against approved antimuscarinics and an assessment of tissue penetration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200347 (isopropamide iodide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200347) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

