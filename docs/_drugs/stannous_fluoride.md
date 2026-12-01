---
layout: default
title: Stannous Fluoride
parent: Model Prediction Only (L5)
nav_order: 788
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Stannous Fluoride: predicted new indication Meningococcal infection (evidence level L5). Approved use: No approved indication text is listed in the registration record"
monitor_inn: "Stannous fluoride"
predicted_indications: ["meningococcal infection"]
---

# Stannous Fluoride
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

## Stannous Fluoride: From Topical Oral Care to Meningococcal Infection
{: .text-alpha }

## One-Sentence Summary

Stannous fluoride is a topical oral-care ingredient, listed in the Indian Medicine Dataset in a toothpaste.
The TxGNN model predicts it may be effective for **meningococcal infection**, but the prediction rests on the model score alone, with **0 clinical trials** and **0 publications** supporting it.

<!-- review:begin in-lic-20261201s-stannous_fluoride-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Stannous fluoride is a topical oral-care ingredient, marketed in India in a toothpaste." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-stannous_fluoride-2 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | No approved indication text is listed in the registration record |
| Predicted New Indication | Meningococcal infection |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Stannous fluoride is a topical oral-care agent with known antibacterial and antiplaque activity against oral bacteria, and it is listed in the Indian Medicine Dataset as a toothpaste. No original indication is listed in the data compiled for this report.

<!-- review:begin in-lic-20261201s-stannous_fluoride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Stannous fluoride is a topical oral-care agent with known antibacterial and antiplaque activity against oral bacteria, and it is marketed in India as a toothpaste." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-stannous_fluoride-1 -->

Meningococcal infection is caused by *Neisseria meningitidis*, which produces invasive systemic disease. No data show that the drug's antibacterial activity against oral bacteria extends to this organism. The drug is not used systemically, so any link would be speculative. The high prediction score may reflect TxGNN model (deep learning) artifacts rather than a real pharmacological relationship, and the connection cannot be verified from the available data.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 200543 | Sentim-SF Toothpaste | Tube of 50 gm Toothpaste | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Disease-level contraindication signal (knowledge graph, not label text)**: dental fluorosis.

Please refer to the package insert for other safety information, including warnings, contraindications, and drug interactions. No drug interaction records were found.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a high model score. There are no clinical trials or literature, no verifiable mechanism, and the product is a topical toothpaste with no systemic use. Package insert safety data are also missing.

**To proceed, the following is needed:**
- Mechanism of action data (for example from DrugBank) to test whether any plausible link to *Neisseria meningitidis* exists
- Package insert warnings and contraindications from the India regulatory source
- In vitro antibacterial data against *Neisseria meningitidis*
- Route compatibility assessment, since invasive meningococcal disease needs systemic exposure and the current product is topical
- Clarification of the original approved indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Stannous fluoride is a topical oral-care agent with known antibacterial and antiplaque act" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Stannous fluoride is a topical oral-care ingredient, marketed in India in a toothpaste." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

