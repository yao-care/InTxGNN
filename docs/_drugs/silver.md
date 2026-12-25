---
layout: default
title: Silver
parent: Model Prediction Only (L5)
nav_order: 773
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Silver"
predicted_indications: ["bone Paget disease"]
description: "Silver: predicted new indication Bone Paget disease (evidence level L5). In India: 9 listed products (9 not discontinued)"
---

# Silver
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

## Silver: Bone Paget disease
{: .text-alpha }

## One-Sentence Summary

Silver is marketed in India as a topical antimicrobial in wound and burn products (gels, creams, sprays and liquids).
The TxGNN model predicts it may be effective for **bone Paget disease**, but there are **no registered clinical trials** and the **5 publications** retrieved use silver only as a laboratory staining reagent, not as a treatment.
This prediction is a model output without therapeutic support.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bone Paget disease |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, silver is used topically in India as an antimicrobial agent in wound and burn products.

The high TxGNN score (0.9967) is not backed by pharmacological evidence. The five retrieved papers mention silver only as a histological stain, for example silver impregnation of bone tissue and staining of nucleolar organizer regions in osteoclasts. None evaluates silver as a therapy. The link appears to be a text-mining artefact of the word "silver" rather than a real treatment relationship.

Other top predictions show the same pattern. Silver appears as a stain, as a toxicant (argyria), as part of the eponym "Silver-Russell syndrome", or as a metaphor ("silver bullets", "silver lining"). Antimicrobial wound-care use is also topical, which makes systemic bone disease an unlikely target.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9836854](https://pubmed.ncbi.nlm.nih.gov/9836854/) | 1998 | Histopathology study | Bone | Silver staining (AgNOR) shows increased nucleolar organizer regions in osteoclast nuclei in Paget's disease; silver is used as a stain only |
| [3163726](https://pubmed.ncbi.nlm.nih.gov/3163726/) | 1988 | Imaging study | J Nucl Med | Gallium-67 citrate localizes in osteoclast nuclei of Paget lesions; unrelated to silver therapy |
| [4111887](https://pubmed.ncbi.nlm.nih.gov/4111887/) | 1972 | Histological method | Stain Technology | Silver staining of bone before decalcification to quantify osteoid |
| [2420233](https://pubmed.ncbi.nlm.nih.gov/2420233/) | 1985 | Histological method | Anatomischer Anzeiger | Silver impregnation method for bone tissue |
| [9227338](https://pubmed.ncbi.nlm.nih.gov/9227338/) | 1997 | Laboratory method | J Pathol | Quantification of vitamin D receptor mRNA in tissue sections; limitations of in situ RT-PCR |

None of these studies tests silver as a treatment.

---

<!-- review:begin in-lt-20261225-silver-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Silver is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05791669](https://clinicaltrials.gov/study/NCT05791669) | Arrest of Interproximal Caries Lesion With 38% Silver Diamine Fluoride Solution | Phase 3 | Completed | 45 | Post graduate institute of dental sciences | 2021-08-01 – 2022-11-08 |
| [NCT07762599](https://clinicaltrials.gov/study/NCT07762599) | Silver Nanoparticle-Reinforced Double Antibiotic Paste in Symptomatic Apical Periodontitis: A Randomized Controlled Trial | N/A | Not Yet Recruiting | 50 | All India Institute of Medical Sciences | 2026-08-30 – 2027-12-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-silver-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26669 | Burnosept Plus Cream | Tube of 15 gm Cream | Valid |
| 199930 | Silvacure Plus Cream | Tube of 15 gm Cream | Valid |
| 200609 | Silverstream Liquid | Bottle of 100 ml Liquid | Valid |
| 202657 | Silverstream Liquid | Bottle of 250 ml Liquid | Valid |
| 230608 | Unosil 550 Antimicrobial Wound and Burn Gel | Tube of 15 gm Gel | Valid |
| 230841 | Unosil Antimicrobial Wound and Burn Spray | Bottle of 100 ml Solution | Valid |
| 231089 | Unosil 550 Antimicrobial Wound and Burn Gel | Tube of 50 gm Gel | Valid |
| 231127 | Unosil Antimicrobial Wound and Burn Spray | Pump bottle of 50 ml Solution | Valid |
| 231323 | Unosil 550 Antimicrobial Wound and Burn Gel | Jar of 200 gm Gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-silver-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 9 valid single-ingredient registrations in total; the table lists the first 5." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-silver-1 -->

---

<!-- review:begin in-lf-20261225-silver-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Silver the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 15 gm Cream | 2 |
| Pack and dosage form | tube of 15 gm Gel | 1 |
| Pack and dosage form | bottle of 100 ml Liquid | 1 |
| Pack and dosage form | pump bottle of 50 ml Solution | 1 |
| Pack and dosage form | jar of 200 gm Gel | 1 |
| Pack and dosage form | bottle of 100 ml Solution | 1 |
| Pack and dosage form | bottle of 250 ml Liquid | 1 |
| Pack and dosage form | tube of 50 gm Gel | 1 |
| Strength (first ingredient only, as recorded) | Silver Nitrate (0.085% w/w) | 3 |
| Strength (first ingredient only, as recorded) | Silver Nitrate (0.2% w/w) | 2 |
| Strength (first ingredient only, as recorded) | Silver Nitrate (0.01% w/v) | 2 |
| Strength (first ingredient only, as recorded) | Silver Nitrate (0.022% w/v) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-silver-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

One note from the literature: a case report of systemic argyria (PMID 8063942) describes silver pigment deposition in multiple organs after chronic ingestion of silver compounds. This is a toxicity finding relevant to any systemic use.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials and no therapeutic literature; the papers match only on the word "silver" as a stain.

**To proceed, the following is needed:**
- Mechanism of action data for silver
- Package insert warnings and contraindications from the India regulatory source
- Preclinical evidence that silver has any effect on osteoclast biology or bone remodelling
- Route compatibility assessment (current products are topical or non-systemic; Paget disease needs systemic or bone-targeted exposure)
- Consolidation of the duplicate "bone Paget disease" and "Paget disease of bone" predictions
- Review of other top predictions with the same silver-as-stain artefact before any further evaluation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

