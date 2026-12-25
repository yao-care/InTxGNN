---
layout: default
title: Aztreonam
parent: Model Prediction Only (L5)
nav_order: 86
evidence_level: L5
indication_count: 10
monitor_inn: "Aztreonam"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "Ureaplasma urethritis", "gonococcal urethritis", "blood group incompatibility", "premalignant hematological system disease", "epiglottitis", "monoclonal gammopathy", "xanthogranulomatous pyelonephritis"]
last_modified_at: 2026-11-24
description: "Aztreonam: predicted new indication hyperamylasemia (evidence level L5). In India: at least 20 listed products"
---

# Aztreonam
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

## Aztreonam: Monobactam antibiotic → hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Aztreonam is a monobactam antibiotic that acts against gram-negative bacteria and is supplied in India as an injection.
The TxGNN model predicts it may be effective for **hyperamylasemia**, but **no clinical trials and no publications** were found for this condition, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hyperamylasemia |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for aztreonam: "Aztreonam is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Aztreonam has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6), label version 2024-06-03; accessed 2026-11-19.) From general pharmacology, aztreonam is a monobactam that inhibits bacterial cell wall synthesis by binding penicillin-binding protein 3 (PBP3), and it is active against gram-negative aerobic bacteria.

Hyperamylasemia is a laboratory finding, an elevated blood amylase level, and not an infectious process. An antibacterial acting on PBP3 has no known effect on amylase production or clearance. The review of this prediction found no plausible mechanistic link, and the high score looks like an artifact of the model rather than a signal supported by clinical data.

Other predictions are listed for the same drug, but all of them are of lower rank and none has direct supporting evidence that would justify replacing this main prediction. They are not discussed further here.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

The recorded aztreonam products are injections. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The list is based on partial records and may not be complete. Approved indication text is not recorded for these licences.

<!-- review:begin in-lic-20261201p-aztreonam-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty single-ingredient aztreonam injection licences are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-aztreonam-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1376 | Azom 1gm Injection | Vial of 1 Injection | Valid |
| 2019 | Azenam 500mg Injection | Vial of 10 ml Injection | Valid |
| 2575 | Aztreo 1gm Injection | Vial of 1 Injection | Valid |
| 7051 | Azotum 2gm Injection | Vial of 1 Injection | Valid |
| 7396 | Aztrone 2gm Injection | Vial of 1 Injection | Valid |
| 8995 | Aztreospey 1G Injection | Vial of 1 Injection | Valid |
| 12233 | Azinox 500mg Injection | Vial of 1 Injection | Valid |
| 12284 | Azactum 1gm Injection | Vial of 1 Injection | Valid |
| 12783 | Azactum 2gm Injection | Vial of 1 Injection | Valid |
| 22051 | Azxure 500mg Injection | Vial of 1 Injection | Valid |
| 36994 | Cromobact Injection | Vial of 1 Injection | Valid |
| 72165 | Deonam 1000mg Injection | Vial of 1 Injection | Valid |
| 130685 | Limonam 1gm Injection | Vial of 1 Injection | Valid |
| 145988 | Manvit 2gm Injection | Vial of 1 Injection | Valid |
| 146675 | Manvit 1gm Injection | Vial of 1 Injection | Valid |
| 158742 | Nexnam 1000mg Injection | Vial of 1 Injection | Valid |
| 195306 | Reobet 1000mg Injection | Vial of 1 Injection | Valid |
| 212343 | Sconam 500mg Injection | Vial of 1 Injection | Valid |
| 229538 | Trunamz 1000mg Injection | Vial of 1 Injection | Valid |
| 249447 | Zonam 500mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-aztreonam-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Aztreonam the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 19 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Aztreonam (1gm) | 6 |
| Strength (first ingredient only, as recorded) | Aztreonam (500mg) | 5 |
| Strength (first ingredient only, as recorded) | Aztreonam (1000mg) | 5 |
| Strength (first ingredient only, as recorded) | Aztreonam (2gm) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-aztreonam-1 -->

## Safety Considerations

- **Drug Interactions**: 27 interactions were recorded. Those rated Moderate are picosulfuric acid, dicoumarol and warfarin. Others are listed without a severity level, for example vancomycin, amikacin, amphotericin B, tacrolimus, heparin, metronidazole, morphine and several proton pump inhibitors (pantoprazole, omeprazole, lansoprazole).
- **Conditions of concern**: Caution is noted in people with kidney disease, liver disease, gallbladder disease, Clostridium difficile colitis, perinatal necrotizing enterocolitis, bronchial disease and pyoureter.

Please refer to the package insert for warnings and contraindications, as label text was not available.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no clinical trials or publications for hyperamylasemia, and no plausible mechanism links a PBP3-targeting antibacterial to an elevated amylase level. The prediction is supported only by the model score.

**To proceed, the following is needed:**
- Detailed mechanism-of-action data and a credible biological rationale linking aztreonam to amylase regulation
- Any clinical or preclinical study that directly examines hyperamylasemia
- Package insert warnings and contraindications from the India licence holders
- A safety review for patients with kidney, liver or gallbladder disease and for those taking warfarin

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for aztreonam is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: aztreonam prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4500795-3b07-4a7d-b432-73cafbb3dbc6) |
| 2026-12-01 | "Twenty single-ingredient aztreonam injection licences are currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

