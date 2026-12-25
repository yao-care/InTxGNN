---
layout: default
title: Pefloxacin
parent: Model Prediction Only (L5)
nav_order: 650
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Pefloxacin: predicted new indication Heart conduction disease (evidence level L5). Approved use: Not stated in the licence data (fluoroquinolone antibacterial)"
monitor_inn: "Pefloxacin"
drugbank_id: DB00487
predicted_indications: ["heart conduction disease", "heart neoplasm", "heart valve disease", "congenital anomaly of ventricular septum", "pericardium disease", "myocardial rupture", "carcinoid heart disease", "heart aneurysm", "cardiac anomalies-heterotaxy syndrome", "cor biloculare"]
---

# Pefloxacin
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

## Pefloxacin: From Bacterial Infection (Fluoroquinolone Antibacterial) to Heart Conduction Disease
{: .text-alpha }

## One-Sentence Summary

Pefloxacin is a fluoroquinolone antibacterial marketed in India, and the data compiled for this report do not list a specific approved indication.
The TxGNN model predicts it may be effective for **heart conduction disease**, but **no clinical trials and no publications** support this prediction.
The prediction is model output only, and known fluoroquinolone safety signals point in the opposite direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data (fluoroquinolone antibacterial) |
| Predicted New Indication | Heart conduction disease |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (12 of 12) – CDSCO approval status is not included in this data |
| Number of Listed Products | 12 (valid: 12) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the data compiled for this report. Pefloxacin belongs to the fluoroquinolone class, which inhibits bacterial DNA gyrase and topoisomerase IV. This is an antibacterial mechanism with no recognised role in cardiac conduction.

The prediction therefore appears weak. Fluoroquinolones are known to block the hERG potassium channel and can prolong the QT interval, so they may cause or worsen conduction abnormalities rather than treat them. The high score comes from the TxGNN model (deep learning) and most likely reflects similarities the model learned between related diseases, not biological evidence of a real therapeutic link.

The other top-ranked predictions (all cardiac conditions, scores 0.9985 to 0.9990) show the same pattern: heart neoplasm, heart valve disease, congenital ventricular septal anomaly, pericardium disease, heart aneurysm, cor biloculare, carcinoid heart disease, myocardial rupture, and cardiac anomalies-heterotaxy syndrome. Most are structural or congenital conditions that an antibiotic cannot plausibly treat. For heart aneurysm, regulatory safety warnings link fluoroquinolones to a higher risk of aortic aneurysm and dissection, which conflicts with the predicted direction.

Only two of these predictions have any literature, and neither supports a therapeutic use:
- **Heart valve disease:** a 2000 rabbit study of pefloxacin and other quinolones in experimental *Pseudomonas aeruginosa* endocarditis. It is preclinical and relevant only to infective valve disease (L4).
- **Pericardium disease:** a 1995 Italian nocardiosis case series, indirect and incidental (L4).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for the predicted indication (heart conduction disease).

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 46811 | Cylox 400mg Tablet | Strip of 10 tablets | Valid |
| 92289 | Floxaquin P 400mg Tablet | Strip of 4 tablets | Valid |
| 111724 | Ifipef 400mg Tablet | Strip of 4 tablets | Valid |
| 176041 | Pelox 400mg Tablet | Strip of 10 tablets | Valid |
| 178191 | Plx 400mg Tablet | Strip of 10 tablets | Valid |
| 178482 | Pebact 400mg Tablet | Strip of 10 tablets | Valid |
| 180583 | Peflo 400mg Tablet | Strip of 10 tablets | Valid |
| 180984 | Pef 400mg Tablet | Strip of 10 tablets | Valid |
| 181664 | Pefocin 400mg Tablet | Strip of 10 tablets | Valid |
| 181774 | Pif 400mg Tablet | Strip of 4 tablets | Valid |
| 183157 | Qucin 400mg Tablet | Strip of 10 tablets | Valid |
| 183629 | Qucin 400mg Infusion | Bottle of 100 ml Infusion | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, pefloxacin is recorded as oral tablets and an intravenous infusion. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-pefloxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twelve valid single-ingredient registrations are on record in total, covering oral tablets and one intravenous infusion." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-pefloxacin-1 -->

---

<!-- review:begin in-lf-20261225-pefloxacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pefloxacin the data hold 12 product entries; entries not marked as discontinued: 12; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | strip of 4 tablets | 3 |
| Pack and dosage form | bottle of 100 ml Infusion | 1 |
| Strength (first ingredient only, as recorded) | Pefloxacin (400mg) | 12 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 12 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pefloxacin-1 -->

## Safety Considerations

- **Class-level cardiac risks (from known fluoroquinolone safety information, not from the compiled data):** QT prolongation via hERG blockade, and a regulatory warning for aortic aneurysm and dissection.
- **Tendon toxicity:** fluoroquinolones are associated with tendinopathy and tendon rupture, as illustrated by a 2021 case report with ciprofloxacin.

Please refer to the package insert for further safety information, including contraindications and drug interactions.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone (L5), with no trials or supporting literature. The proposed mechanism is biologically implausible, and known fluoroquinolone cardiac safety signals suggest potential harm in cardiac patients.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator or manufacturer, which are currently missing and block safety screening
- Mechanism of action data from DrugBank
- A cardiac safety review (QT prolongation, arrhythmia, aortic aneurysm) before any cardiac indication is considered
- Any direct clinical or mechanistic evidence for a conduction-disease benefit; otherwise, deprioritise this candidate

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Twelve valid single-ingredient registrations are on record in total, covering oral tablets" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 12 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

