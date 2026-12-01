---
layout: default
title: Evogliptin
parent: Model Prediction Only (L5)
nav_order: 334
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Evogliptin: predicted new indication Opsismodysplasia (evidence level L5). Approved use: Type 2 diabetes mellitus"
monitor_inn: "Evogliptin"
predicted_indications: ["opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "drug-induced localized lipodystrophy"]
---

# Evogliptin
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

## Evogliptin: From Type 2 Diabetes Mellitus to Opsismodysplasia
{: .text-alpha }

## One-Sentence Summary

Evogliptin is a DPP-4 inhibitor originally used to treat type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **Opsismodysplasia**, a rare skeletal dysplasia.
However, there are currently **0 clinical trials** and **0 publications** supporting this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus |
| Predicted New Indication | Opsismodysplasia |
| TxGNN Prediction Score | 0.9935 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of evogliptin as: Dipeptidyl peptidase IV inhibitor ([ChEMBL CHEMBL1779710 (evogliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1779710), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, evogliptin belongs to the DPP-4 inhibitor class. These drugs slow the breakdown of incretin hormones, which helps control blood sugar in type 2 diabetes.

Opsismodysplasia is a rare skeletal disorder caused by loss-of-function mutations in INPPL1 (SHIP2). These mutations affect PI3K/AKT signaling and bone formation (endochondral ossification). No established link connects DPP-4 inhibition to SHIP2 or to skeletal development pathways, so the mechanistic basis for this prediction is weak.

The very high TxGNN score (0.9935) should be read as a model-derived association only. No trials, literature, or preclinical data back it up. Other top-ranked predictions (thiamine-responsive dysfunction syndrome, focal stiff limb syndrome, classic stiff person syndrome, drug-induced localized lipodystrophy) share the same limitation. The stiff-person spectrum conditions have a speculative immune-modulation rationale through DPP-4/CD26 on T cells, but this is hypothesis-level only.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 233304 | Valera Tablet | Strip of 15 tablets | Valid |
| 233332 | Valera M 500 Tablet SR | Strip of 15 tablet sr | Valid |
| 233532 | Valera M 1000 Tablet SR | Strip of 15 tablet sr | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, evogliptin is recorded as oral tablets (Valera). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-evogliptin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three authorizations are valid single-ingredient registrations held by Alkem Laboratories Ltd, in oral form." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-evogliptin-1 -->

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score, with no clinical trials or publications and no plausible mechanistic link between DPP-4 inhibition and opsismodysplasia. Evidence level is L5.

**To proceed, the following is needed:**
- Detailed mechanism of action data (MOA) for evogliptin
- Package insert safety information (warnings and contraindications) from the India regulatory source
- Preclinical or mechanistic studies exploring any connection between DPP-4 and INPPL1/SHIP2 or PI3K/AKT signaling in skeletal development
- Reassessment of other predicted indications, which have the same evidence gap

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1779710 (evogliptin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1779710) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

