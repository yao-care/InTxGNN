---
layout: default
title: Amodiaquine
parent: Model Prediction Only (L5)
nav_order: 55
evidence_level: L5
indication_count: 5
monitor_inn: "Amodiaquine"
drugbank_id: DB00613
predicted_indications: ["pulmonary hypertension", "migraine disorder", "nephrogenic syndrome of inappropriate antidiuresis", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
last_modified_at: 2026-11-24
description: "Amodiaquine: predicted new indication pulmonary hypertension (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Amodiaquine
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

## Amodiaquine: 4-aminoquinoline antimalarial → pulmonary hypertension
{: .text-alpha }

## One-Sentence Summary

Amodiaquine is an oral antimalarial of the 4-aminoquinoline class, currently marketed in India.
The TxGNN model predicts it may be effective for **pulmonary hypertension**, but this is a model prediction only: **no clinical trials and no publications** were found to support it, so it should be treated as a hypothesis.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | pulmonary hypertension |
| TxGNN Prediction Score | 0.9925 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of amodiaquine as: Ferriprotoporphyrin IX inhibitor ([ChEMBL CHEMBL1357648 (amodiaquine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1357648), CC BY-SA 3.0; accessed 2026-12-01.) Based on general knowledge, amodiaquine belongs to the 4-aminoquinoline class of antimalarials. The data compiled for this report contain no mechanistic rationale connecting the drug to pulmonary hypertension.

The relationship between the drug's existing use and pulmonary hypertension cannot be assessed from the available data. The prediction rests solely on the model's score. A high score alone does not show that the drug acts on the pathways involved in pulmonary vascular disease, and no study has tested this. Any mechanistic link would have to be established through further research.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 28083 | Basoquin Suspension | Bottle of 30 ml Suspension | Valid |
| 79388 | Eriquin 200mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for pulmonary hypertension has a high model score but no supporting clinical trials or publications, and no mechanistic rationale is available. Evidence is at the model-prediction-only level (L5).

**To proceed, the following is needed:**
- Mechanism of action data to assess biological plausibility for pulmonary hypertension
- Preclinical or early clinical studies that directly address pulmonary hypertension
- Package insert warnings and contraindications from the Indian licence holders, for safety screening
- Assessment of route and dosage-form compatibility with the needs of the new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1357648 (amodiaquine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1357648) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

