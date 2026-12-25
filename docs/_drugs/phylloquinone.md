---
layout: default
title: Phylloquinone
parent: Model Prediction Only (L5)
nav_order: 668
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Phylloquinone"
predicted_indications: ["renal tubular acidosis", "hypophosphatemic rickets", "Pendred syndrome", "autosomal recessive nonsyndromic deafness", "leukocyte adhesion deficiency", "Fraser syndrome", "temtamy preaxial brachydactyly syndrome"]
description: "Phylloquinone: predicted new indication Renal tubular acidosis (evidence level L5). In India: 14 listed products (14 not discontinued)"
---

# Phylloquinone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Phylloquinone: Renal tubular acidosis
{: .text-alpha }

## One-Sentence Summary

Phylloquinone (vitamin K1) was originally associated with bone and mineral metabolism conditions such as osteoporosis, hypercalcemia, nephrocalcinosis and congenital prothrombin deficiency.
The TxGNN model predicts it may be effective for **renal tubular acidosis**,
but currently there are **0 clinical trials** and **0 publications** supporting this prediction, so it is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Renal tubular acidosis |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (14 of 14) – CDSCO approval status is not included in this data |
| Number of Listed Products | 14 (valid: 14) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not available in the data compiled for this report. Based on general knowledge, phylloquinone is a cofactor for gamma-glutamyl carboxylase, which activates vitamin K-dependent proteins such as osteocalcin and matrix Gla protein (MGP). MGP inhibits soft-tissue calcification.

There is a plausible but indirect connection to renal tubular acidosis: nephrocalcinosis, which is already among phylloquinone's associated conditions, is a common complication of distal renal tubular acidosis. However, vitamin K has no known effect on the underlying acid-base transport defect. The very high TxGNN score most likely reflects network proximity to the existing calcium and phosphate-related indications rather than a true therapeutic mechanism.

Other lower-ranked predictions show the same pattern, with weak or no mechanistic support:

| Rank | Predicted Disease | Score | Assessment |
|------|------|------|------|
| 2 | Hypophosphatemic rickets | 0.9967 | Indirect bone-mineral link; the main defect (FGF23-mediated phosphate wasting) is not addressed by vitamin K |
| 3 | Pendred syndrome | 0.9956 | No clear mechanism; likely a network artifact |
| 4 | Autosomal recessive nonsyndromic deafness | 0.9951 | No plausible mechanism |
| 6 | Leukocyte adhesion deficiency | 0.9947 | Weak and indirect; bleeding defect is not vitamin K-responsive |
| 8 | Fraser syndrome | 0.9922 | No mechanistic rationale |
| 9 | Temtamy preaxial brachydactyly syndrome | 0.9908 | Very indirect skeletal-development association |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

In the Indian Medicine Dataset, phylloquinone is recorded as injections and oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not listed for these products.

<!-- review:begin in-lic-20261201s-phylloquinone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Phylloquinone has 14 valid single-ingredient registrations in India and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-phylloquinone-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 99329 | Govit-K Injection | Ampoule of 0.5 ml Injection | Valid |
| 107976 | Injek 1mg Injection | Vial of 1 ml Injection | Valid |
| 108183 | Injek 10mg Injection | Vial of 1 ml Injection | Valid |
| 115761 | Kenadion 1mg Injection 0.5 ml | Vial of 1 Injection | Valid |
| 115805 | K-Win 10mg Injection | Vial of 1 ml Injection | Valid |
| 116164 | Kenadion 1mg Tablet | Strip of 10 tablets | Valid |
| 116181 | Kip 1mg Injection | Vial of 1 ml Injection | Valid |
| 116313 | Kip 10mg Injection | Vial of 1 ml Injection | Valid |
| 117225 | Kvi 1mg Injection | Vial of 1 ml Injection | Valid |
| 177989 | Phyto K1 5mg Tablet | Strip of 10 tablets | Valid |
| 179936 | Phyto K1 1mg Injection | Vial of 1 ml Injection | Valid |
| 233285 | Vit K 1mg Injection | Vial of 0.5 ml Injection | Valid |
| 237326 | Vitadione 10mg Injection | Vial of 1 ml Injection | Valid |
| 242409 | Weldion 1mg Injection | Vial of 0.5 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

Available routes include both injectable and oral (tablet) forms.

<!-- review:begin in-lf-20261225-phylloquinone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Phylloquinone the data hold 14 product entries; entries not marked as discontinued: 14; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 8 |
| Pack and dosage form | vial of 0.5 ml Injection | 2 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | ampoule of 0.5 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Phytomenadione (1mg) | 9 |
| Strength (first ingredient only, as recorded) | Phytomenadione (10mg) | 4 |
| Strength (first ingredient only, as recorded) | Phytomenadione (5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 14 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-phylloquinone-1 -->

## Safety Considerations

No package insert warnings or contraindications are available in the data compiled for this report. Please refer to the package insert for safety information.

- **Disease contraindications from the knowledge graph** (these are graph associations, not label text): kidney disease, sarcoidosis, diabetes mellitus, diabetic ketoacidosis, hyperparathyroidism, hypercalcemia, nephrocalcinosis, nephrolithiasis, hyperphosphatemia, hypervitaminosis, prostate cancer, female breast carcinoma, cervical cancer, endometrial cancer, lytic metastatic bone lesions, and others. Several of these overlap with renal and mineral disorders relevant to the predicted indication, so they warrant careful review.
- **Drug Interactions**: 152 interactions were identified. The ones listed in the compiled data include:
  - Minor: mineral oil, orlistat (both may reduce absorption of fat-soluble vitamins)
  - Severity not classified: pantoprazole, omeprazole, lansoprazole, famotidine, morphine, epinephrine, amphotericin B, hydrocortisone, prednisone, loperamide, ondansetron, metronidazole, aspirin, sucralfate, vancomycin, lactulose, simvastatin, nystatin

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no registered clinical trials or publications (Evidence Level L5). The mechanistic link to renal tubular acidosis is indirect, since vitamin K does not act on the acid-base transport defect. Safety data from package inserts are also missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India products, which are a blocking gap for safety screening
- Detailed mechanism of action data from DrugBank
- A literature and trial search specific to vitamin K in renal tubular acidosis, especially its effect on nephrocalcinosis
- Review of the knowledge-graph contraindications (kidney disease, hypercalcemia, nephrocalcinosis) against the target population
- Assessment of similarity to the original indications and of route compatibility

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Phylloquinone has 14 valid single-ingredient registrations in India and none cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 14 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

