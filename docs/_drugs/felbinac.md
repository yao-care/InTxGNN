---
layout: default
title: Felbinac
parent: Model Prediction Only (L5)
nav_order: 341
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Felbinac"
predicted_indications: ["brachyolmia-amelogenesis imperfecta syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "rheumatoid nodulosis", "combined immunodeficiency due to moesin deficiency", "rheumatoid factor-positive polyarticular juvenile idiopathic arthritis", "juvenile idiopathic arthritis"]
description: "Felbinac: predicted new indication Brachyolmia-amelogenesis imperfecta syndrome (evidence level L5). In India: 1 listed product (1 not discontinued)"
---

# Felbinac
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

## Felbinac: Brachyolmia-amelogenesis imperfecta syndrome
{: .text-alpha }

## One-Sentence Summary

Felbinac is a topical NSAID (non-steroidal anti-inflammatory drug) originally used for osteoarthritis and related joint conditions.
The TxGNN model predicts it may be effective for **brachyolmia-amelogenesis imperfecta syndrome**,
but there are currently **0 clinical trials** and **0 publications** supporting this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Brachyolmia-amelogenesis imperfecta syndrome |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not available in the data compiled for this report. Felbinac is known to be a topical NSAID that acts through COX inhibition, and its role in osteoarthritis is symptomatic relief of pain and inflammation.

Brachyolmia-amelogenesis imperfecta syndrome is a rare genetic skeletal and dental disorder, associated with LTBP3 variants that affect TGF-beta signalling. COX inhibition is not expected to act on this pathway, so no mechanistic link has been established. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or pharmacological rationale.

Other top-ranked predictions show the same pattern. Several are genetic skeletal conditions with no plausible NSAID target (acromesomelic dysplasia Hunter-Thompson type, brachyolmia, myosclerosis, combined immunodeficiency due to moesin deficiency). The more plausible ones are inflammatory joint diseases where NSAIDs give symptomatic relief only: spondyloarthropathy susceptibility, rheumatoid nodulosis, juvenile idiopathic arthritis and its RF-positive polyarticular subtype, and pseudoachondroplasia (where early joint pain and osteoarthritis occur). None has felbinac-specific evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 88988 | Felbimax Gel | Tube of 30 gm Gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, felbinac is recorded as a topical gel (Felbimax Gel). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-felbinac-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Felbinac is available in India only as a topical gel." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-felbinac-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

No drug interactions were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or publications, and no mechanistic link between COX inhibition and the underlying biology of this genetic syndrome. A topical NSAID is also unlikely to be useful for a skeletal and dental disorder.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma source (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- Any preclinical or clinical evidence linking felbinac to this syndrome
- Route-compatibility and disease-similarity assessments, which are still pending
- If a repurposing direction is wanted, consider the more plausible symptomatic candidates (spondyloarthropathy, juvenile idiopathic arthritis) for literature review first, with pediatric safety and dosing established for the JIA subtypes

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Felbinac is available in India only as a topical gel." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

