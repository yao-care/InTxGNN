---
layout: default
title: Ademetionine
parent: Model Prediction Only (L5)
nav_order: 27
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Ademetionine: predicted new indication Acne (disease) (evidence level L5). Approved use: Not stated in the data compiled for this report"
monitor_inn: "Ademetionine"
drugbank_id: DB00118
predicted_indications: ["acne (disease)", "colonic neoplasm", "cecum villous adenoma", "lipoma of colon", "rectosigmoid junction neoplasm", "colonic lymphangioma", "cecum neuroendocrine tumor G1", "cecal disease", "benign neoplasm of cecum", "colon leiomyoma"]
---

# Ademetionine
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

## Ademetionine: From an Unspecified Original Indication to acne (disease)
{: .text-alpha }

## One-Sentence Summary

Ademetionine (S-adenosylmethionine, SAMe) is marketed in India as an oral tablet, but the data compiled for this report do not list an approved indication.
The TxGNN model predicts it may be effective for **acne**, with a very high score of **0.9990**.
However, there are currently **0 clinical trials** and **0 publications** supporting this prediction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the data compiled for this report |
| Predicted New Indication | Acne (disease) |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (14 of 14) – CDSCO approval status is not included in this data |
| Number of Listed Products | 14 (valid: 14) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available from the source database. Based on general pharmacological knowledge, ademetionine is a methyl donor involved in transmethylation, transsulfuration and polyamine synthesis, and it supports glutathione production.

A plausible but unvalidated link to acne runs through modulation of inflammation, oxidative stress and sebaceous lipid metabolism. The original indication could not be determined from the registration data, so the relationship between the original and new indications cannot be assessed.

The very high TxGNN score is a computational result only. No trials or publications were found to support it.

Other top-ranked predictions are mostly colonic conditions: colonic neoplasm (0.9937), cecum villous adenoma (0.9917), lipoma of colon (0.9917), rectosigmoid junction neoplasm (0.9917), colonic lymphangioma (0.9917), cecum neuroendocrine tumor G1 (0.9915), cecal disease (0.9914), benign neoplasm of cecum (0.9913) and colon leiomyoma (0.9913). These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related colonic diseases, not biological evidence. The one exception with a biologically plausible rationale is colonic neoplasm, where DNA and histone methylation are relevant to colorectal carcinogenesis. Even there, the direction of effect (protective or tumour-promoting) is uncertain.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 828 | Adefresh 400 Tablet | Strip of 10 tablets | Valid |
| 3638 | Admetral 400mg Tablet | Strip of 10 tablets | Valid |
| 103671 | Heptral 400mg Tablet | Strip of 10 tablets | Valid |
| 135272 | Myosam 200 Tablet | Strip of 10 tablets | Valid |
| 142338 | Metholor 200 Tablet | Strip of 10 tablets | Valid |
| 150324 | New Nusam 400 Tablet | Strip of 10 tablets | Valid |
| 150554 | New Adesam 200 Tablet | Strip of 10 tablets | Valid |
| 150657 | New Adesam 400 Tablet | Strip of 10 tablets | Valid |
| 150701 | New Nusam 200 Tablet | Strip of 10 tablets | Valid |
| 174321 | Poinmeth 400mg Tablet | Strip of 10 tablets | Valid |
| 200540 | S-Methiwave 200 Tablet | Strip of 10 tablets | Valid |
| 200560 | S-Methiwave 400 Tablet | Strip of 10 tablets | Valid |
| 202864 | Sheltral 400 Tablet | Strip of 10 tablets | Valid |
| 216212 | Triosam 400 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, ademetionine is recorded as oral tablets (200 mg and 400 mg strengths). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-ademetionine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 14 valid single-ingredient registrations in total, all oral tablets (200 mg and 400 mg strengths)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-ademetionine-1 -->

<!-- review:begin in-lf-20261225-ademetionine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ademetionine the data hold 14 product entries; entries not marked as discontinued: 14; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 14 |
| Strength (first ingredient only, as recorded) | Ademetionine (400mg) | 9 |
| Strength (first ingredient only, as recorded) | Ademetionine (200mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 14 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ademetionine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (model-derived, not from label text): hypertensive disorder, hypertension, diabetes mellitus, diabetic ketoacidosis, hyperlipidemia, familial hyperlipidemia.

Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for acne (and for every other ranked disease) is supported only by the TxGNN score, with no clinical trials or literature (Evidence Level L5). The original indication and mechanism data are also missing, and the package insert safety data are unavailable.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications for the Indian products (a blocking gap for safety screening)
- Mechanism of action data for ademetionine
- A literature and trial search for ademetionine/SAMe in acne, and in colonic neoplasia if that direction is pursued
- Review of the knowledge-graph contraindication signals (hypertension, diabetes, hyperlipidemia) against the target population
- Drug interaction data (none were found)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "There are 14 valid single-ingredient registrations in total, all oral tablets (200 mg and " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 14 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

