---
layout: default
title: Buserelin
parent: Model Prediction Only (L5)
nav_order: 124
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Buserelin: predicted new indication hypertrichosis (evidence level L5). Approved use: Prostate cancer"
monitor_inn: "Buserelin"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality"]
---

# Buserelin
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

## Buserelin: From Prostate Cancer to hypertrichosis
{: .text-alpha }

## One-Sentence Summary

Buserelin is a GnRH (gonadotropin-releasing hormone) agonist peptide, used to treat prostate cancer.
The TxGNN model predicts it may be effective for **hypertrichosis**, but only **0 clinical trials** and **1 publication** (a Cantu syndrome case report that does not describe buserelin treatment) are available, so the prediction rests almost entirely on the model.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Prostate cancer (from pharmacology data; the approved indication text in the India licences is blank) |
| Predicted New Indication | Hypertrichosis |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of buserelin as: Gonadotropin-releasing hormone receptor agonist ([ChEMBL CHEMBL2110824 (buserelin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2110824), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, buserelin is a GnRH agonist that acts on the GnRH receptor (GNRHR). With continued use it suppresses the pituitary-gonadal axis and lowers sex steroid levels, which is the basis of its use in prostate cancer.

By lowering sex steroids and, indirectly, androgens, buserelin could plausibly reduce androgen-driven excess hair growth (hirsutism). However, generalized or congenital hypertrichosis is not androgen-dependent, so the mechanistic link is weak.

The only publication retrieved concerns Cantu syndrome, a condition that features hypertrichosis and hypopituitarism. It discusses endocrine monitoring and does not report buserelin treatment. The very high TxGNN score is a model prediction, not clinical evidence.

Other predicted indications (Ambras type hypertrichosis universalis congenita, malformation syndromes with dental or periodontal involvement, Dandy-Walker malformation syndromes, and isolated genetic hair shaft abnormalities) have no trials or literature and no plausible GnRH-related mechanism. Their scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31743099](https://pubmed.ncbi.nlm.nih.gov/31743099/) | 2019 | Review | Endocrinology, Diabetes & Metabolism Case Reports | Cantu syndrome (hypertrichosis with cardiac and skeletal anomalies) case with multiple pituitary hormone deficiencies; supports endocrine monitoring. No buserelin treatment reported. |

Currently no clinical trials are registered for this prediction.

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 27449 | Busarlin 0.5mg Injection | Vial of 1 ml Injection | Valid |
| 28043 | Busarlin 7mg Injection | Vial of 7 ml Injection | Valid |
| 31264 | Busag 0.5mg Injection | Vial of 1 Injection | Valid |
| 31391 | Busag 5mg Injection | Vial of 1 Injection | Valid |
| 94767 | Gynarich Injection | Vial of 2.5 ml Injection | Valid |
| 207368 | Supradopin 0.5mg Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All licences are single-ingredient injectables from Intas Pharmaceuticals, Serum Institute of India, and Zydus Cadila.

<!-- review:begin in-lic-20261124b-buserelin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A sixth licence (94767, Gynarich Injection, vial of 2.5 ml) is also valid. All six are single-ingredient injectables from Intas Pharmaceuticals, Serum Institute of India, and Zydus Cadila." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-buserelin-1 -->

---

<!-- review:begin in-lf-20261225-buserelin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Buserelin the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 2 |
| Pack and dosage form | vial of 1 Injection | 2 |
| Pack and dosage form | vial of 7 ml Injection | 1 |
| Pack and dosage form | vial of 2.5 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Buserelin (0.5mg) | 3 |
| Strength (first ingredient only, as recorded) | Buserelin (5mg) | 1 |
| Strength (first ingredient only, as recorded) | Buserelin (7mg) | 1 |
| Strength (first ingredient only, as recorded) | Buserelin (4mcg/ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-buserelin-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no supporting trials, and the single publication does not involve buserelin. The mechanistic link is weak because congenital hypertrichosis is not driven by androgen or gonadal signaling.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator, which are required before any safety screening
- Detailed mechanism of action data (for example from DrugBank)
- Evidence that buserelin or other GnRH agonists have been used in hypertrichosis, or a clearer subtype (such as androgen-driven hirsutism) where the mechanism applies
- Approved indication text for the India licences, to confirm the original indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled records" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2110824 (buserelin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2110824) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

