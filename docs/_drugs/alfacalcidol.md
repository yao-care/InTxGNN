---
layout: default
title: Alfacalcidol
parent: Model Prediction Only (L5)
nav_order: 32
evidence_level: L5
indication_count: 3
monitor_inn: "Alfacalcidol"
predicted_indications: ["craniofacial conodysplasia", "acromesomelic dysplasia, Campailla Martinelli type", "renal tubular acidosis"]
last_modified_at: 2026-11-24
description: "Alfacalcidol: predicted new indication Craniofacial conodysplasia (evidence level L5). Approved use: Hyperparathyroidism, osteitis fibrosa, hypoparathyroidism…"
---

# Alfacalcidol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Alfacalcidol: From Hyperparathyroidism to Craniofacial Conodysplasia
{: .text-alpha }

## One-Sentence Summary

Alfacalcidol is an active vitamin D analog.
The TxGNN model's top prediction is **craniofacial conodysplasia**, but **no clinical trials and no publications** support it. The best-supported lead among the predictions is **renal tubular acidosis**, which has **5 case reports** and no trials.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hyperparathyroidism, osteitis fibrosa, hypoparathyroidism, renal osteodystrophy (relations recorded in the knowledge graph; the local licence records contain no indication text) |
| Predicted New Indication | Craniofacial conodysplasia |
| TxGNN Prediction Score | 0.9955 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of alfacalcidol as: Vitamin D receptor agonist ([ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669), CC BY-SA 3.0; accessed 2026-11-19.) Alfacalcidol is known as 1-alpha-hydroxycholecalciferol, an active vitamin D analog that acts on calcium and phosphate balance and bone mineralization.

The link to craniofacial conodysplasia, a rare skeletal dysplasia, is plausible only through general bone metabolism. No specific evidence supports it, and the prediction rests on the TxGNN model (deep learning) score alone, which may reflect similarities the model learned between related diseases, not biological evidence. The same applies to the second-ranked prediction, acromesomelic dysplasia (Campailla-Martinelli type, score 0.9953). That condition is a genetic disorder that typically involves growth-factor signaling, and vitamin D analog therapy has no established mechanism to correct such a defect, so its rationale is weak.

The third-ranked prediction, **renal tubular acidosis** (score 0.9927), is more biologically coherent. Chronic acidosis and phosphate wasting in this condition can cause osteomalacia and impaired vitamin D activation. Alfacalcidol supplies active vitamin D without needing renal activation, which may help bone mineralization. It would act on the secondary bone disease and not on the tubular acidification defect itself.

## Clinical Trial Evidence

Currently no related clinical trials registered for craniofacial conodysplasia, nor for the other two predicted diseases.

## Literature Evidence

No literature is available for craniofacial conodysplasia. For the third-ranked prediction, renal tubular acidosis, the data compiled for this report include five case reports, listed below for reference. They do not study the top-ranked disease.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22740247](https://pubmed.ncbi.nlm.nih.gov/22740247/) | 2013 | Case report | Modern Rheumatology | Osteomalacia from RTA with Sjögren's syndrome treated with sodium bicarbonate, risedronate, alfacalcidol and prednisolone. Bone density normalized by 24 months |
| [33398781](https://pubmed.ncbi.nlm.nih.gov/33398781/) | 2021 | Case report | CEN Case Reports | Osteomalacia from atypical RTA with vitamin D deficiency, in a patient previously on active vitamin D |
| [28509074](https://pubmed.ncbi.nlm.nih.gov/28509074/) | 2012 | Case report and review | CEN Case Reports | Osteomalacia secondary to distal RTA due to Sjögren's syndrome |
| [11518137](https://pubmed.ncbi.nlm.nih.gov/11518137/) | 2001 | Case report | Internal Medicine | Rapid osteomalacia improvement in a patient with Sjögren's syndrome, rheumatoid arthritis and RTA type 1, treated with alkali and an alfacalcidol-containing regimen |
| [36412607](https://pubmed.ncbi.nlm.nih.gov/36412607/) | 2023 | Case report and review | Kidney & Blood Pressure Research | Severe hypophosphatemia, Fanconi's syndrome and distal RTA related to zoledronic acid |

In these reports alfacalcidol was used together with alkali therapy and other treatments, so its individual contribution cannot be separated.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 328 | Alphadol 0.25mcg Capsule | Strip of 10 soft gelatin capsules | Valid |
| 1308 | Alphadol 0.5mcg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 2235 | Alphadol-C Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 2489 | Alphadol 1mcg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 64293 | Decalcid 0.25mcg Tablet | Strip of 10 tablets | Valid |
| 235436 | Vitalpha Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All licences are for oral single-ingredient products.

<!-- review:begin in-lic-20261124b-alfacalcidol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A sixth licence (235436, Vitalpha Soft Gelatin Capsule) is also valid. All six are oral single-ingredient products." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-alfacalcidol-1 -->

<!-- review:begin in-lf-20261225-alfacalcidol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Alfacalcidol the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 soft gelatin capsules | 5 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Strength (first ingredient only, as recorded) | Alfacalcidol (0.25mcg) | 4 |
| Strength (first ingredient only, as recorded) | Alfacalcidol (0.5mcg) | 1 |
| Strength (first ingredient only, as recorded) | Alfacalcidol (1mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-alfacalcidol-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, craniofacial conodysplasia, rests only on a model score, with no trials or publications, so the evidence level is L5. The only supporting literature concerns renal tubular acidosis, and it consists of case reports in which alfacalcidol was combined with other treatments. That is a research question and not a basis for advancing the top prediction.

**To proceed, the following is needed:**
- Mechanism of action data for alfacalcidol
- Package insert warnings and contraindications from the licence holders, since no safety data are available
- Any published or registered studies on craniofacial conodysplasia, or a decision to prioritize renal tubular acidosis for a structured literature review or controlled study
- Confirmation of the approved indication text for the Indian licences

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

