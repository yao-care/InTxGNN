---
layout: default
title: Calcium Acetate
parent: Model Prediction Only (L5)
nav_order: 133
evidence_level: L5
indication_count: 2
monitor_inn: "Calcium acetate"
predicted_indications: ["calcium-alkali syndrome", "primary bone dysplasia with defective bone mineralization"]
last_modified_at: 2026-12-01
description: "Calcium Acetate: predicted new indication calcium-alkali syndrome (evidence level L5). In India: 4 listed products (4 not discontinued)"
---

# Calcium Acetate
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

## Calcium acetate: calcium-containing phosphate binder → calcium-alkali syndrome
{: .text-alpha }

## One-Sentence Summary

Calcium acetate is a calcium-containing phosphate binder that lowers dietary phosphate absorption.
The TxGNN model predicts it may be relevant to **calcium-alkali syndrome**, but this is a model prediction only: **0 clinical trials** and **0 publications** support it in the data compiled for this report.
Because calcium acetate supplies calcium, it could plausibly contribute to this condition rather than treat it, so the prediction should be read as a possible safety signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | calcium-alkali syndrome |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for calcium acetate: "Calcium acetate, when taken with meals, combines with dietary phosphate to form an insoluble calcium phosphate complex, which is excreted in the feces, resulting in decreased serum phosphorus concentration." ([DailyMed: calcium acetate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2072d9f4-abb1-4699-bde5-6041dd79cad5), label version 2026-11-11; accessed 2026-12-01.) Based on general pharmacology, calcium acetate is a calcium salt that binds phosphate in the gut and is used to lower phosphate in kidney disease.

Calcium-alkali (milk-alkali) syndrome is caused by excess calcium intake, usually together with absorbable alkali. It leads to high blood calcium, metabolic alkalosis and acute kidney injury. Since calcium acetate delivers a calcium load, the biological link points toward causing or worsening the condition, not treating it.

The very high score likely reflects the model's closeness between related terms (calcium excess, phosphate metabolism, kidney calcification) rather than a true therapeutic relationship. No study in the data compiled for this report examines this disease directly, so the prediction has no experimental support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 87055 | Foswin Tablet | Strip of 10 tablets | Valid |
| 175196 | Phosnier 667 Tablet | Strip of 10 tablets | Valid |
| 203034 | Specium Tablet | Strip of 10 tablets | Valid |
| 247046 | Zerofos DS Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, calcium acetate is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-calcium_acetate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four licences are valid single-ingredient oral products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-calcium_acetate-1 -->

## Safety Considerations

- **Drug Interactions**: 83 interactions are recorded. Major interactions include:
  - Dolutegravir
  - Bictegravir
  
  Moderate interactions include:
  - Tetracycline-class antibiotics (doxycycline, tetracycline)
  - Fluoroquinolones (gemifloxacin)
  - Bisphosphonates (alendronic acid, risedronic acid, ibandronate)
  - Calcium channel blockers (nifedipine, amlodipine)
  - Beta-blockers (acebutolol, atenolol, betaxolol, bisoprolol)
  - Thiazide diuretics (hydrochlorothiazide, bendroflumethiazide, benzthiazide)
  - Topical vitamin D analogues (calcipotriol, calcitriol)
  - Baloxavir marboxil

Package insert warnings and contraindications are not available in the data compiled for this report. Please refer to the package insert for these.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. There are no trials or publications on this disease, and the biology suggests calcium acetate may contribute to calcium-alkali syndrome rather than treat it. This looks like a safety signal, not a repurposing opportunity.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the licence holders
- Mechanism of action data
- Expert review of whether the prediction reflects a true therapeutic link or only a safety association
- Any clinical or preclinical study that directly examines calcium-alkali syndrome

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All four licences are valid single-ingredient oral products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: calcium acetate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2072d9f4-abb1-4699-bde5-6041dd79cad5) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

