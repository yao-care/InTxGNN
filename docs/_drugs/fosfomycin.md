---
layout: default
title: Fosfomycin
parent: Model Prediction Only (L5)
nav_order: 380
evidence_level: L5
indication_count: 8
monitor_inn: "Fosfomycin"
predicted_indications: ["uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "epiglottitis", "urogenital tuberculosis", "laryngitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "pyelitis"]
last_modified_at: 2026-11-24
description: "Fosfomycin: predicted new indication Uterine inflammatory disease (evidence level L5). Approved use: Urinary tract infection"
---

# Fosfomycin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Fosfomycin: From Urinary Tract Infection to Uterine Inflammatory Disease
{: .text-alpha }

## One-Sentence Summary

Fosfomycin is an antibiotic whose use in **urinary tract infection** is recorded in the knowledge graph. The TxGNN model predicts it may be useful for **uterine inflammatory disease**, but none of the **2 clinical trials** or **1 publication** compiled for this prediction studies that disease, so the prediction currently rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Urinary tract infection (relation recorded in the knowledge graph; the licence records contain no approved-indication text) |
| Predicted New Indication | Uterine inflammatory disease |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for fosfomycin: "CONTEPO is an antibacterial drug. […] Fosfomycin is an epoxide antibacterial drug that disrupts bacterial cell wall synthesis by covalently binding and inhibiting phosphoenolpyruvate transferase (MurA), thereby blocking the synthesis of peptidoglycan. Fosfomycin is bactericidal against Enterobacterales." ([DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94), label version 2025-11-04; accessed 2026-11-19.) Fosfomycin is described as an inhibitor of MurA, an early enzyme in bacterial cell wall synthesis. It reaches high urinary concentrations and is active against common Gram-negative pathogens such as *E. coli*. In principle, this could extend to bacterial infections of the pelvic organs or uterus.

The link between urinary tract infection and uterine inflammatory disease is mainly anatomical and based on shared bacteria. The model most likely scored the two conditions as similar for that reason. Nothing in the compiled data shows that fosfomycin works in uterine inflammation.

The two trials are general paediatric pharmacokinetic studies. The one publication concerns cystitis linked to dienogest, which is a urinary condition rather than uterine inflammation. The mechanistic argument is therefore plausible but unproven.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Completed | 3,520 | Pharmacokinetics of understudied drugs given to children as standard of care. Not specific to uterine inflammatory disease and no efficacy data for it. |
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | Recruiting | 5,000 | Pharmacokinetics, pharmacodynamics and safety of understudied drugs in children and young adults. No efficacy conclusion can be drawn for this indication. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35653789](https://pubmed.ncbi.nlm.nih.gov/35653789/) | 2022 | Cohort | Journal of Obstetrics and Gynaecology | Prospective study of acute cystitis symptoms and bacteriuria in women with endometriosis after surgery and dienogest or combined oral contraceptives. It concerns a urinary tract condition, not uterine inflammation. |

---

## India Market Information

At least 20 valid single-ingredient licences are listed, and the list may be partial. The licence records contain no approved-indication text.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35372 | Crifos 4gm Injection | Vial of 1 ml Injection | Valid |
| 37228 | Caremycin Sachet | Sachet of 8 gm Powder | Valid |
| 72829 | Erafos 3gm Granules | Sachet of 8 gm Granules | Valid |
| 84363 | Fosfoe Powder Delicious Mango | Sachet of 8 gm Powder | Valid |
| 84394 | Fosfotas 4gm Injection | Vial of 1 Injection | Valid |
| 84854 | Fosforal 3gm Granules | Sachet of 8 gm Granules | Valid |
| 85326 | Fosfolife Sachet | Sachet of 8 gm Powder | Valid |
| 86017 | Fosfocin 4gm Injection | Vial of 1 Injection | Valid |
| 86272 | Fosvaith 4g Injection | Vial of 1 Injection | Valid |
| 86521 | Fludafos 4gm Injection | Vial of 1 Injection | Valid |
| 89792 | Fosfosharp 4gm Injection | Vial of 1 Injection | Valid |
| 92067 | Fosfowok 4gm Injection | Vial of 1 Injection | Valid |
| 108370 | Icufos O Powder Vanilla | Sachet of 8 gm Powder | Valid |
| 109523 | Icufos 4gm Injection | Vial of 1 Injection | Valid |
| 111124 | Ibifosp 4gm Injection | Vial of 1 Injection | Valid |
| 133747 | Myfos Powder | Sachet of 8 gm Powder | Valid |
| 137989 | Murinact 4gm Injection | Vial of 1 Injection | Valid |
| 230557 | UT Sure 3gm Powder | Sachet of 8 gm Powder | Valid |
| 230637 | Utifly Sachet | Sachet of 8 gm Powder | Valid |
| 249132 | Zan-Fos Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-fosfomycin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fosfomycin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 10 |
| Pack and dosage form | sachet of 8 gm Powder | 7 |
| Pack and dosage form | sachet of 8 gm Granules | 2 |
| Pack and dosage form | vial of 1 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Fosfomycin (4gm) | 11 |
| Strength (first ingredient only, as recorded) | Fosfomycin (3gm) | 8 |
| Strength (first ingredient only, as recorded) | Fosfomycin (3000mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fosfomycin-1 -->

## Safety Considerations

- **Contraindication-type relations recorded in the knowledge graph (not label text):** kidney disease, pyoureter, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis.
- **Drug Interactions (3 found):**
  - Balsalazide: moderate
  - Picosulfuric acid: moderate
  - Metoclopramide: minor

Please also refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high TxGNN score is not backed by any study of fosfomycin in uterine inflammatory disease. The two trials are general paediatric pharmacokinetic studies, and the one publication concerns a urinary condition. The evidence level is therefore L5.

**To proceed, the following is needed:**
- Clinical or observational studies of fosfomycin in uterine or pelvic inflammatory infections
- Detailed mechanism-of-action data and data on tissue penetration in the female genital tract
- Package insert warnings and contraindications for the marketed Indian products
- Confirmation of the formulation and route (oral or intravenous) that would be relevant
- Consideration of the other predicted indications compiled for this drug. Pyelitis has the strongest support, including a Phase 2/3 randomized trial of intravenous fosfomycin in complicated urinary tract infection and acute pyelonephritis (PMID 30861061). It is better treated as an extension of the urinary tract infection use than as a new disease area.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

