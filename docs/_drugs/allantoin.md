---
layout: default
title: Allantoin
parent: Model Prediction Only (L5)
nav_order: 35
evidence_level: L5
indication_count: 8
monitor_inn: "Allantoin"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "acne keloid", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis", "hydroa vacciniforme, familial", "exanthem (disease)"]
last_modified_at: 2026-11-24
description: "Allantoin: predicted new indication Severe nonproliferative diabetic retinopathy (evidence level L5). In India: 11 listed products (11 not discontinued)"
---

# Allantoin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Allantoin: Topical keratolytic and wound-healing agent → severe nonproliferative diabetic retinopathy
{: .text-alpha }

## One-Sentence Summary

Allantoin is a topical skin-care agent with keratolytic, soothing and wound-healing properties, marketed in India in gel, cream and dusting powder products.
The TxGNN model predicts it may be relevant to **severe nonproliferative diabetic retinopathy**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Severe nonproliferative diabetic retinopathy |
| TxGNN Prediction Score | 0.9956 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (11 of 11) – CDSCO approval status is not included in this data |
| Number of Listed Products | 11 (valid: 11) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism of action data for allantoin is not available. Allantoin is known as a topical keratolytic, wound-healing and anti-irritant ingredient, and all of its Indian products are applied to the skin.

No plausible link between allantoin and retinal microvascular disease is documented in the data compiled for this report. Diabetic retinopathy is a vascular complication of diabetes affecting the retina, and topical dermatologic use does not suggest ocular or systemic exposure relevant to the retina. The score of 0.9956 is a model-based output only and is not backed by any trial or literature evidence, so the prediction should be viewed as a hypothesis, not a supported finding.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 34860 | Candid Gold Dusting Powder | Bottle of 100 gm Dusting Powder | Valid |
| 34935 | Clinvan Gel | Tube of 15 gm Gel | Valid |
| 37128 | Clindi AA Gel | Tube of 20 gm Gel | Valid |
| 58547 | D Acne Plus Gel | Tube of 15 gm Gel | Valid |
| 84965 | F Next Dusting Powder | Box of 75 gm Dusting Powder | Valid |
| 95593 | Glintra Gel | Tube of 30 gm Gel | Valid |
| 151319 | Nax Gel | Tube of 20 gm Gel | Valid |
| 161708 | Osil Cream | Tube of 30 gm Rectal Cream | Valid |
| 174331 | Paknet-C Gel | Tube of 15 gm Gel | Valid |
| 200009 | Sebumclear N Gel | Tube of 30 gm Gel | Valid |
| 218715 | Trioclin Gel | Tube of 15 gm Gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-allantoin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eleven valid single-ingredient registrations are on record; the five main ones are listed above." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-allantoin-1 -->

<!-- review:begin in-lf-20261225-allantoin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Allantoin the data hold 11 product entries; entries not marked as discontinued: 11; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 15 gm Gel | 4 |
| Pack and dosage form | tube of 30 gm Gel | 2 |
| Pack and dosage form | tube of 20 gm Gel | 2 |
| Pack and dosage form | box of 75 gm Dusting Powder | 1 |
| Pack and dosage form | bottle of 100 gm Dusting Powder | 1 |
| Pack and dosage form | tube of 30 gm Rectal Cream | 1 |
| Strength (first ingredient only, as recorded) | Allantoin (0.5% w/w) | 8 |
| Strength (first ingredient only, as recorded) | Allantoin (0.2% w/w) | 2 |
| Strength (first ingredient only, as recorded) | Allantoin (0.1% w/w) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 11 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-allantoin-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting clinical trials or publications, and no mechanistic rationale links a topical skin agent to retinal disease. Evidence remains at the model-prediction level (L5).

**To proceed, the following is needed:**
- Mechanism of action data for allantoin and any plausible biological link to retinal microvascular pathology
- Preclinical or published studies directly examining allantoin in diabetic retinopathy
- Assessment of whether any ocular or systemic route of delivery is feasible, since current products are topical
- Package insert warnings and contraindications from Indian regulatory sources

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 11 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

