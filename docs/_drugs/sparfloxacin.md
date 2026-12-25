---
layout: default
title: Sparfloxacin
parent: Model Prediction Only (L5)
nav_order: 786
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Sparfloxacin: predicted new indication Hyperamylasemia (evidence level L5). Approved use: Pneumonia (streptococcal, Mycoplasma pneumoniae, chlamydial)"
monitor_inn: "Sparfloxacin"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
---

# Sparfloxacin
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

## Sparfloxacin: From Pneumonia to Hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Sparfloxacin is a fluoroquinolone antibiotic, originally used to treat pneumonia (including streptococcal, Mycoplasma pneumoniae and chlamydial pneumonia).
The TxGNN model predicts it may be effective for **hyperamylasemia**, but **no clinical trials and no publications** currently support this prediction.
It is a computational signal only and should be treated with caution.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pneumonia (streptococcal, Mycoplasma pneumoniae, chlamydial) |
| Predicted New Indication | Hyperamylasemia |
| TxGNN Prediction Score | 0.9974 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sparfloxacin as: Topoisomerase IV inhibitor; Bacterial DNA gyrase inhibitor ([ChEMBL CHEMBL850 (sparfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL850), CC BY-SA 3.0; accessed 2026-11-19.) Based on general pharmacology, sparfloxacin is a fluoroquinolone that inhibits bacterial DNA gyrase and topoisomerase IV. This action explains its efficacy against respiratory pathogens.

No mechanistic link to hyperamylasemia could be identified. Elevated amylase is not an established therapeutic target for this drug class, and no known pathway connects the antibacterial action to amylase regulation. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, and there are no supporting clinical or literature data.

Other top-ranked predictions show the same pattern. These include polyclonal hyperviscosity syndrome, congenital analbuminemia, blood group incompatibility, monoclonal gammopathy and several haematological conditions. None has a plausible mechanistic rationale, and none has trials or publications. One exception is **septicemic plague** (rank 8, score 0.9931). A class-level rationale exists because fluoroquinolones are active against *Yersinia pestis*. However, no sparfloxacin-specific data were found, and the one retrieved publication concerns uropathogenic *E. coli*, not plague.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for hyperamylasemia.

For reference, the only publication retrieved across the predicted indications relates to the lower-ranked prediction of septicemic plague:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20231390](https://pubmed.ncbi.nlm.nih.gov/20231390/) | 2010 | Preclinical (in vitro) | Antimicrob Agents Chemother | Persistence of uropathogenic *E. coli* in the face of multiple antibiotics. Not specific to plague or hyperamylasemia. |

---

## India Market Information

Sparfloxacin is listed in the Indian Medicine Dataset as oral tablets; the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for these products.

<!-- review:begin in-lic-20261201p-sparfloxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sparfloxacin is marketed in India as single-ingredient oral tablets, with 20 valid registrations and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-sparfloxacin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 3612 | Alaska Tablet | Strip of 10 tablets | Valid |
| 77086 | Easypa 200mg Tablet | Strip of 10 tablets | Valid |
| 93619 | Forspac 200mg Tablet | Strip of 10 tablets | Valid |
| 158328 | Neurospar 200mg Tablet | Strip of 10 tablets | Valid |
| 183552 | Qlan 100mg Tablet | Strip of 10 tablets | Valid |
| 201912 | Spin 200mg Tablet | Strip of 10 tablets | Valid |
| 202418 | Spiro 200mg Tablet | Strip of 10 tablets | Valid |
| 202586 | Spartrust 200mg Tablet | Strip of 10 tablets | Valid |
| 208042 | Sparcure 200mg Tablet | Strip of 10 tablets | Valid |
| 208842 | Seflo 200mg Tablet | Strip of 10 tablets | Valid |
| 210716 | Spearl 200mg Tablet | Strip of 6 tablets | Valid |
| 211471 | Sparwell 200mg Tablet | Strip of 6 tablets | Valid |
| 212399 | Sparkep 200mg Tablet | Strip of 10 tablets | Valid |
| 212860 | Sparwin 100mg Tablet | Strip of 10 tablets | Valid |
| 212861 | Sparcil 200mg Tablet | Strip of 10 tablets | Valid |
| 213008 | Sparinda 200mg Tablet | Strip of 10 tablets | Valid |
| 213300 | Sparflin 400mg Tablet | Strip of 6 tablets | Valid |
| 213368 | Sparlin 200mg Tablet | Strip of 10 tablets | Valid |
| 213975 | Sparcil 100mg Tablet | Strip of 10 tablets | Valid |
| 220637 | Tract 200mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-sparfloxacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Sparfloxacin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 17 |
| Pack and dosage form | strip of 6 tablets | 3 |
| Strength (first ingredient only, as recorded) | Sparfloxacin (200mg) | 15 |
| Strength (first ingredient only, as recorded) | Sparfloxacin (100mg) | 3 |
| Strength (first ingredient only, as recorded) | Sparfloxacin (400mg) | 1 |
| Strength (first ingredient only, as recorded) | Sparfloxacin (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-sparfloxacin-1 -->

## Safety Considerations

Drug-interaction screening identified **239 interacting drugs**. Examples of those rated **Major**:

- Hydrocortisone
- Dexamethasone
- Betamethasone
- Triamcinolone
- Bupropion
- Chlorpropamide

Examples of **Moderate** interactions include acarbose, famotidine, metformin, pioglitazone, canagliflozin, loperamide, acetylsalicylic acid and calcium or potassium salts.

Other considerations noted in the data compiled for this report:
- Fluoroquinolones are associated with peripheral neuropathy as an adverse effect.
- Sparfloxacin carries phototoxicity and QT-prolongation risks, and has limited current availability.

For warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There is no mechanistic link, no clinical trials and no literature for hyperamylasemia. Sparfloxacin's safety profile (phototoxicity, QT prolongation, neuropathy, many major interactions) further argues against pursuing this indication.

**To proceed, the following is needed:**
- Detailed mechanism of action data, and a plausible biological rationale linking sparfloxacin to amylase regulation
- Package insert warnings and contraindications from the India market, which are required for safety screening
- Any preclinical or clinical evidence for the predicted indication
- A risk-benefit assessment for QT prolongation, phototoxicity and drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL850 (sparfloxacin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL850) |
| 2026-12-01 | "Sparfloxacin is marketed in India as single-ingredient oral tablets, with 20 valid registr" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

