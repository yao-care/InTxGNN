---
layout: default
title: Ceftizoxime
parent: Model Prediction Only (L5)
nav_order: 160
evidence_level: L5
indication_count: 5
monitor_inn: "Ceftizoxime"
predicted_indications: ["Ureaplasma urethritis", "xanthogranulomatous pyelonephritis", "uterine inflammatory disease", "epiglottitis", "urogenital tuberculosis"]
last_modified_at: 2026-11-24
description: "Ceftizoxime: predicted new indication Ureaplasma urethritis (evidence level L5). Approved use: Urinary tract infection, gonorrhea…"
---

# Ceftizoxime
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ceftizoxime: From Bacterial Infections to Ureaplasma Urethritis
{: .text-alpha }

## One-Sentence Summary

Ceftizoxime is a third-generation cephalosporin antibiotic.
The TxGNN model predicts it may be effective for **Ureaplasma urethritis**, but **no clinical trials and no publications** support this prediction, and the biology argues against it (Ureaplasma has no cell wall).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Urinary tract infection, gonorrhea, pneumonia and other bacterial infections (relations recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Ureaplasma urethritis |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (18 of 18) – CDSCO approval status is not included in this data |
| Number of Listed Products | 18 (valid: 18) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of ceftizoxime as: Bacterial penicillin-binding protein inhibitor ([ChEMBL CHEMBL1201019 (ceftizoxime sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201019), CC BY-SA 3.0; accessed 2026-12-01.) Ceftizoxime belongs to the third-generation cephalosporins, which kill bacteria by binding penicillin-binding proteins and blocking cell wall synthesis.

This is the central problem for the predicted indication. *Ureaplasma* species have no cell wall, so beta-lactam antibiotics such as ceftizoxime are expected to be intrinsically ineffective. The very high TxGNN score is most likely driven by network proximity to other urogenital infections (for example gonorrhea) rather than by real biological support.

The prediction is therefore not considered mechanistically reasonable. It should be treated as a model artefact unless direct evidence emerges.

### Other predicted indications (for context)

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Xanthogranulomatous pyelonephritis | 0.9988 | L5 | Plausible activity against *Proteus* and *E. coli*, but definitive treatment is usually nephrectomy; no supporting studies |
| 3 | Uterine inflammatory disease | 0.9988 | L5* | Mechanistically coherent (gonococcus and anaerobe coverage), but no cited study shows ceftizoxime efficacy in this disease |
| 4 | Epiglottitis | 0.9949 | L5 | Spectrum similar to standard third-generation cephalosporins; no studies |
| 5 | Urogenital tuberculosis | 0.9948 | L5 | Not biologically supported (mycobacterial beta-lactamase); no studies |

*The pack lists L4 for this indication, but the retrieved studies do not demonstrate ceftizoxime efficacy in uterine inflammatory disease itself (one is a preclinical hydrogel study, the other a 1988 pelvic inflammatory disease cohort), so it is reported conservatively here.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for Ureaplasma urethritis.

---

## Literature Evidence

Currently no related literature available for Ureaplasma urethritis.

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. None of the licence records include approved indication text.

<!-- review:begin in-lic-20261201s-ceftizoxime-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 18 valid single-ingredient licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-ceftizoxime-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 38466 | Cefticool 1000mg Injection | Vial of 1 Injection | Valid |
| 41380 | Cefizox 500mg Injection | Vial of 1 Injection | Valid |
| 78748 | Eldcef 1gm Injection | Vial of 10 ml Injection | Valid |
| 78749 | Epocelin 1gm Injection | Vial of 1 Injection | Valid |
| 79349 | Eldecet 1gm Injection | Vial of 1 Injection | Valid |
| 83173 | Eldcef 250mg Injection | Vial of 5 ml Injection | Valid |
| 146044 | Megmazix 1gm Injection | Vial of 1 Injection | Valid |
| 179701 | Prozoxime 250mg Injection | Vial of 1 Injection | Valid |
| 202407 | Sporizox Injection | Vial of 1 Injection | Valid |
| 222719 | T Zox 1gm Injection | Vial of 10 ml Injection | Valid |
| 224494 | Trizox 1mg Injection | Vial of 1 Powder for Injection | Valid |
| 225874 | Trizox 250mg Injection | Vial of 1 Powder for Injection | Valid |
| 226829 | Toxicim 1000mg Injection | Vial of 1 Injection | Valid |
| 230404 | Unizox 1gm Injection | Vial of 20 ml Injection | Valid |
| 231575 | Unizox 250mg Injection | Vial of 1 Injection | Valid |
| 235479 | Vosizox Injection | Vial of 1 Injection | Valid |
| 248870 | Zonate 1gm Injection | Vial of 1 gm Injection | Valid |
| 250712 | Zoxiimac Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All products are injectable.

---

<!-- review:begin in-lf-20261225-ceftizoxime-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ceftizoxime the data hold 18 product entries; entries not marked as discontinued: 18; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 11 |
| Pack and dosage form | vial of 1 Powder for Injection | 2 |
| Pack and dosage form | vial of 10 ml Injection | 2 |
| Pack and dosage form | vial of 20 ml Injection | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | vial of 1 gm Injection | 1 |
| Strength (first ingredient only, as recorded) | Ceftizoxime (1gm) | 7 |
| Strength (first ingredient only, as recorded) | Ceftizoxime (1000mg) | 5 |
| Strength (first ingredient only, as recorded) | Ceftizoxime (250mg) | 4 |
| Strength (first ingredient only, as recorded) | Ceftizoxime (1mg) | 1 |
| Strength (first ingredient only, as recorded) | Ceftizoxime (500mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 18 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ceftizoxime-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text)**: the knowledge graph links ceftizoxime with the following conditions as contraindications: kidney disease, pyoureter, blood coagulation disease, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis and congenital prothrombin deficiency.
- **Drug Interactions**: 12 interactions, all rated Moderate:
  - Aminoglycosides: kanamycin, neomycin, streptomycin, amikacin (including liposomal), gentamicin
  - Warfarin
  - Chloramphenicol
  - Picosulfuric acid
  - Ethinylestradiol
  - Mycophenolic acid
  - Pemetrexed

Please refer to the package insert for warnings and label contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no trials or literature behind it, and *Ureaplasma* lacks a cell wall, so a cell-wall-targeting beta-lactam is not expected to work. The high TxGNN score is not backed by biology.

**To proceed, the following is needed:**
- Evidence that ceftizoxime has in vitro or clinical activity against *Ureaplasma* (currently contrary to expectation)
- Package insert warnings and contraindications from Indian licence holders
- Mechanism of action data from DrugBank
- If a urogenital or gynaecological use is of interest, consider uterine inflammatory disease (pelvic inflammatory disease) as a better-grounded research question, which would need prospective comparative data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "There are 18 valid single-ingredient licences." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201019 (ceftizoxime sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201019) |
| 2026-12-25 | Registration facts for India (counted over 18 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

