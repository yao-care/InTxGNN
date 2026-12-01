---
layout: default
title: Aflibercept
parent: Model Prediction Only (L5)
nav_order: 29
evidence_level: L5
indication_count: 1
monitor_inn: "Aflibercept"
predicted_indications: ["esotropia"]
last_modified_at: 2026-11-24
description: "Aflibercept: predicted new indication esotropia (evidence level L5). In India: 1 listed product (1 not discontinued)"
---

# Aflibercept
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Aflibercept: VEGF-A/VEGF-B/PlGF trap → esotropia
{: .text-alpha }

## One-Sentence Summary

Aflibercept is a VEGF-A/VEGF-B/PlGF trap, a biologic that blocks vascular endothelial growth factor signalling.
The TxGNN model predicts it may be relevant to **esotropia**, but this rests on a model prediction only: **0 clinical trials** and **0 publications** were found to support it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | esotropia |
| TxGNN Prediction Score | 0.9938 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Aflibercept traps VEGF-A, VEGF-B and placental growth factor (PlGF), which reduces abnormal blood vessel growth and vascular leakage. This description is based on general knowledge of the drug class. According to the Mechanism of Action section of the US FDA-approved prescribing information for aflibercept: "Vascular endothelial growth factor-A (VEGF-A) and placental growth factor (PlGF) are members of the VEGF family of angiogenic factors that can act as mitogenic, chemotactic, and vascular permeability factors for endothelial cells. VEGF acts via two receptor tyrosine kinases, VEGFR-1 and VEGFR-2, present on the surface of endothelial cells. […] Aflibercept products act as a soluble decoy receptor that binds VEGF - A and PlGF, and thereby can inhibit the binding and activation of these cognate VEGF receptors." ([DailyMed: Pavblu (aflibercept-ayyh) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c61062f3-80ec-4a20-8c28-46e468592a06), label version 2026-10-29; accessed 2026-11-19.)

Esotropia is an eye alignment disorder in which one or both eyes turn inward. It stems from problems in eye muscle control, nerve signalling or refractive and developmental factors, rather than from abnormal blood vessel growth. No plausible direct mechanism links VEGF blockade to esotropia.

The high TxGNN score (0.9938) is a statistical output of the model. It is not evidence of clinical benefit, and no study in the compiled data examines aflibercept in esotropia. The prediction should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72924 | Eylea 40mg/ml Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

Aflibercept is listed in the Indian Medicine Dataset (Eylea 40mg/ml Injection). The Quick Overview and the product table under India Market Information show the current number and status of the product records. It is an injectable product.

<!-- review:begin in-lic-20261201s-aflibercept-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Aflibercept is marketed in India with one valid single-ingredient licence (manufacturer: Bayer Zydus Pharma Pvt Ltd)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-aflibercept-1 -->

## Safety Considerations

- **Drug Interactions**: 78 potential interactions were identified. Major-level examples include deferiprone, samarium (153Sm) lexidronam, adalimumab, baricitinib, certolizumab pegol, cladribine and clozapine. Moderate-level examples include roflumilast, chloramphenicol, zidovudine, azathioprine, anakinra, alemtuzumab and several vaccines.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No clinical trials or publications address aflibercept in esotropia, and there is no plausible mechanistic link between VEGF blockade and an ocular motor alignment disorder. The evidence level is L5.

**To proceed, the following is needed:**
- Preclinical or mechanistic evidence linking VEGF/PlGF signalling to esotropia
- Detailed mechanism of action data
- Package insert warnings and contraindications for safety screening
- Assessment of route compatibility (intravitreal injection) with any proposed use in strabismus

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism of action data is not available in the data compiled for this report, so this description is based on general knowledge of the drug class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Pavblu (aflibercept-ayyh) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c61062f3-80ec-4a20-8c28-46e468592a06) |
| 2026-12-01 | "Aflibercept is marketed in India with one valid single-ingredient licence (manufacturer: B" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

