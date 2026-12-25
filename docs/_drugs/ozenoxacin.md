---
layout: default
title: Ozenoxacin
parent: Model Prediction Only (L5)
nav_order: 635
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ozenoxacin: predicted new indication Malaria (evidence level L5). Approved use: Acne"
monitor_inn: "Ozenoxacin"
predicted_indications: ["malaria"]
---

# Ozenoxacin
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

## Ozenoxacin: From Acne to Malaria
{: .text-alpha }

## One-Sentence Summary

Ozenoxacin is a topical non-fluorinated quinolone antibacterial, originally used to treat acne.
The TxGNN model predicts it may be effective for **malaria**, but this is a model prediction only, with **0 clinical trials** and **0 publications** supporting it.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acne |
| Predicted New Indication | Malaria |
| TxGNN Prediction Score | 0.9916 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of ozenoxacin as: DNA gyrase inhibitor; Topoisomerase IV inhibitor; DNA topoisomerase IV inhibitor ([ChEMBL CHEMBL3990047 (ozenoxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3990047), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, ozenoxacin is a topical quinolone that inhibits bacterial DNA gyrase and topoisomerase IV. Its efficacy in acne is attributed to this antibacterial activity.

The plausible link to malaria is theoretical. The *Plasmodium* apicoplast contains a gyrase-like target, which gives a conceptual basis for quinolone activity against the parasite. However, ozenoxacin is formulated only for topical use, with minimal systemic exposure. Malaria is a bloodborne infection, so a cream is unlikely to reach therapeutic concentrations at the site of disease.

The high TxGNN score (0.9916) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and it is not clinical or experimental support.

---

## India Market Information

The recorded products are topical creams. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available.

<!-- review:begin in-lic-20261201p-ozenoxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient topical creams." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-ozenoxacin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26067 | B-Oze Cream | Tube of 5 gm Cream | Valid |
| 26555 | B-Oze Cream | Tube of 10 gm Cream | Valid |
| 36449 | Chooz 1% Cream | Tube of 10 gm Cream | Valid |
| 40747 | Chooz 1% Cream | Tube of 5 gm Cream | Valid |
| 107941 | Impinoz Cream | Tube of 10 gm Cream | Valid |
| 150370 | Noxa Cream | Tube of 5 gm Cream | Valid |
| 151022 | Noxprin Cream | Tube of 10 gm Cream | Valid |
| 152433 | Noxprin Cream | Tube of 5 gm Cream | Valid |
| 161835 | O2-Bact Cream | Tube of 5 gm Cream | Valid |
| 161865 | Ozx Cream | Tube of 10 gm Cream | Valid |
| 161873 | Ozepro Cream | Tube of 5 gm Cream | Valid |
| 162008 | Ozefit Cream | Tube of 10 gm Cream | Valid |
| 162331 | Ozebrut Cream | Tube of 10 gm Cream | Valid |
| 162701 | Ozebrut Cream | Tube of 5 gm Cream | Valid |
| 162775 | Ozx Cream | Tube of 5 gm Cream | Valid |
| 163873 | Ozerus 1% Cream | Tube of 10 gm Cream | Valid |
| 176514 | Prizeno 1% Cream | Tube of 10 gm Cream | Valid |
| 180495 | Prizeno 1% Cream | Tube of 5 gm Cream | Valid |
| 199925 | S-Clear Cream | Tube of 10 gm Cream | Valid |
| 201588 | S-Clear Cream | Tube of 5 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-ozenoxacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ozenoxacin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 10 gm Cream | 10 |
| Pack and dosage form | tube of 5 gm Cream | 10 |
| Strength (first ingredient only, as recorded) | Ozenoxacin (1% w/w) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ozenoxacin-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interaction records were found in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone (Evidence Level L5), with no clinical trials or literature. The topical-only formulation is also poorly suited to a systemic bloodborne infection such as malaria.

**To proceed, the following is needed:**
- Package insert warnings and contraindications, which are currently missing and block safety screening
- Detailed mechanism of action data
- In vitro data on ozenoxacin activity against *Plasmodium*
- Evidence that adequate systemic exposure is achievable, or a different formulation, since only topical creams are currently marketed
- Reassessment of more plausible topical indications, such as demodicidosis of the sebaceous gland, if further evidence emerges

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3990047 (ozenoxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3990047) |
| 2026-12-01 | "All 20 registrations are valid single-ingredient topical creams." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

