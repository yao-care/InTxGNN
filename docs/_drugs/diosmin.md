---
layout: default
title: Diosmin
parent: Model Prediction Only (L5)
nav_order: 274
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Diosmin: predicted new indication Amenorrhea (evidence level L5). Approved use: Not stated on the India licences (indication text is blank)"
monitor_inn: "Diosmin"
predicted_indications: ["amenorrhea (disease)"]
---

# Diosmin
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

## Diosmin: From Venous Disease to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Diosmin is a flavonoid venoactive agent, widely marketed in India for venous conditions. The TxGNN model predicts it may be effective for **amenorrhea**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction. It is a purely computational signal.

<!-- review:begin in-lic-20261124b-diosmin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Diosmin is a flavonoid venoactive agent, widely marketed in India as a single-ingredient product for venous conditions." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-diosmin-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated on the India licences (indication text is blank) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9942 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (17 of 17) – CDSCO approval status is not included in this data |
| Number of Listed Products | 17 (valid: 17) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of diosmin as: Unknown ([ChEMBL CHEMBL231884 (diosmin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL231884), CC BY-SA 3.0; accessed 2026-11-19.) Based on general knowledge, diosmin is a flavonoid venoactive agent used for chronic venous insufficiency and haemorrhoids. Its proposed effects are on venous tone, capillary permeability, lymphatic drainage and inflammation. These details are background knowledge and are not drawn from the data compiled for this report.

No plausible link has been identified between these actions and the hypothalamic-pituitary-ovarian axis, endometrial function, or other drivers of amenorrhea. The India licences list no approved indication text, which further limits inference. Any connection would be speculative, for example through indirect vascular or anti-inflammatory effects. The very high TxGNN score (0.9942) should therefore be read as a model output, not as biological or clinical confirmation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved-indication text is blank on all of them.

<!-- review:begin in-lic-20261106-diosmin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Diosmin has 17 valid single-ingredient registrations in India and no cancelled ones." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-diosmin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 133 | Aldosmin 500mg Tablet | Strip of 10 tablets | Valid |
| 165 | Aldosmin 1000mg Tablet | Strip of 10 tablets | Valid |
| 58244 | Daflon 500 MG Tablet | Strip of 10 tablets | Valid |
| 58279 | Daflon 1000mg Tablet | Strip of 10 tablets | Valid |
| 58420 | Dezoflav Tablet | Strip of 10 tablets | Valid |
| 58950 | Dosmin 300mg Tablet | Strip of 10 tablets | Valid |
| 104457 | Hesdin Tablet | Strip of 15 tablets | Valid |
| 186611 | Ruflet Tablet | Strip of 10 tablets | Valid |
| 189107 | Ruflet 1000 Tablet | Strip of 10 tablets | Valid |
| 200303 | Samflav 900mg/100mg Tablet | Strip of 10 tablets | Valid |
| 230756 | Ubicar Cream | Tube of 30 gm Cream | Valid |
| 233251 | Venusmin 300 Tablet | Strip of 10 tablets | Valid |
| 233320 | Venusmin 900 Tablet | Strip of 10 tablets | Valid |
| 233396 | Venusmin 450 Tablet | Strip of 10 tablets | Valid |
| 233559 | Venusmin 150 Tablet | Strip of 10 tablets | Valid |
| 233727 | Venostor 500 Tablet | Strip of 10 tablets | Valid |
| 233960 | Veinmax Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

Most products are oral tablets. One topical cream (Ubicar Cream) is also registered.

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials, no literature and no plausible mechanistic link to amenorrhea. Evidence is at the lowest level (L5).

**To proceed, the following is needed:**
- Mechanism of action data (for example from DrugBank) to assess any biological link
- Package insert warnings and contraindications from the India licences, to allow safety screening
- A literature and trial search specifically on diosmin or flavonoids and menstrual or ovarian function
- A clear clinical rationale for amenorrhea, including the type (primary or secondary) and cause, before any further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL231884 (diosmin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL231884) |
| 2026-11-24 | Removed: "single-ingredient" | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

