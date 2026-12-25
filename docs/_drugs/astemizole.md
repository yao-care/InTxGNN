---
layout: default
title: Astemizole
parent: Model Prediction Only (L5)
nav_order: 75
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Astemizole: predicted new indication Rosacea conjunctivitis (evidence level L5). Approved use: Allergic rhinitis (also vasomotor rhinitis, atopic…"
monitor_inn: "Astemizole"
predicted_indications: ["rosacea conjunctivitis"]
---

# Astemizole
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

## Astemizole: From Allergic Rhinitis to Rosacea Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Astemizole is a second-generation H1-receptor antagonist, originally used for allergic rhinitis, allergic and atopic conjunctivitis, and idiopathic urticaria.
The TxGNN model predicts it may be effective for **rosacea conjunctivitis**,
but currently **no clinical trials and no publications** support this direction, so the prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis (also vasomotor rhinitis, atopic, papillary and vernal conjunctivitis, idiopathic urticaria) |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of astemizole as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL296419 (astemizole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL296419), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, astemizole is a second-generation H1-receptor antagonist. Its efficacy in allergic and atopic conjunctivitis (including vernal and papillary forms) is established, and by blocking histamine it may mechanistically reduce histamine-mediated inflammation of the ocular surface in rosacea conjunctivitis.

This link is weak, however. Ocular rosacea is driven mainly by meibomian gland dysfunction, tear film instability, microbial and Demodex factors, and innate immune activation. Histamine plays only a minor role. The very high TxGNN score (0.9978) most likely reflects network proximity to astemizole's existing conjunctivitis indications rather than an independent mechanistic signal. Because the mechanism data is missing, the link is inferred from the drug class only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 6237 | Astem 10mg Tablet | Strip of 10 tablets | Valid |
| 6296 | Acemiz Plus 5mg Suspension | Bottle of 60 ml Suspension | Valid |
| 6313 | Astelong 10mg Tablet | Strip of 10 tablets | Valid |
| 6337 | Alerzole 10mg Tablet | Strip of 10 tablets | Valid |
| 6542 | Alestol 10mg Tablet | Strip of 10 tablets | Valid |
| 8671 | Acipax 10mg Tablet | Strip of 10 tablets | Valid |
| 11004 | Astelong 5mg Oral Suspension | Bottle of 60 ml Oral Suspension | Valid |
| 202130 | Stemiz 10mg Tablet | Strip of 10 tablets | Valid |
| 209932 | Stemiz 5mg Suspension | Bottle of 30 ml Suspension | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, astemizole is recorded as oral tablets and suspensions, and no ophthalmic formulation appears in the data compiled for this report. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-astemizole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient registrations exist in total. All are oral tablets or suspensions, and no ophthalmic formulation appears in the data compiled for this report." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-astemizole-1 -->

<!-- review:begin in-lf-20261225-astemizole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Astemizole the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 6 |
| Pack and dosage form | bottle of 60 ml Suspension | 1 |
| Pack and dosage form | bottle of 60 ml Oral Suspension | 1 |
| Pack and dosage form | bottle of 30 ml Suspension | 1 |
| Strength (first ingredient only, as recorded) | Astemizole (10mg) | 6 |
| Strength (first ingredient only, as recorded) | Astemizole (5mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-astemizole-1 -->

## Safety Considerations

- **Cardiac risk**: Astemizole was withdrawn from many markets because of hERG channel blockade, QT prolongation and torsades de pointes risk. This weighs heavily against any new use.
- **Drug Interactions**: 276 interactions are recorded, notably with CYP3A4 inhibitors. Major-level interactions include:
  - Cimetidine
  - Clarithromycin
  - Aprepitant
  - Dolasetron
  - Miconazole
  - Picosulfuric acid
  - Sodium sulfate
  - Polyethylene glycol (3350 with electrolytes)

  Moderate-level interactions include famotidine, loperamide, ondansetron, palonosetron, levofloxacin, lactulose and lactitol.

Package insert warnings and contraindications were not available; please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or literature (Evidence Level L5), and the mechanistic link to rosacea conjunctivitis is weak. The serious cardiac safety profile (QT prolongation, torsades de pointes) and extensive interaction burden make a new use hard to justify without much stronger evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory source (needed for safety screening)
- Detailed mechanism of action data
- Preclinical or clinical evidence that H1 blockade benefits ocular rosacea
- A comparison against existing safer antihistamines and standard ocular rosacea therapies
- A cardiac safety risk-benefit assessment, including a route-compatibility check (for example, whether a topical ocular formulation could limit systemic exposure)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL296419 (astemizole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL296419) |
| 2026-12-01 | "Nine valid single-ingredient registrations exist in total. All are oral tablets or suspens" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

