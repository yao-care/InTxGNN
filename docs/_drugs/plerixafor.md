---
layout: default
title: Plerixafor
parent: Model Prediction Only (L5)
nav_order: 682
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Plerixafor"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "bronchitis", "vulvar melanoma (disease)", "myeloid leukemia"]
description: "Plerixafor: predicted new indication CMM7 (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Plerixafor
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Plerixafor: CMM7
{: .text-alpha }

## One-Sentence Summary

Plerixafor is a CXCR4 antagonist, best known as a hematopoietic stem cell mobiliser used with autologous transplantation in multiple myeloma and non-Hodgkin lymphoma.
Currently there are **0 clinical trials** and **0 publications** for this specific subtype, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | CMM7 |
| TxGNN Prediction Score | 0.9934 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Plerixafor blocks the CXCR4 receptor and disrupts the CXCR4/CXCL12 axis. This axis helps myeloma cells home to and stay in the bone marrow, where the protective niche supports their survival. The drug also binds ACKR3, a related chemokine receptor.

Plasma cell myeloma and its indolent form are closely related diseases, so a link through this bone marrow retention mechanism is plausible. Plerixafor is already used in myeloma patients to mobilise stem cells, but that is a supportive-care use, not treatment of the myeloma itself.

The high TxGNN score is probably inflated by the similarity between the new indication and the original one. No trials or publications specific to the indolent subtype were found, so the mechanistic argument has not been tested clinically.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 43149 | Celrixafor Injection | Vial of 1 Injection | Valid |
| 43308 | Celstemx 24mg Injection | Vial of 1.2 ml Injection | Valid |
| 136994 | Mozifor Injection | Vial of 1.2 ml Injection | Valid |
| 142724 | Mostim Injection | Vial of 1.2 ml Injection | Valid |
| 203215 | Stemfor Injection | Vial of 1.2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, plerixafor is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-plerixafor-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-plerixafor-1 -->

---

## Safety Considerations

- **Disease-level cautions flagged in the knowledge graph (not taken from product labelling):** thrombocytopenia, impaired renal function, and leukaemia.

Please refer to the package insert for full warnings, contraindications and drug interaction information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Plerixafor's current myeloma use is supportive (stem cell mobilisation), not disease-modifying, and the high score is likely inflated by similarity to the original indication.

Among the other TxGNN predictions for this drug, **myeloid leukaemia** has much stronger support. It has 25 registered trials (Phase 1 to Phase 2, several completed with 39 to 52 patients) of plerixafor as a chemosensitiser alongside cytarabine-based regimens, and 20 publications. These include a systematic review and Phase 1/2 studies. No Phase 3 or randomised efficacy data exist yet, so that indication reaches only evidence level L2 and is a research question, not a go decision.

**To proceed, the following is needed:**
- Clinical or preclinical data specific to indolent plasma cell myeloma, including disease-modifying (not stem cell mobilisation) endpoints
- Package insert warnings and contraindications from the Indian product labels
- Confirmation of the mechanism of action from a curated drug database
- A review of whether the indolent-myeloma population could tolerate repeated dosing, given the cautions listed above
- For the myeloid leukaemia direction, a randomised evaluation before any recommendation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All five registrations are valid single-ingredient injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

