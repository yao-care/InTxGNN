---
layout: default
title: Mosapride
parent: Model Prediction Only (L5)
nav_order: 570
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Mosapride: predicted new indication Insomnia (evidence level L5). Approved use: Not stated in the licence records. Pharmacology data describe use for…"
monitor_inn: "Mosapride"
drugbank_id: DB11675
predicted_indications: ["insomnia (disease)"]
---

# Mosapride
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

## Mosapride: From Gastrointestinal Motility Disorders to Insomnia
{: .text-alpha }

## One-Sentence Summary

Mosapride is a 5-HT4 receptor agonist that speeds up gastric emptying and is used for gastrointestinal disorders in the countries where it is approved.
The TxGNN model predicts it may be effective for **insomnia**, but **no clinical trials and no publications** currently support this direction.
This is a model-only prediction at this stage.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence records. Pharmacology data describe use for gastrointestinal disorders (accelerating gastric emptying). |
| Predicted New Indication | Insomnia |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the compiled records. Based on known pharmacology, mosapride is a selective 5-HT4 receptor agonist that promotes gastrointestinal motility. Its active metabolite also has some 5-HT3 antagonist activity.

No direct pathway from this mechanism to sleep regulation has been established in the data compiled for this report. A speculative link could involve the gut-brain axis or serotonergic modulation of sleep-wake circuits, but nothing here supports it.

The very high score (0.9987) reflects the model's output only. It should be treated as a hypothesis to test, not as evidence of efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved indication text.

<!-- review:begin in-lic-20261124c-mosapride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Mosapride has 20 valid single-ingredient registrations in India, and none are cancelled." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-mosapride-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 114773 | Jasopride 10mg Tablet | Strip of 10 tablets | Valid |
| 116482 | Kinetix 5mg Tablet | Strip of 10 tablets | Valid |
| 133728 | Moza 5 Tablet | Strip of 10 tablets | Valid |
| 134053 | Moza MPS Chewable Tablet | Strip of 10 Chewable Tablets | Valid |
| 134398 | Mosiba Kid Tablet | Strip of 10 tablets | Valid |
| 141041 | Mosapid 5mg Tablet | Strip of 10 tablets | Valid |
| 141084 | M Pride Mps 10mg/125mg Tablet | Strip of 10 tablets | Valid |
| 141598 | Mopid 5mg Tablet | Strip of 10 tablets | Valid |
| 142574 | Mosid Mps 5mg/125mg Tablet | Strip of 10 tablets | Valid |
| 143054 | Moza 2.5mg Tablet | Strip of 10 tablets | Valid |
| 144319 | Mosap 2.5mg Tablet | Strip of 10 tablets | Valid |
| 145208 | Mosacon 2.5mg Tablet | Strip of 10 tablets | Valid |
| 145288 | Movaride 2.5mg Tablet | Strip of 10 tablets | Valid |
| 145610 | Moten Instab 2.5mg Tablet | Strip of 10 tablets | Valid |
| 145872 | Muzic 5mg Tablet | Strip of 10 tablets | Valid |
| 146225 | Mozax 2.5mg Tablet | Strip of 10 tablets | Valid |
| 146641 | Mozasef 2.5mg Tablet | Strip of 10 tablets | Valid |
| 187751 | Remo 5mg Tablet | Strip of 10 tablets | Valid |
| 188531 | Regmotil M 5mg Tablet | Strip of 10 tablets | Valid |
| 189007 | Regmotil Mps 5 mg/125 mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral. Most are tablets, and one product (Moza MPS Chewable Tablet) is a chewable tablet.

## Safety Considerations

Please refer to the package insert for safety information.

The only interaction record is a pharmacology entry for the drug's own target, the 5-HT4 receptor. It is not a drug-drug interaction and has no bearing on this indication.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no clinical trials or publications, no established mechanistic link to sleep, and the safety label data are missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator or manufacturers. This is a blocking gap for safety screening.
- Detailed mechanism of action data for mosapride.
- A literature and trial search, plus preclinical or mechanistic work, on serotonergic or gut-brain links to sleep.
- A comparison of mosapride's pharmacology with that of existing insomnia treatments.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

