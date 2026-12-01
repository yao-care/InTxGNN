---
layout: default
title: Cetilistat
parent: Model Prediction Only (L5)
nav_order: 165
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Cetilistat"
predicted_indications: ["hypervitaminosis", "proximal 16p11.2 microdeletion syndrome", "obsolete hypertelorism (disease)", "frontorhiny"]
description: "Cetilistat: predicted new indication Hypervitaminosis (evidence level L5). In India: 3 listed products (3 not discontinued)"
---

# Cetilistat
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Cetilistat: Hypervitaminosis
{: .text-alpha }

## One-Sentence Summary

Cetilistat is a gastrointestinal lipase inhibitor originally used to treat obesity, including monogenic obesity.
The TxGNN model predicts it may be effective for **Hypervitaminosis**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypervitaminosis |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the data compiled for this report. Based on known information, cetilistat is a gastrointestinal (pancreatic) lipase inhibitor that reduces the absorption of dietary fat. Its efficacy in obesity is the basis of its original use, and it is approved in Japan for obesity and related disorders, including type 2 diabetes.

The link to hypervitaminosis is theoretical. Fat-soluble vitamins (A, D, E, K) are absorbed together with dietary fat, so blocking fat absorption could lower their uptake. However, reduced vitamin absorption is a recognised adverse effect of this drug class, not an established therapeutic strategy. The high TxGNN score (0.9998) is a computational prediction only and is not backed by any trial or publication.

Other predictions from the model are weaker still:
- **Proximal 16p11.2 microdeletion syndrome** (0.9997): this is a genetic cause of severe early-onset obesity, so there is an indirect link to the original indication. Any benefit would be limited to weight effects and would not address the neurodevelopmental features.
- **Hypertelorism (obsolete term)** and **frontorhiny**: these are craniofacial malformations with no plausible pharmacological link to lipase inhibition. They are likely TxGNN model (deep learning) artifacts.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26877 | Belishape 120mg Tablet | Strip of 10 tablets | Valid |
| 39467 | Cetislim Tablet | Strip of 10 tablets | Valid |
| 115837 | Kilfat Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, cetilistat is recorded as oral tablets (Belishape, Cetislim and Kilfat). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-cetilistat-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three registrations are valid single-ingredient oral products (Akumentis Healthcare Ltd for Cetislim and Kilfat; Oldmed Healthcare Pvt Ltd for Belishape)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-cetilistat-1 -->

## Safety Considerations

- **Drug Interactions**: The only interaction recorded is pharmacological. Cetilistat targets human pancreatic lipase (gene *PNLIP*), which is its intended mechanism rather than a drug-drug interaction. No interaction severity level is available.

Please refer to the package insert for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN score, with no clinical trials or literature (Evidence Level L5). The proposed mechanism is also an adverse effect of lipase inhibitors rather than a recognised treatment approach for hypervitaminosis.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-marketed products, which are required before any safety screening
- Detailed mechanism of action data
- Preclinical or observational data on whether lipase inhibition meaningfully lowers fat-soluble vitamin levels in hypervitaminosis
- Evidence of a clinical benefit that would outweigh the risk of vitamin deficiency from reduced absorption
- A reassessment of whether the 16p11.2 microdeletion prediction merits follow-up as an obesity-related indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All three registrations are valid single-ingredient oral products (Akumentis Healthcare Lt" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

