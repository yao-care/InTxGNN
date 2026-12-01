---
layout: default
title: Naftopidil
parent: Model Prediction Only (L5)
nav_order: 576
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Naftopidil: predicted new indication Ambras type hypertrichosis universalis congenita (evidence level L5). Approved use: Benign prostatic hyperplasia"
monitor_inn: "Naftopidil"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality"]
---

# Naftopidil
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Naftopidil: From Benign Prostatic Hyperplasia to Ambras Type Hypertrichosis Universalis Congenita
{: .text-alpha }

## One-Sentence Summary

Naftopidil was originally used to treat benign prostatic hyperplasia (BPH).
The TxGNN model predicts it may be effective for **Ambras type hypertrichosis universalis congenita**,
but there are currently **no clinical trials** and **no publications** supporting this direction. The prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Benign prostatic hyperplasia |
| Predicted New Indication | Ambras type hypertrichosis universalis congenita |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of naftopidil as: Alpha-1d adrenergic receptor antagonist ([ChEMBL CHEMBL142635 (naftopidil): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142635), CC BY-SA 3.0; accessed 2026-11-19.) Based on general pharmacological knowledge, naftopidil is an alpha-1 adrenergic receptor antagonist (preferentially alpha-1D) and is marketed for benign prostatic hyperplasia, where it relaxes smooth muscle in the prostate and bladder neck.

The link to the predicted indication is weak. Ambras syndrome is a congenital hypertrichosis linked to chromosome 8q regulatory rearrangements that affect TRPS1 expression. No direct mechanistic connection between alpha-1 adrenergic blockade and this genetic basis is evident. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the same list (hypertrichosis in general, isolated genetic hair shaft abnormality, and several developmental malformation syndromes) show the same pattern: very high scores (0.9992 to 0.9995) with no supporting studies. For general hypertrichosis, the therapeutic goal (reducing versus promoting hair growth) would also need to be defined.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 150842 | Nafodil 50 Tablet | Strip of 10 tablets | Valid |
| 151226 | Nafodil 75 Tablet | Strip of 10 tablets | Valid |
| 153639 | Naftomax 50 Tablet | Strip of 10 tablets | Valid |
| 157282 | Naftomax 25 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, naftopidil is recorded as oral tablets (Naftomax and Nafodil). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-naftopidil-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four registrations are valid single-ingredient oral tablets from Sun Pharmaceutical Industries Ltd (Naftomax) and Intas Pharmaceuticals Ltd (Nafodil). None has been cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-naftopidil-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interactions were found in the data compiled for this report, and no knowledge-graph contraindications were recorded.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no clinical trials, no literature, and no plausible mechanistic link between alpha-1 adrenergic blockade and the genetic cause of Ambras syndrome. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Detailed mechanism of action data for naftopidil (e.g., from DrugBank)
- Package insert warnings and contraindications from the India regulator, which are needed before any safety screening
- A defined biological hypothesis connecting alpha-1D adrenergic signalling to TRPS1-related or hair-follicle pathways
- Preclinical or case-level evidence supporting any effect on hair growth
- A clear therapeutic goal for hypertrichosis (reducing versus promoting hair growth)
- Assessment of route compatibility, since only oral tablets are currently available

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL142635 (naftopidil): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL142635) |
| 2026-12-01 | "All four registrations are valid single-ingredient oral tablets from Sun Pharmaceutical In" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

