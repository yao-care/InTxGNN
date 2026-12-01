---
layout: default
title: Insulin Glargine
parent: Model Prediction Only (L5)
nav_order: 437
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Insulin Glargine: predicted new indication Autoimmune oophoritis (evidence level L5). Approved use: Type 2 diabetes mellitus"
monitor_inn: "Insulin glargine"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "pancreatic agenesis", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
---

# Insulin Glargine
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

## Insulin Glargine: From Type 2 Diabetes Mellitus to Autoimmune Oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin glargine is a long-acting basal insulin, originally used to treat type 1 and type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but there are currently **0 clinical trials** and **0 publications** supporting this specific prediction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus (other recorded indications: type 1 diabetes mellitus, diabetic ketoacidosis) |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9988 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

*Note: No approved-indication text was available in the India licence records, so the original indication could not be taken from them.*

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin glargine: "The primary activity of insulin, including insulin glargine products, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810), label version 2026-10-15; accessed 2026-11-19.) Based on known information, insulin glargine is a long-acting insulin analogue used for basal glucose control, and its efficacy in diabetes is well established.

The link to autoimmune oophoritis is most likely indirect. Autoimmune oophoritis often occurs together with autoimmune polyendocrine syndromes, which can include type 1 diabetes. The high score therefore probably reflects proximity in the disease network, not a therapeutic effect of insulin on ovarian autoimmunity. No evidence suggests insulin treats the ovarian condition itself.

Other top-ranked predictions show similar patterns. Several (thiamine-responsive dysfunction syndrome, stiff person syndrome, focal stiff limb syndrome) are linked through a shared diabetes phenotype or anti-GAD autoimmunity. Insulin would only manage comorbid diabetes, not the underlying disease. Localized lipodystrophies are likely confounded by the fact that insulin injection itself can cause lipodystrophy at injection sites. Pancreatic agenesis (rank 6) is mechanistically coherent, since insulin replacement is standard care for the resulting diabetes, but this is arguably an extension of the existing diabetes indication rather than true repurposing.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for autoimmune oophoritis.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25809 | Basalog 100IU/ml Injection | Vial of 3 ml Injection | Valid |
| 25822 | Basalog 100IU/ml Refill Cartridge | Cartridge of 3 ml Solution for Injection | Valid |
| 25823 | Basaglar 100 Units/ml Cartridge | Cartridge of 3 ml Solution for Injection | Valid |
| 25853 | Basugine 100IU/ml Injection | Cartridge of 3 ml Injection | Valid |
| 25921 | Basalog 100IU/ml Injection | Vial of 5 ml Injection | Valid |
| 25951 | Basaglar 100IU/ml Kwikpen | Pre-filled pen of 3 ml Solution for Injection | Valid |
| 25967 | Basalog One 100IU/ml Injection | Pre-filled pen of 3 ml Injection | Valid |
| 26513 | Basalog 100IU/ml Refill Cartridge | Packet of 3 Solution for Injection | Valid |
| 27806 | Basalog 100IU/ml Injection | Prefilled syringe of 3 ml Injection | Valid |
| 94394 | Glaritus 100IU/ml Injection 3ml | Packet of 3 cartriges | Valid |
| 94480 | Glaritus 100IU/ml Injection | Vial of 10 ml Injection | Valid |
| 94852 | Glaritus Dispopen 2 | Pre-filled pen of 3 ml Injection | Valid |
| 95221 | Glarzen 100IU/ml Dispopen 2 | Pre-filled pen of 3 ml Injection | Valid |
| 95282 | Glaritus 100IU/ml Dispopen | Packet of 3 ml Injection | Valid |
| 95528 | Glaritus 100IU/ml Injection | Cartridge of 3 ml Injection | Valid |
| 96782 | Glaritus 40IU/ml Injection | Vial of 10 ml Injection | Valid |
| 120805 | Lantus 100IU/ml Solution for Injection | Cartridge of 3 ml Solution for Injection | Valid |
| 120850 | Lantus 100IU/ml Solution for Injection | Vial of 10 ml Solution for Injection | Valid |
| 214830 | Toujeo 300 U/mL Solostar | Pre-filled pen of 1 Solution for Injection | Valid |
| 214942 | Toujeo 300U/ml Cartridge (1.5ml Each) | Packet of 3 cartriges | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. All are injectable presentations (vials, cartridges, pre-filled pens and syringes).

<!-- review:begin in-lic-20261201p-insulin_glargine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations in total, held by Sanofi India, Wockhardt, Biocon, Lupin and Cipla." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-insulin_glargine-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for safety information.

**Drug Interactions:** The interaction screening identified 352 interacting drugs. Most of the 20 listed are of moderate severity:
- **Other glucose-lowering agents** (metformin, pioglitazone, alogliptin, albiglutide): moderate; additive glucose-lowering effects.
- **Sympathomimetics and bronchodilators** (epinephrine, phenylephrine, pseudoephedrine, salbutamol, formoterol): moderate.
- **Corticosteroids** (hydrocortisone): moderate; topical corticosteroids (hydrocortisone, alclometasone) are minor.
- **Others**: acebutolol, acetazolamide, doxycycline, ethinylestradiol, estradiol, hydrochlorothiazide, alpelisib and ethanol, all moderate.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for autoimmune oophoritis rests on a high model score alone, with no clinical trials or publications and a probable association-based explanation (shared autoimmune and diabetes context) rather than a therapeutic one. Insulin glargine is well established and widely marketed in India for diabetes, but this does not support the new indication.

**To proceed, the following is needed:**
- Evidence that insulin or insulin glargine has a direct benefit in autoimmune oophoritis (preclinical, observational or clinical)
- Mechanism of action data
- Package insert warnings and contraindications for a safety assessment
- A clear separation of true repurposing from management of comorbid diabetes, for example in pancreatic agenesis, where insulin is already standard care for the resulting diabetes
- Route and formulation compatibility assessment for the new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Langlara (insulin glargine-aldy) prescribing information, Lanexa Biologics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5328761e-59d3-ca7a-e063-6394a90ae810) |
| 2026-12-01 | "There are 20 valid single-ingredient registrations in total, held by Sanofi India, Wockhar" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

