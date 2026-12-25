---
layout: default
title: Topiroxostat
parent: Model Prediction Only (L5)
nav_order: 849
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Topiroxostat: predicted new indication Hypouricemia, renal (evidence level L5). Approved use: Hyperuricemia, gout"
monitor_inn: "Topiroxostat"
predicted_indications: ["hypouricemia, renal", "hypoxanthine guanine phosphoribosyltransferase partial deficiency", "Lesch-Nyhan syndrome"]
---

# Topiroxostat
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

## Topiroxostat: From Hyperuricemia and Gout to Hypouricemia, Renal
{: .text-alpha }

## One-Sentence Summary

Topiroxostat is a xanthine oxidoreductase (XOR) inhibitor originally used to treat hyperuricemia and gout.
The TxGNN model predicts it may be relevant for **renal hypouricemia**, but the support is thin: **0 clinical trials** and **1 preclinical publication**.
The mechanistic logic is also counterintuitive, since the drug lowers uric acid in a condition where uric acid is already low.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hyperuricemia, gout (approved indication text not available in the India license records) |
| Predicted New Indication | Hypouricemia, renal |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available from the data compiled for this report. Topiroxostat is known as an XOR inhibitor that reduces uric acid production, and its efficacy in hyperuricemia and gout is established.

Renal hypouricemia is a condition in which serum uric acid is already low, typically from loss of function in the urate transporters URAT1 (SLC22A12) or GLUT9. Further urate lowering is therefore mechanistically counterintuitive. It is not a treatment for low urate itself, and it may even add risk.

The only linked publication is a preclinical study in a mouse model of hereditary renal hypouricemia type 1. It suggests XOR inhibitors may suppress exercise-induced acute kidney injury (EIAKI), a known complication of the condition. If the drug has any role, it would be protective against that complication rather than correcting low urate. The high TxGNN score most likely reflects proximity in the knowledge network rather than a true therapeutic rationale.

Two other predictions ranked lower and have no supporting studies:
- **Partial HPRT deficiency (score 0.9925)**: purine salvage failure causes uric acid overproduction, so XOR inhibition is plausible for the hyperuricemic manifestations.
- **Lesch-Nyhan syndrome (score 0.9909)**: XOR inhibition could address the metabolic component, but would not be expected to treat the neurological and behavioral features.

Both carry a risk of xanthine accumulation and xanthine nephropathy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34799437](https://pubmed.ncbi.nlm.nih.gov/34799437/) | 2022 | Preclinical | J Am Soc Nephrol | In a new mouse model of hereditary renal hypouricemia type 1 (high-HPRT-activity Urat1-Uox double knockout), XOR inhibitors suppressed the onset of exercise-induced AKI |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 215038 | Topiroxo 40mg Tablet | Strip of 10 tablets | Valid |
| 215064 | Topiroxo 20mg Tablet | Strip of 10 tablets | Valid |
| 215173 | Toxur 20mg Tablet | Strip of 10 tablets | Valid |
| 215845 | Topimac 40 Tablet | Strip of 10 tablets | Valid |
| 216196 | Topimac 20 Tablet | Strip of 10 tablets | Valid |
| 218637 | Topimac 60 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, topiroxostat is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124b-topiroxostat-1 -->

> **Review correction (2026-12-01)**: Originally stated: "One further registration, Topiroxo 20mg Tablet (215064), is also valid. All 6 registrations are single-ingredient oral products and none is cancelled." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-topiroxostat-1 -->

---

<!-- review:begin in-lf-20261225-topiroxostat-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Topiroxostat the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 6 |
| Strength (first ingredient only, as recorded) | Topiroxostat (20mg) | 3 |
| Strength (first ingredient only, as recorded) | Topiroxostat (40mg) | 2 |
| Strength (first ingredient only, as recorded) | Topiroxostat (60mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-topiroxostat-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Points from the mechanistic analysis worth noting:
- In renal hypouricemia, further urate lowering may increase risk, notably exercise-induced acute kidney injury.
- In HPRT-deficiency conditions, XOR inhibition raises hypoxanthine and xanthine levels, which carries a risk of xanthine nephropathy.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting evidence is one indirect preclinical study, with no clinical trials. The mechanism (lowering urate where it is already low) runs counter to the disease biology, so the high TxGNN score should not be read as a therapeutic signal.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory records, which currently block safety screening
- Detailed mechanism of action data (MOA)
- Confirmatory preclinical or clinical studies on whether XOR inhibition protects against exercise-induced AKI in renal hypouricemia
- A safety assessment of urate lowering and xanthine nephropathy risk in this population
- Approved indication text for the registered products

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

