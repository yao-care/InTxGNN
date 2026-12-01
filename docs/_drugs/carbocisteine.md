---
layout: default
title: Carbocisteine
parent: Model Prediction Only (L5)
nav_order: 146
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Carbocisteine: predicted new indication Gout (evidence level L5). Approved use: Not stated in the licence records compiled for this report"
monitor_inn: "Carbocisteine"
predicted_indications: ["gout"]
---

# Carbocisteine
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

## Carbocisteine: From Mucolytic Therapy to Gout
{: .text-alpha }

## One-Sentence Summary

Carbocisteine is a mucolytic agent (a cysteine derivative) marketed in India as Mucodyne capsules and syrup. The TxGNN model predicts it may be effective for **gout**, but there are currently **no registered clinical trials and no publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence records compiled for this report |
| Predicted New Indication | Gout |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available, and no original indication is recorded in the data compiled for this report. Carbocisteine is generally known as a mucolytic, and it has reported antioxidant and anti-inflammatory properties.

Those properties could plausibly relate to the inflammatory side of gout, for example by reducing oxidative stress or neutrophil-driven inflammation. This is speculative. Nothing in the compiled data confirms a mechanistic link between carbocisteine and gout.

The very high TxGNN score (0.9967) is a model-derived prediction only. It is not clinical or mechanistic evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 135708 | Mucodyne 250mg Syrup | Bottle of 100 ml Syrup | Valid |
| 137159 | Mucodyne 250mg Capsule | Strip of 10 capsules | Valid |
| 146086 | Mucodyne 150mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, carbocisteine is recorded as Mucodyne syrup and capsules. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-carbocisteine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are valid single-ingredient products from Elder Pharmaceuticals Ltd." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-carbocisteine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signal**: The TxGNN knowledge graph (PrimeKG) links carbocisteine to **active peptic ulcer disease** as a contraindication. This comes from graph relationships, not from package insert text.
- **Drug interactions**: No interaction records were found.

Please refer to the package insert for other safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score (Evidence Level L5). There are no clinical trials, no literature and no confirmed mechanism linking carbocisteine to gout. The approved indications and package insert safety information are also missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory source (blocking gap)
- Approved indication text for the Mucodyne licences
- Mechanism of action data for carbocisteine, from DrugBank or other sources
- A literature and trial search on carbocisteine's antioxidant and anti-inflammatory effects in urate-crystal or gouty inflammation models
- Assessment of the peptic ulcer contraindication signal, since gout patients often use NSAIDs that carry gastrointestinal risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All three licences are valid single-ingredient products from Elder Pharmaceuticals Ltd." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

