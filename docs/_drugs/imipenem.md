---
layout: default
title: Imipenem
parent: Model Prediction Only (L5)
nav_order: 427
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Imipenem: predicted new indication Diffuse scleroderma (evidence level L5). Approved use: Bacterial infections (bacterial pneumonia, peritonitis, endocarditis…"
monitor_inn: "Imipenem"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "sinusitis", "chronic rhinosinusitis", "typhoid fever", "chronic ethmoidal sinusitis", "paranasal sinus neoplasm (disease)", "eosinophilia-myalgia syndrome"]
---

# Imipenem
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Imipenem: From Bacterial Infections to Diffuse Scleroderma
{: .text-alpha }

## One-Sentence Summary

Imipenem is a carbapenem antibiotic, originally used to treat serious bacterial infections such as bacterial pneumonia, peritonitis and endocarditis.
The TxGNN model predicts it may be effective for **diffuse scleroderma**, but there are **0 clinical trials** and **0 publications** supporting this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bacterial infections (bacterial pneumonia, peritonitis, endocarditis, bacterial arthritis, endometritis) |
| Predicted New Indication | Diffuse scleroderma |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of imipenem as: Bacterial penicillin-binding protein inhibitor ([ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, imipenem is a carbapenem antibiotic that inhibits bacterial cell wall synthesis, and its efficacy in bacterial infections is well established.

Diffuse scleroderma, however, is an autoimmune, fibrotic disease, not an infection. No mechanistic link to imipenem's antibacterial action is evident. The very high TxGNN score is not supported by any clinical or published evidence, so it should be treated as a model-generated hypothesis rather than a credible repurposing signal.

For context, the other predictions for this drug are mostly infectious diseases, where antibacterial activity is plausible:
- **Typhoid fever, paratyphoid fever and salmonellosis** are supported only by susceptibility data and case reports (L4).
- **Sinusitis and chronic rhinosinusitis** are supported by microbiology surveys only (L4).

---

## Clinical Trial Evidence

Currently no related clinical trials registered for diffuse scleroderma.

---

## Literature Evidence

Currently no related literature available for diffuse scleroderma.

---

## India Market Information

The recorded imipenem products are injectables. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124-imipenem-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Imipenem has 20 valid registrations in India, all single-ingredient injectable products (no combination products and no cancelled licences)." Removed: it described the products as single-ingredient (or as having no combination products), which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124-imipenem-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 20973 | Aslastim 1gm Injection | Vial of 1 Injection | Valid |
| 40243 | Cilareach 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 44747 | Carbinem 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 45365 | Cilamac 500 mg/500 mg Injection | Vial of 1 Injection | Valid |
| 57458 | Cilanip 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 83903 | Elpentin 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 109836 | Imici 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 110908 | Inemplus Injection | Vial of 1 Injection | Valid |
| 111444 | Imita 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 112052 | Imelastin 500mg/500mg Injection | Vial of 1 Powder for Injection | Valid |
| 112405 | Imipol 1000mg/1000mg Powder for Injection | Vial of 1 Powder for Injection | Valid |
| 112937 | Imiron 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 113005 | Imisar 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 121075 | Lupinem 500mg Injection | Vial of 1 Injection | Valid |
| 137062 | Maxigard 500 mg/500 mg Injection | Vial of 1 Injection | Valid |
| 142999 | Medipenem 500mg/500mg Injection | Vial of 30 ml Injection | Valid |
| 146389 | Meg C 2 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 232706 | Ufimep CL 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 245526 | Ximstat 500mg/500mg Injection | Vial of 1 Injection | Valid |
| 253705 | Zicerot 500mg/500mg Injection | Vial of 1 Powder for Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All marketed forms are injectable (vials of injection or powder for injection).

---

## Safety Considerations

- **Contraindication signals from the knowledge graph** (not label text): epilepsy, kidney disease, pyoureter, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis.
- **Drug Interactions**: 15 interacting drugs were identified.
  - **Major**: bupropion, iohexol, iopamidol.
  - **Moderate**: warfarin, dicoumarol, theophylline, aminophylline, dyphylline, oxtriphylline, cyclosporine, mycophenolic acid, ethinylestradiol, lindane, pemetrexed, polyethylene glycol (3350 with electrolytes).

For full warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for diffuse scleroderma has no clinical trials or literature behind it and no plausible mechanism, since an antibacterial agent is not expected to act on an autoimmune fibrotic disease. Evidence is model prediction only (L5).

**To proceed, the following is needed:**
- Any mechanistic or preclinical rationale linking imipenem to fibrosis or autoimmune pathways in scleroderma
- Detailed mechanism of action data (MOA)
- Package insert warnings and contraindications from the India regulatory source
- If the aim is a more credible repurposing direction, evaluate the *Staphylococcus aureus* infection prediction (L3) instead, noting that its evidence concerns combination regimens rather than imipenem alone

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL43708 (imipenem): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL43708) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

