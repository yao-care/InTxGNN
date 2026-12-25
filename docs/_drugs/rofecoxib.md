---
layout: default
title: Rofecoxib
parent: Model Prediction Only (L5)
nav_order: 751
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Rofecoxib: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). Approved use: Rheumatoid arthritis, osteoarthritis, migraine…"
monitor_inn: "Rofecoxib"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "brachydactyly-syndactyly syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia"]
---

# Rofecoxib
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

## Rofecoxib: From Rheumatoid Arthritis and Osteoarthritis to Heparin Cofactor 2 Deficiency
{: .text-alpha }

## One-Sentence Summary

Rofecoxib is a selective COX-2 inhibitor (an NSAID) originally used for arthritic and inflammatory conditions such as rheumatoid arthritis, osteoarthritis and migraine.
The TxGNN model predicts it may be effective for **heparin cofactor 2 deficiency**, but this is a model-only prediction with **0 clinical trials** and **0 publications** supporting it.
The drug's known prothrombotic safety signal also runs against this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Rheumatoid arthritis, osteoarthritis, migraine, juvenile idiopathic arthritis, spondyloarthropathy (the product labels in India list no indication text) |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of rofecoxib as: Cyclooxygenase-2 inhibitor ([ChEMBL CHEMBL122 (rofecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL122), CC BY-SA 3.0; accessed 2026-11-19.) Based on general pharmacology, rofecoxib is a selective COX-2 inhibitor. Its efficacy in inflammatory joint disease and pain is well established.

Heparin cofactor 2 deficiency is an inherited thrombophilic disorder involving a serine protease inhibitor (SERPIND1). No credible mechanistic link exists between COX-2 inhibition and this condition. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Rofecoxib was withdrawn from many markets because of increased cardiovascular thrombotic risk. Using it in a prothrombotic condition would therefore raise a significant safety concern, so the prediction points in the wrong direction.

The other top-ranked predictions show the same pattern:
- **Other thrombophilic disorders** (factor 5 excess with spontaneous thrombosis, antithrombin deficiency type 2): no plausible mechanism, and the same safety concern applies.
- **Congenital skeletal or developmental syndromes** (for example brachydactyly-syndactyly syndrome, acromesomelic dysplasia Hunter-Thompson type, brachyolmia): an NSAID would not be expected to correct a genetic structural malformation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 50359 | Certane Forte 25mg Tablet | Strip of 10 tablets | Valid |
| 68859 | Dolib 50mg Tablet MD | Strip of 10 tablet md | Valid |
| 83972 | Equs 12.5mg Tablet | Strip of 10 tablets | Valid |
| 92030 | Flexib 100mg Tablet | Strip of 15 tablets | Valid |
| 117933 | Koxiflam 12.5mg Tablet | Strip of 10 tablets | Valid |
| 119932 | Koxiflam 50mg Tablet | Strip of 10 tablets | Valid |
| 157190 | Ninja 12.5mg Tablet | Strip of 10 tablets | Valid |
| 164793 | Oslol 20mg Tablet | Strip of 10 tablets | Valid |
| 171767 | Okabax 12.5mg Tablet | Strip of 10 tablets | Valid |
| 187076 | Reducin A 400mg Tablet | Strip of 10 tablets | Valid |
| 192335 | Ronace 50mg Tablet | Strip of 10 tablets | Valid |
| 192524 | Rofidin Plus Tablet | Strip of 10 tablets | Valid |
| 192783 | Rofidin 50mg Tablet | Strip of 10 tablets | Valid |
| 194905 | Rofedol 25mg Tablet | Strip of 10 tablets | Valid |
| 196311 | Rofica 1% Gel | Tube of 30 gm Gel | Valid |
| 197409 | Rofeflash 25mg Tablet | Strip of 10 tablets | Valid |
| 197698 | Rofejet Gel | Tube of 20 gm Gel | Valid |
| 197904 | Roflam 50mg Tablet | Strip of 10 tablets | Valid |
| 199082 | Reoxx 12.5mg Tablet | Strip of 10 tablets | Valid |
| 214159 | Semiroff 25mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The recorded products include oral tablets and capsules and topical gels. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The database lists the product as marketed, but rofecoxib has been withdrawn in most markets, so the actual market status should be verified.

<!-- review:begin in-lic-20261124c-rofecoxib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations in total, including oral tablets and capsules and topical gels." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-rofecoxib-1 -->

<!-- review:begin in-lf-20261225-rofecoxib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Rofecoxib the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 15 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Pack and dosage form | tube of 20 gm Gel | 1 |
| Pack and dosage form | tube of 30 gm Gel | 1 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Pack and dosage form | strip of 10 tablet md | 1 |
| Strength (first ingredient only, as recorded) | Rofecoxib (12.5mg) | 5 |
| Strength (first ingredient only, as recorded) | Rofecoxib (50mg) | 5 |
| Strength (first ingredient only, as recorded) | Rofecoxib (25mg) | 5 |
| Strength (first ingredient only, as recorded) | Rofecoxib (100mg) | 1 |
| Strength (first ingredient only, as recorded) | Rofecoxib (NA) | 1 |
| Strength (first ingredient only, as recorded) | Rofecoxib (20mg) | 1 |
| Strength (first ingredient only, as recorded) | Other items: 2 | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-rofecoxib-1 -->

## Safety Considerations

- **Drug Interactions**: 246 interacting drugs were found. The 20 shown in the data compiled for this report are all Moderate level. They include:
  - Corticosteroids: hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide
  - Other anti-inflammatory drugs: acetylsalicylic acid, mesalazine, balsalazide
  - Antidiabetic drugs: metformin, glimepiride, chlorpropamide, nateglinide
  - Antibiotics: vancomycin, kanamycin, levofloxacin
  - Bowel preparations: picosulfuric acid, polyethylene glycol with electrolytes, sodium sulfate
  - Others: alosetron, naltrexone
- **Class-level concern**: Rofecoxib is associated with increased thrombotic cardiovascular events, which was the reason for its market withdrawal. This matters especially for any thrombophilic indication.

Package insert warnings and contraindications were not available, so please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a TxGNN model (deep learning) score, which may reflect similarities the model learned between related diseases, not biological evidence, with no clinical trials, no literature and no plausible mechanism. Rofecoxib's prothrombotic signal makes it a safety concern, not a therapeutic opportunity, for thrombophilic conditions such as heparin cofactor 2 deficiency.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from India's regulatory sources (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Any preclinical or clinical evidence linking COX-2 inhibition to the predicted condition
- Verification of the current market and withdrawal status of rofecoxib in India
- Thrombotic and cardiovascular risk assessment before any further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL122 (rofecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL122) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

