---
layout: default
title: Treosulfan
parent: Model Prediction Only (L5)
nav_order: 859
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Treosulfan"
predicted_indications: ["diabetic cataract"]
description: "Treosulfan: predicted new indication Diabetic cataract (evidence level L5). In India: 1 listed product (1 not discontinued)"
---

# Treosulfan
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

## Treosulfan: Diabetic cataract
{: .text-alpha }

## One-Sentence Summary

Treosulfan is an alkylating agent listed in the Indian Medicine Dataset as an injectable. The TxGNN model predicts it may be effective for **diabetic cataract**, but this is a computational prediction only, with **0 clinical trials** and **0 publications** supporting it.

<!-- review:begin in-lic-20261201s-treosulfan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Treosulfan is an alkylating agent marketed in India as an injectable." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-treosulfan-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Diabetic cataract |
| TxGNN Prediction Score | 0.9901 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for treosulfan: "Treosulfan is an alkylating agent. DNA alkylation is thought to be responsible for the cytotoxic activities of treosulfan. Treosulfan showed hematopoietic stem cell depleting activity as well as immunosuppressive and antitumor activity in mouse models of leukemia." ([DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f), label version 2025-01-31; accessed 2026-11-19.) Treosulfan is a bifunctional alkylating agent: a prodrug that converts to epoxide intermediates which cross-link DNA. It is generally used in conditioning regimens before hematopoietic stem cell transplantation. This general description comes from background knowledge, not from the data compiled for this report.

A plausible mechanistic link to diabetic cataract cannot be established. Diabetic cataract is driven by polyol pathway activation, glycation and oxidative stress in the lens. DNA alkylation does not address these processes.

There is also a safety concern. Cataract is a known risk after conditioning regimens and with related alkylators such as busulfan, so lens toxicity could work against any benefit.

Other top-ranked predictions are:

None has trial or literature support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 74934 | Emtreo Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent) |
| Myelosuppression Risk | High (profound myelosuppression is expected at conditioning doses; please confirm against the package insert) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential, liver and renal function |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Safety Considerations

Please refer to the package insert for safety information.

No drug interaction records were found. Lens toxicity is a theoretical concern for alkylating agents and should be assessed before any ophthalmic repurposing.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no clinical trials, no literature and no supported mechanism. A systemic cytotoxic agent also has an unfavorable benefit-risk balance for cataract and diabetic eye disease, which are managed with surgery, anti-VEGF therapy and laser.

**To proceed, the following is needed:**
- Package insert warnings and contraindications (a blocking gap for safety screening)
- Mechanism of action data, to test any biological link to lens or retinal disease
- Preclinical evidence of benefit, and a review of lens toxicity
- A feasibility assessment of a local ocular route, since only an injectable form is registered in India

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Grafapex (treosulfan) prescribing information, Medexus Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d06b03c-17aa-0492-e063-6294a90abd8f) |
| 2026-12-01 | "Treosulfan is an alkylating agent marketed in India as an injectable." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

