---
layout: default
title: Tulobuterol
parent: Model Prediction Only (L5)
nav_order: 873
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Tulobuterol"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
description: "Tulobuterol: predicted new indication Respiratory malformation (evidence level L5). In India: 9 listed products (9 not discontinued)"
---

# Tulobuterol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Tulobuterol: Respiratory malformation
{: .text-alpha }

## One-Sentence Summary

Tulobuterol is a beta-2 adrenergic agonist bronchodilator, marketed in India as a transdermal patch.
The TxGNN model predicts it may be effective for **respiratory malformation**, but **no clinical trials** and only **1 publication** (a pediatric asthma study that does not address malformation) are available, so this prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Respiratory malformation |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not available. Tulobuterol belongs to the beta-2 agonist class, which relaxes airway smooth muscle and produces bronchodilation.

No mechanistic rationale links beta-2 agonism to correcting structural respiratory malformations. Bronchodilation can relieve airflow limitation, but it cannot repair a developmental structural defect. The only literature item is a 1986 pediatric asthma study, which concerns asthma, not malformation. The prediction therefore appears to reflect shared respiratory-disease associations in the model rather than a demonstrated pharmacological link. It should be read as a computational hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2876923](https://pubmed.ncbi.nlm.nih.gov/2876923/) | 1986 | Clinical study | The Journal of International Medical Research | Dose-ranging and comparative study of tulobuterol syrup versus terbutaline in asthmatic children. Tulobuterol showed rapid and prolonged bronchodilation. It did not study respiratory malformation. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 215499 | Tuloplast 0.5 Transdermal Patch | Packet of 14 transdermal patches | Valid |
| 216857 | Tuloplast 1 Transdermal Patch | Packet of 14 transdermal patches | Valid |
| 216894 | Tuloplast 2 Transdermal Patch | Packet of 14 transdermal patches | Valid |
| 217994 | Tulomax 1.0 Transdermal Patch | Packet of 1 Patch | Valid |
| 218159 | Tulomax 0.5 Transdermal Patch | Packet of 1 Patch | Valid |
| 218169 | Tulo-Touch 2mg Patch | Box of 14 patches | Valid |
| 219028 | Tulomax 2.0 Transdermal Patch | Packet of 1 Patch | Valid |
| 219840 | Tulo-Touch 0.5mg Patch | Box of 14 patches | Valid |
| 221186 | Tulo-Touch 1mg Patch | Box of 14 patches | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, tulobuterol is recorded as transdermal patches. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-tulobuterol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 9 single-ingredient licences are valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-tulobuterol-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trial or publication studies respiratory malformation, and there is no plausible mechanism by which a bronchodilator would correct a structural malformation. The score is a computational prediction only.

**To proceed, the following is needed:**
- Mechanism-based justification for use in respiratory malformation
- Disease-specific preclinical or clinical evidence
- Package insert safety data (warnings, contraindications) for the marketed patches
- Confirmation that the patch formulation suits the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All 9 single-ingredient licences are valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

