---
layout: default
title: Moxonidine
parent: Model Prediction Only (L5)
nav_order: 572
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Moxonidine"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "primary hereditary glaucoma"]
description: "Moxonidine: predicted new indication Hypotrichosis simplex of the scalp (evidence level L5). In India: at least 20 listed products"
---

# Moxonidine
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

## Moxonidine: Hypotrichosis simplex of the scalp
{: .text-alpha }

## One-Sentence Summary

Moxonidine is a centrally acting antihypertensive, originally used to treat hypertension.
The TxGNN model predicts it may be effective for **hypotrichosis simplex of the scalp**,
but **no clinical trials and no drug-specific publications** currently support this prediction. It is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of moxonidine as: Nischarin agonist ([ChEMBL CHEMBL19236 (moxonidine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL19236), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, moxonidine is a centrally acting antihypertensive that lowers blood pressure by reducing sympathetic outflow. It is understood to act as an imidazoline I1 / alpha-2 adrenergic agonist, and pharmacology data show it binds the alpha-2A, alpha-2B and alpha-2C adrenoceptors.

No plausible link between this mechanism and hair follicle biology or the genes behind hereditary hypotrichosis (e.g., CDSN, APCDD1) is evident. The original indication (hypertension) and the predicted indication (a hereditary hair-growth disorder) are unrelated. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so the prediction cannot be mechanistically verified.

**Other predictions in the same run** (all L5, all Hold, none with clinical trials):

| Rank | Predicted Indication | Score | Assessment |
|---|---|---|---|
| 2 | Congenital hypotrichosis milia | 0.9994 | No pathway linking sympatholytic activity to this genetic hair disorder; likely a TxGNN model (deep learning) artifact |
| 3 | Diffuse alopecia areata | 0.9991 | Autoimmune (JAK/T-cell) condition; no established immunomodulatory mechanism for moxonidine |
| 4 | Alopecia | 0.9990 | The only retrieved paper is a case report that does not involve moxonidine |
| 6 | Malignant hypertensive renal disease | 0.9967 | Near-duplicate of rank 5 (identical score); overlaps the approved indication |
| 7 | Pulmonary hypertension owing to lung disease and/or hypoxia | 0.9966 | Likely driven by name similarity; distinct pathophysiology |
| 8 | Pulmonary hypertension, unclear multifactorial mechanism | 0.9966 | Same concerns as rank 7 |
| 9 | Braddock syndrome | 0.9962 | Ultra-rare disorder; any link is indirect via the pulmonary hypertension phenotype |
| 10 | Primary hereditary glaucoma | 0.9954 | Class-level rationale (alpha-2 agonists lower intraocular pressure), but moxonidine is I1-selective and systemic. Most mechanistically credible, though unsupported by clinical data |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature directly supports moxonidine for the top predicted indication. For the related prediction "alopecia" (rank 4), one publication was retrieved, but it is not drug-specific:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40007390](https://pubmed.ncbi.nlm.nih.gov/40007390/) | 2024 | Case report | Georgian Medical News | Case of Graham-Little-Piccardi-Lasseur syndrome (a rare lichenoid scarring alopecia) in a 64-year-old woman; does not involve moxonidine, so it is not evidence for the drug |

<!-- review:begin in-lt-20261225-moxonidine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Moxonidine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00160277](https://clinicaltrials.gov/study/NCT00160277) | Efficacy and Safety of Moxonidine in Indian Patients | Phase 3 | Completed | 100 | Site 1 · Site 2 · Site 3 | 2005-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-moxonidine-1 -->

## India Market Information

Moxonidine is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for these registrations.

<!-- review:begin in-lic-20261124c-moxonidine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Moxonidine is marketed in India with 20 valid single-ingredient registrations." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-moxonidine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 22011 | Arkamox 0.3 Tablet | Strip of 10 tablets | Valid |
| 94999 | Genericart Moxonidine 0.3mg Tablet | Strip of 10 tablets | Valid |
| 95324 | Genericart Moxonidine 0.2mg Tablet | Strip of 10 tablets | Valid |
| 106829 | Hapymox 0.2mg Tablet | Strip of 10 tablets | Valid |
| 106874 | Hapymox AM 0.2mg/5mg Tablet | Strip of 10 tablets | Valid |
| 108298 | Ifimox 0.3 Tablet | Strip of 10 tablets | Valid |
| 108714 | Ifimox 0.2 Tablet | Strip of 10 tablets | Valid |
| 119072 | Ktrol 0.2mg Tablet | Strip of 10 tablets | Valid |
| 119482 | Ktrol 0.3mg Tablet | Strip of 10 tablets | Valid |
| 134160 | Moxon 0.3 Tablet | Strip of 10 tablets | Valid |
| 134311 | Moxilong 0.3 Tablet | Strip of 15 tablets | Valid |
| 134367 | Moxocard 0.3 Tablet | Strip of 10 tablets | Valid |
| 134799 | Moxilong 0.2 Tablet | Strip of 15 tablets | Valid |
| 135908 | Moxcent 0.2 Tablet | Strip of 10 tablets | Valid |
| 143116 | Mxn 0.3mg Tablet | Strip of 10 tablets | Valid |
| 144837 | Moxotrin 0.2mg Tablet | Strip of 10 tablets | Valid |
| 146137 | Moxdyne 0.3mg Tablet | Strip of 10 tablets | Valid |
| 148708 | Moxaus 0.3 Tablet | Strip of 10 tablets | Valid |
| 230759 | Unsym 0.3mg Tablet | Strip of 10 tablets | Valid |
| 244157 | XYMAX 0.3MG TABLET | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-moxonidine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Moxonidine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Strength (first ingredient only, as recorded) | Moxonidine (0.3mg) | 12 |
| Strength (first ingredient only, as recorded) | Moxonidine (0.2mg) | 8 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-moxonidine-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Receptor pharmacology data confirm that moxonidine binds the alpha-2A, alpha-2B and alpha-2C adrenoceptors. No specific drug-drug interactions were identified in the data compiled for this report. Moxonidine is not approved by the FDA, although it is approved in many other countries as an antihypertensive.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests solely on a computational score (0.9995) with no clinical trials and no drug-specific literature. There is no plausible mechanistic link between a centrally acting sympatholytic antihypertensive and hereditary hair-growth disorders, so it is likely a TxGNN model (deep learning) artifact. Among all predictions, only primary hereditary glaucoma (alpha-2 class rationale) and the hypertension-related entries have some biological plausibility, and these also lack direct evidence.

**To proceed, the following is needed:**
- Detailed mechanism of action data for moxonidine
- Package insert warnings and contraindications from the India registrations, to enable safety screening
- A targeted literature search on moxonidine and hair follicle biology or hair loss
- For a more credible alternative direction, preclinical or literature follow-up on primary hereditary glaucoma (intraocular pressure effects of I1 / alpha-2 agonists)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL19236 (moxonidine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL19236) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

