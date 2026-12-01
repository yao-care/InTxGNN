---
layout: default
title: Sodium Acetate
parent: Model Prediction Only (L5)
nav_order: 777
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sodium Acetate: predicted new indication Congenital prothrombin deficiency (evidence level L5). Approved use: No approved indication text available in the registration data"
monitor_inn: "Sodium acetate"
predicted_indications: ["congenital prothrombin deficiency", "epiglottitis", "urinary tract infection (disease)", "sclerosing cholangitis", "Ureaplasma urethritis", "gonococcal urethritis", "dyspepsia", "uterine inflammatory disease", "gastroparesis (disease)", "xanthogranulomatous pyelonephritis"]
---

# Sodium Acetate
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

## Sodium Acetate: From an Electrolyte and Alkalinizing Agent to Congenital Prothrombin Deficiency
{: .text-alpha }

## One-Sentence Summary

Sodium acetate is an electrolyte and alkalinizing agent, supplying sodium and an acetate/bicarbonate source, and it is listed in the Indian Medicine Dataset as an infusion product.
The TxGNN model predicts it may be effective for **congenital prothrombin deficiency**, but this is a model prediction only, with **no clinical trials** and **no publications** supporting it.
Overall evidence is very weak, and the prediction currently looks like a network artifact.

<!-- review:begin in-lic-20261201s-sodium_acetate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sodium acetate is an electrolyte and alkalinizing agent, supplying sodium and an acetate/bicarbonate source, and it is marketed in India as an infusion product." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-sodium_acetate-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | No approved indication text available in the registration data |
| Predicted New Indication | Congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, sodium acetate is an electrolyte replenisher and alkalinizing agent. It supplies sodium and acetate, which the body converts to bicarbonate.

Congenital prothrombin deficiency is a rare inherited bleeding disorder caused by missing or defective coagulation factor II. Sodium acetate has no known role in the synthesis or function of factor II, so no plausible mechanistic link can be identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not backed by clinical or literature evidence.

Other predictions in the top 10 (for example epiglottitis, urinary tract infection, sclerosing cholangitis, Ureaplasma and gonococcal urethritis, uterine inflammatory disease and xanthogranulomatous pyelonephritis) show the same pattern. None has a supportable mechanism or clinical evidence. For dyspepsia and gastroparesis, the retrieved papers only concern gastric emptying tests that use 13C-labelled acetate as a diagnostic tracer. They do not show a therapeutic effect of sodium acetate.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 202754 | Sodium Lactate 5% Infusion | Bottle of 500 ml Infusion | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these are graph-derived disease associations, not label text): kidney disease (including chronic kidney disease, chronic renal failure and end-stage renal failure), anuria, nephrolithiasis, nephrocalcinosis, acute urate nephropathy, hypercalcemia (including humoral hypercalcemia of malignancy), sarcoidosis, heart disease and cardiovascular disease, atrioventricular block, ventricular fibrillation, digitalis poisoning, hyperkalemic periodic paralysis, hypoaldosteronism, myotonia congenita, phenylketonuria and other phenylalanine metabolism disorders, and phosphorus metabolism disease.
- **Drug Interactions**: 30 interactions were identified in total; the 20 detailed in the compiled data are mostly Moderate or Minor.
  - **Moderate:** doxycycline, tetracycline, minocycline, acetylsalicylic acid, choline salicylate, ephedrine, pseudoephedrine, amphetamine, dextroamphetamine, benzphetamine, methenamine
  - **Minor:** sulfonylureas (chlorpropamide, tolazamide, glipizide, glyburide, acetohexamide, tolbutamide), memantine, methotrexate

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or relevant literature, no plausible mechanism, and no approved indication text in the registration data. The graph-derived contraindications involving kidney and cardiac disease add further caution.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source, which is currently a blocking gap for safety screening
- Mechanism of action data from DrugBank to allow a proper mechanistic-link analysis
- Any preclinical or clinical evidence linking acetate to coagulation factor II biology
- Reassessment of whether lower-ranked predictions (for example urinary alkalinization in urinary tract infection) merit evaluation, given that none currently has supporting evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Sodium acetate is an electrolyte and alkalinizing agent, supplying sodium and an acetate/b" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

