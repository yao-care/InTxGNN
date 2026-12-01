---
layout: default
title: Baricitinib
parent: Model Prediction Only (L5)
nav_order: 91
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Baricitinib: predicted new indication Colobomatous microphthalmia-rhizomelic dysplasia syndrome (evidence level L5). Approved use: Rheumatoid arthritis"
monitor_inn: "Baricitinib"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
---

# Baricitinib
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

## Baricitinib: From Rheumatoid Arthritis to Colobomatous Microphthalmia-Rhizomelic Dysplasia Syndrome
{: .text-alpha }

## One-Sentence Summary

Baricitinib is a drug originally used to treat rheumatoid arthritis.
The TxGNN model predicts it may be effective for **colobomatous microphthalmia-rhizomelic dysplasia syndrome**, an extremely rare developmental disorder.
This prediction is supported by **0 clinical trials** and **0 publications**, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Rheumatoid arthritis |
| Predicted New Indication | Colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (10 of 10) – CDSCO approval status is not included in this data |
| Number of Listed Products | 10 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for baricitinib: "Baricitinib is a Janus kinase (JAK) inhibitor. JAKs are intracellular enzymes which transmit signals arising from cytokine or growth factor-receptor interactions on the cellular membrane to influence cellular processes of hematopoiesis and immune cell function." ([DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf), label version 2026-10-09; accessed 2026-11-19.) Baricitinib is generally known as a JAK1/JAK2 inhibitor, and its efficacy in rheumatoid arthritis is established. However, this general knowledge is not documented in the compiled data.

No mechanistic link to the predicted disease can be established. Colobomatous microphthalmia-rhizomelic dysplasia syndrome is an extremely rare developmental condition, and the compiled data show no involvement of JAK-STAT signalling. The high score (0.9994) is a computational TxGNN model (deep learning) prediction. It may reflect network proximity artifacts rather than true biological plausibility.

A second prediction, brachydactyly-syndactyly syndrome (score 0.9994), has the same limitations. It is a congenital limb malformation with no supporting trials or literature. A structural developmental disorder is also unlikely to respond to an immunomodulatory drug after birth.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25844 | Barinat 4 Tablet | Bottle of 14 tablets | Valid |
| 26100 | Barikind 4 Tablet | Bottle of 10 tablets | Valid |
| 26170 | Barikind 4 Tablet | Bottle of 14 tablets | Valid |
| 26278 | Barijak Tablet | Bottle of 14 tablets | Valid |
| 26323 | Barilup 4mg Tablet | Bottle of 14 tablets | Valid |
| 26820 | Baricax 4mg Tablet | Bottle of 14 tablets | Valid |
| 26846 | Barinat 1 Tablet | Bottle of 14 tablets | Valid |
| 27513 | Barilup 2mg Tablet | Bottle of 14 tablets | Valid |
| 161925 | Olumiant 4mg Tablet | Strip of 7 tablets | Valid |
| 163438 | Olumiant 2mg Tablet | Strip of 7 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, baricitinib is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-baricitinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 10 valid single-ingredient registrations in total, all oral tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-baricitinib-1 -->

## Safety Considerations

- **Drug Interactions**: 321 interactions were recorded. Major-level interactions include:
  - Corticosteroids: hydrocortisone, triamcinolone (including ophthalmic), betamethasone, budesonide, dexamethasone, prednisolone, prednisone
  - Deferiprone
  - Radiopharmaceuticals: ibritumomab tiuxetan, iobenguane (I-131), tositumomab (I-131)
- Moderate-level interactions include morphine (including liposomal), opium, acetylsalicylic acid and nitisinone.
- Minor-level interactions include zinc salts (acetate, gluconate, sulfate).

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trial or literature support (Evidence Level L5). No biological link between baricitinib and this ultra-rare developmental syndrome can be established from the available data. The high model score alone is not sufficient to justify moving forward.

**To proceed, the following is needed:**
- Detailed mechanism of action data and a plausible pathway link to the predicted disease
- Package insert warnings and contraindications from the India market, which are required for safety screening
- Any preclinical or clinical evidence connecting JAK inhibition to this syndrome
- Assessment of route compatibility and similarity to the original indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Olumiant (baricitinib) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=866e9f35-9035-4581-a4b1-75a621ab55cf) |
| 2026-12-01 | "There are 10 valid single-ingredient registrations in total, all oral tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

