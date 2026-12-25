---
layout: default
title: Desloratadine
parent: Model Prediction Only (L5)
nav_order: 243
evidence_level: L5
indication_count: 4
monitor_inn: "Desloratadine"
predicted_indications: ["nasal cavity disease", "recalcitrant atopic dermatitis", "IgE responsiveness, atopic", "rosacea conjunctivitis"]
last_modified_at: 2026-11-24
description: "Desloratadine: predicted new indication nasal cavity disease (evidence level L5). In India: at least 20 listed products"
---

# Desloratadine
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

## Desloratadine: H1 antihistamine → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Desloratadine is an oral antihistamine (H1 receptor blocker) used for allergy-related conditions.
The TxGNN model predicts it may be relevant to **nasal cavity disease**,
but there are **no registered clinical trials** and only **2 preclinical publications**, so the evidence is weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for desloratadine: "Desloratadine is a long-acting tricyclic histamine antagonist with selective H1-receptor histamine antagonist activity. Receptor binding data indicates that at a concentration of 2-3 ng/mL (7 nanomolar), desloratadine shows significant interaction with the human histamine H1-receptor." ([DailyMed: Desloratadine Oral Solution (desloratadine) prescribing information, INA Pharmaceutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41d5e0d4-6188-847b-e063-6294a90a2e2f), label version 2025-10-23; accessed 2026-11-19.) Based on general pharmacology, desloratadine belongs to the H1 antihistamine class. It blocks histamine at H1 receptors, which drives sneezing, itching, and nasal discharge in allergic nasal conditions.

"Nasal cavity disease" is a broad, non-specific term. The model's signal most likely reflects overlap with allergic and vasomotor rhinitis, uses that are already established for this drug class, rather than a distinct new use. A narrower, clearly defined nasal condition would be needed to judge whether this is truly a repurposing opportunity.

The supporting literature is limited to animal models. One is a rat model of allergic rhinitis that tested hesperidin and thymol, not desloratadine. The other is a feline nasal congestion model that studied loratadine, a related drug, plus montelukast, with desloratadine looked at only in a side experiment with pseudoephedrine. Neither study directly examines desloratadine for nasal cavity disease in a clinical setting, so they count as indirect evidence only. Because no cited study directly addresses the predicted disease, the evidence level is L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30488351](https://pubmed.ncbi.nlm.nih.gov/30488351/) | 2019 | Preclinical animal study (rat) | Eur Arch Otorhinolaryngol | Hesperidin and thymol in ovalbumin-induced allergic rhinitis in rats; not specific to desloratadine |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Preclinical animal study (cat) | Am J Rhinol Allergy | Loratadine plus montelukast reduced nasal congestion in a feline model; desloratadine was studied with pseudoephedrine in a side experiment |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 2479 | Alde 5mg Tablet | Strip of 10 tablets | Valid |
| 58373 | Deskast Tablet | Strip of 10 tablets | Valid |
| 59208 | Dest 5mg Tablet | Strip of 10 tablets | Valid |
| 59235 | Des-OD 5mg Tablet | Strip of 10 tablets | Valid |
| 59948 | Deslorid 5mg Tablet | Strip of 10 tablets | Valid |
| 60059 | Deltar 5mg Tablet | Strip of 10 tablets | Valid |
| 60919 | Desgic 5 Tablet | Strip of 10 tablets | Valid |
| 61135 | Desolid M 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 61791 | Descure Tablet | Strip of 10 tablets | Valid |
| 62639 | Desent 5mg Tablet | Strip of 10 tablets | Valid |
| 62951 | Drewex 5mg Tablet | Strip of 10 tablets | Valid |
| 63132 | Desolate 10mg Tablet | Strip of 10 tablets | Valid |
| 63370 | Descet 5mg Tablet | Strip of 10 tablets | Valid |
| 66755 | Desolid 5mg Tablet | Strip of 10 tablets | Valid |
| 67961 | Disitch 5mg Tablet | Strip of 10 tablets | Valid |
| 122641 | Lordil D Tablet | Strip of 10 tablets | Valid |
| 133196 | Lorin D 5mg Tablet | Strip of 10 tablets | Valid |
| 227709 | Teclor 5mg Tablet | Strip of 10 tablets | Valid |
| 235641 | Veromon 5mg Tablet | Strip of 10 tablets | Valid |
| 242607 | Wintaray 5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

At least 20 licences are currently valid, and the list may be partial.

<!-- review:begin in-lic-20261124c-desloratadine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "At least 20 single-ingredient licences are currently valid, and the list may be partial." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-desloratadine-1 -->

<!-- review:begin in-lf-20261225-desloratadine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Desloratadine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Desloratadine (5mg) | 18 |
| Strength (first ingredient only, as recorded) | Desloratadine (10mg) | 1 |
| Strength (first ingredient only, as recorded) | Desloratadine (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-desloratadine-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for safety information.

- **Drug Interactions**: 266 potential interactions are recorded, but severity levels are unclassified. Examples include cimetidine, omeprazole, pantoprazole, lansoprazole, metformin, morphine, simvastatin, epinephrine, prednisone and hydrocortisone. These need individual review before any new-use plan.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication is too broad to act on and likely overlaps with existing allergic and vasomotor rhinitis use. There are no clinical trials, and the only literature is indirect animal-model work.

**To proceed, the following is needed:**
- A specific, well-defined nasal condition that is clearly distinct from the existing use
- Clinical studies that directly test desloratadine in that condition
- Mechanism of action data
- Package insert warnings and contraindications from the local product labels
- Review of the drug interactions and a safety plan

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Desloratadine Oral Solution (desloratadine) prescribing information, INA Pharmaceutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41d5e0d4-6188-847b-e063-6294a90a2e2f) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

