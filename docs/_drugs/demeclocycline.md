---
layout: default
title: Demeclocycline
parent: Model Prediction Only (L5)
nav_order: 241
evidence_level: L5
indication_count: 3
monitor_inn: "Demeclocycline"
predicted_indications: ["chronic ethmoidal sinusitis", "chronic rhinosinusitis", "paranasal sinus neoplasm (disease)"]
last_modified_at: 2026-11-24
description: "Demeclocycline: predicted new indication chronic ethmoidal sinusitis (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Demeclocycline
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Demeclocycline: Tetracycline-class antibiotic → chronic ethmoidal sinusitis
{: .text-alpha }

## One-Sentence Summary

Demeclocycline is a tetracycline-class antibiotic.
The TxGNN model predicts it may be effective for **chronic ethmoidal sinusitis**, with a score of 0.9914.
**No clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | chronic ethmoidal sinusitis |
| TxGNN Prediction Score | 0.9914 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology and Microbiology sections of the US FDA-approved prescribing information for demeclocycline: "The tetracyclines are primarily bacteriostatic and are thought to exert their antimicrobial effect by the inhibition of protein synthesis. The tetracyclines, including demeclocycline have a similar antimicrobial spectrum of activity against a wide range of gram-negative and gram-positive organisms." ([DailyMed: Demeclocycline Hydrochloride (demeclocycline) prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=539add06-e0a0-401a-b4f6-20776084aa9c), label version 2026-04-02; accessed 2026-11-19.) Based on general knowledge, demeclocycline belongs to the tetracycline class of antibiotics, which act against a broad range of bacteria. Members of this class are also reported to have anti-inflammatory and matrix metalloproteinase-inhibiting properties.

Chronic ethmoidal sinusitis is a long-standing inflammation of the ethmoid sinuses, often with bacterial involvement. In theory, antibacterial and immunomodulatory activity could be relevant to this condition. A closely related condition, chronic rhinosinusitis, is also among the model's predictions.

These links are plausible but are not supported by any trial or publication in the compiled data. The score of 0.9914 is a computational output, not clinical evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 122118 | Ledermycin 300mg Tablet | Strip of 10 tablets | Valid |
| 124393 | Ledermycin 150mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, demeclocycline is recorded as oral tablets (Ledermycin). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-demeclocycline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both products are single-ingredient oral tablets from Pfizer Ltd, and both licences are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-demeclocycline-1 -->

---

## Safety Considerations

- **Drug Interactions**: 154 interactions were identified. The listed examples include:
  - **Major**: Vitamin A.
  - **Moderate**: Amoxicillin, balsalazide, calcium salts (phosphate, acetate), magnesium salts (oxide, sulfate, chloride), zinc salts (sulfate, acetate), potassium citrate, and several insulin products (aspart, degludec, detemir, glargine, glulisine, human).
  - **Minor**: Mannitol.

For warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a model score, with no clinical trials or publications on chronic ethmoidal sinusitis. Package-insert safety data and mechanism of action data are also missing, so a further decision is premature.

**To proceed, the following is needed:**
- A literature and trial search directly on demeclocycline in chronic ethmoidal sinusitis and chronic rhinosinusitis
- Mechanism of action data for demeclocycline
- Package insert warnings and contraindications for the Indian products
- A review of interaction risks, especially with polyvalent cations (calcium, magnesium, zinc), vitamin A and insulin

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data for demeclocycline is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Demeclocycline Hydrochloride (demeclocycline) prescribing information, Amneal Pharmaceuticals of New York LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=539add06-e0a0-401a-b4f6-20776084aa9c) |
| 2026-12-01 | "Both products are single-ingredient oral tablets from Pfizer Ltd, and both licences are cu" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

