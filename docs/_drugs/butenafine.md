---
layout: default
title: Butenafine
parent: Model Prediction Only (L5)
nav_order: 126
evidence_level: L5
indication_count: 2
monitor_inn: "Butenafine"
predicted_indications: ["endothrix infectious disease", "ectothrix infectious disease"]
last_modified_at: 2026-11-24
description: "Butenafine: predicted new indication endothrix infectious disease (evidence level L5). In India: 4 listed products (4 not discontinued)"
---

# Butenafine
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

## Butenafine: Squalene epoxidase inhibitor (topical antifungal) → endothrix infectious disease
{: .text-alpha }

## One-Sentence Summary

Butenafine is a topical antifungal cream. The TxGNN model predicts it may be useful for **endothrix infectious disease**, a dermatophyte infection in which the fungus invades the hair shaft. There are currently **0 clinical trials** and **0 publications** supporting this direction, so the support is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | endothrix infectious disease |
| TxGNN Prediction Score | 0.9902 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of butenafine as: Squalene monooxygenase inhibitor ([ChEMBL CHEMBL1200397 (butenafine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200397), CC BY-SA 3.0; accessed 2026-12-01.) Butenafine belongs to the benzylamine class of antifungals, which are generally understood to inhibit squalene epoxidase, an enzyme in fungal ergosterol synthesis. This class description comes from general pharmacological knowledge, not from the compiled data.

Endothrix infections occur when dermatophytes such as *Trichophyton tonsurans* invade the inside of the hair shaft. These organisms are plausibly susceptible to squalene epoxidase inhibition in vitro, so a mechanistic link is reasonable.

There is an important limitation. Topical butenafine penetrates the hair follicle and hair shaft poorly, and endothrix tinea capitis conventionally requires systemic therapy. The cream formulations marketed in India therefore may not reach the site of infection. The prediction currently rests on the model score alone.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 28571 | Butenaskin Cream | Tube of 15 gm Cream | Valid |
| 77405 | Exebute Cream | Tube of 15 gm Cream | Valid |
| 116998 | Kutica Cream | Tube of 15 gm Cream | Valid |
| 221459 | Tenafin Cream | Tube of 10 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, butenafine is recorded as topical creams. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-butenafine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four licences are single-ingredient topical creams and are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-butenafine-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials or publications address endothrix infection, so the evidence level is L5 (model prediction only). Poor penetration of topical butenafine into the hair shaft further limits the plausibility of benefit as a cream.

**To proceed, the following is needed:**
- Clinical or in vitro data on butenafine against endothrix dermatophytes, and on hair follicle and hair shaft penetration
- Package insert warnings and contraindications from the India regulator
- Mechanism of action data confirmed from DrugBank
- Assessment of whether a route or formulation other than topical cream would be needed to reach the infection site

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All four licences are single-ingredient topical creams and are currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200397 (butenafine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200397) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

