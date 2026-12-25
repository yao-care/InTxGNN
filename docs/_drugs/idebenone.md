---
layout: default
title: Idebenone
parent: Model Prediction Only (L5)
nav_order: 420
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Idebenone: predicted new indication Hepatic porphyria (evidence level L5). Approved use: Leber hereditary optic neuropathy"
monitor_inn: "Idebenone"
predicted_indications: ["hepatic porphyria", "hepatopulmonary syndrome", "hepatoportal sclerosis", "early-onset familial noncirrhotic portal hypertension", "primitive portal vein thrombosis", "idiopathic copper-associated cirrhosis", "immune-mediated necrotizing myopathy", "osteogenesis imperfecta-retinopathy-seizures-intellectual disability syndrome", "antisynthetase syndrome", "focal myositis"]
---

# Idebenone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Idebenone: From Leber Hereditary Optic Neuropathy to Hepatic Porphyria
{: .text-alpha }

## One-Sentence Summary

Idebenone was originally used for Leber hereditary optic neuropathy.
The TxGNN model predicts it may be effective for **hepatic porphyria**,
but **no clinical trials and no publications** currently support this direction, so it is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Leber hereditary optic neuropathy (the Indian licence records contain no approved indication text) |
| Predicted New Indication | Hepatic porphyria |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of idebenone as: Antioxidant and mitochondrial electron carrier ([ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, idebenone is a short-chain benzoquinone that acts as an electron carrier in the mitochondrial respiratory chain and as an antioxidant. Its use in Leber hereditary optic neuropathy, a mitochondrial disease, is the basis of its original indication.

A speculative link to hepatic porphyria is that antioxidant activity might reduce oxidative stress in hepatocytes. However, no data support a role for idebenone in heme biosynthesis defects, so this rationale cannot be verified.

The other top predictions are scored identically (0.9992 for several hepatic vascular and liver disorders). The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, rather than a disease-specific mechanism. Other predicted indications include hepatopulmonary syndrome, primitive portal vein thrombosis, hepatoportal sclerosis, idiopathic copper-associated cirrhosis, and several inflammatory myopathies. All of them also lack supporting evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 28067 | Benovat 45mg Tablet | Strip of 10 tablets | Valid |
| 49528 | Cebrol 45mg Tablet | Strip of 10 tablets | Valid |
| 108004 | IDEBEST 45MG TABLET | Strip of 10 tablets | Valid |
| 108328 | Ideben Tablet | Strip of 10 tablets | Valid |
| 108716 | ID-45 Tablet | Strip of 10 tablets | Valid |
| 150824 | Norwayz Tablet | Strip of 10 tablets | Valid |
| 205615 | Setaxone 45mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, idebenone is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-idebenone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Seven valid single-ingredient oral registrations exist in total." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-idebenone-1 -->

<!-- review:begin in-lf-20261225-idebenone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Idebenone the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 7 |
| Strength (first ingredient only, as recorded) | Idebenone (45mg) | 7 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-idebenone-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials or publications for hepatic porphyria. The proposed mechanism is speculative, and safety data are unavailable.

**To proceed, the following is needed:**
- Detailed mechanism of action data (MOA)
- Package insert warnings and contraindications for the Indian-marketed products
- Preclinical or mechanistic studies linking idebenone to heme biosynthesis or hepatic porphyria
- A literature and trial search specific to hepatic porphyria and the other top-ranked predictions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL252556 (idebenone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL252556) |
| 2026-12-01 | "Seven valid single-ingredient oral registrations exist in total." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

