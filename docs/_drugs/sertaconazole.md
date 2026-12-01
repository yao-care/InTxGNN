---
layout: default
title: Sertaconazole
parent: Model Prediction Only (L5)
nav_order: 769
evidence_level: L5
indication_count: 2
monitor_inn: "Sertaconazole"
predicted_indications: ["ectothrix infectious disease", "endothrix infectious disease"]
last_modified_at: 2026-11-24
description: "Sertaconazole: predicted new indication Ectothrix infectious disease (evidence level L5). In India: at least 20 listed products"
---

# Sertaconazole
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

## Sertaconazole: Ectothrix infectious disease
{: .text-alpha }

## One-Sentence Summary

Sertaconazole is a topical imidazole antifungal that is marketed in India in cream, lotion and tablet forms.
The TxGNN model predicts it may be effective for **ectothrix infectious disease**, with a score of 0.9959.
No clinical trials or publications were found for this indication, so the support is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ectothrix infectious disease |
| TxGNN Prediction Score | 0.9959 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Sertaconazole is an imidazole antifungal. It is thought to block fungal ergosterol synthesis by inhibiting lanosterol 14-alpha-demethylase. Its benzothiophene ring may also disrupt fungal membranes directly. This description reflects the general behaviour of the drug class. According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for sertaconazole: "Sertaconazole nitrate is an azole antifungal. […] Sertaconazole, an azole antifungal agent, inhibits fungal cytochrome P-450-mediated 14 alpha-lanosterol demethylase enzyme. This enzyme functions to convert lanosterol to ergosterol. Ergosterol is a key component of fungal cell membranes and lack of this component leads to fungal cell injury by leakage of key constituents in the cytoplasm from the cell." ([DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96), label version 2026-04-07; accessed 2026-11-19.)

Ectothrix infection is a dermatophyte infection of the hair, in which fungal spores form around the outside of the hair shaft. It is typically caused by Microsporum or Trichophyton species. Sertaconazole's activity against dermatophytes makes this link biologically plausible.

There is an important limitation. Hair-shaft infections generally need oral therapy, because topical agents reach the hair follicle poorly. The high score is a computational prediction and does not replace clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

The list may be partial; the Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-sertaconazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "At least 20 licences are recorded, all currently valid, and the list may be partial." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-sertaconazole-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 74534 | Episert Cream | Tube of 20 gm Cream | Valid |
| 90675 | Fuganol 2% Cream | Tube of 20 gm Cream | Valid |
| 134527 | Monoguard Cream | Tube of 10 gm Cream | Valid |
| 135313 | Mycoclin Cream | Tube of 15 gm Cream | Valid |
| 135316 | Monoguard-B Cream | Tube of 10 gm Cream | Valid |
| 136020 | Mycoclin Lotion | Bottle of 20 ml Lotion | Valid |
| 139868 | Mycoclin 500mg Tablet VT | Strip of 1 Tablet VT | Valid |
| 201775 | Sercos-VT Tablet | Strip of 1 Tablet VT | Valid |
| 202503 | Sertalin Cream | Tube of 10 gm Cream | Valid |
| 202816 | Setrabet B Cream | Tube of 10 gm Cream | Valid |
| 202939 | Seriva 2% Lotion | Bottle of 30 ml Lotion | Valid |
| 204300 | Sertalin Cream | Tube of 30 gm Cream | Valid |
| 205425 | Sertipoiz Cream | Tube of 30 gm Cream | Valid |
| 207119 | Serbenz Cream | Tube of 20 gm Cream | Valid |
| 207184 | Sernaz V1 Tablet VT | Strip of 1 Tablet VT | Valid |
| 207240 | SKZ 2% Cream | Tube of 30 gm Cream | Valid |
| 208131 | Sertazit Cream | Tube of 15 gm Cream | Valid |
| 209723 | Sertalix 2% Cream | Tube of 15 gm Cream | Valid |
| 220704 | Tacozole Cream | Tube of 20 gm Cream | Valid |
| 224387 | Trusert 2% Cream | Tube of 30 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on the model score and a plausible antifungal mechanism. No trials or publications address this disease, and topical delivery to the hair follicle is a major concern.

**To proceed, the following is needed:**
- Clinical or in vitro data on sertaconazole against ectothrix dermatophytes
- Evidence on whether a topical formulation can reach the hair shaft and follicle, or whether an oral route is required
- Detailed mechanism-of-action data
- Package insert warnings and contraindications for a safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data are not available in the data compiled for this report, so this description reflects the general behaviour of the drug class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Ertaczo (sertaconazole nitrate) prescribing information, Coral Way Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6fa8dc4-2620-474e-a9b4-6657d9cbfa96) |
| 2026-12-01 | "At least 20 licences are recorded, all currently valid, and the list may be partial." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

