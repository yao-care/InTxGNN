---
layout: default
title: Carbimazole
parent: Model Prediction Only (L5)
nav_order: 145
evidence_level: L5
indication_count: 2
monitor_inn: "Carbimazole"
predicted_indications: ["resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "hyperthyroxinemia"]
last_modified_at: 2026-11-24
description: "Carbimazole: predicted new indication resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta (evidence level L5). In India: 19 listed products (19 not discontinued)"
---

# Carbimazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Carbimazole: Antithyroid thionamide prodrug (methimazole) → resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta
{: .text-alpha }

## One-Sentence Summary

Carbimazole is an antithyroid drug that is converted in the body to methimazole and lowers thyroid hormone production.
The TxGNN model predicts it may be useful for **resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta**, but there are **no clinical trials** and only **1 case report** on this disease, so the evidence is model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (19 of 19) – CDSCO approval status is not included in this data |
| Number of Listed Products | 19 (valid: 19) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of carbimazole as: Thyroid peroxidase inhibitor ([ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102), CC BY-SA 3.0; accessed 2026-11-19.) Carbimazole is known as a prodrug of methimazole, which inhibits thyroid peroxidase and reduces thyroid hormone synthesis.

In resistance to thyroid hormone caused by THRB mutations, tissues respond poorly to T3. Circulating T4 and T3 are high while TSH is not suppressed. The model likely scored this disease highly because its biochemistry (high free T4) resembles hyperthyroid states.

The mechanistic link is weak, and the approach could be counterproductive. Lowering hormone levels with an antithyroid drug would tend to raise TSH further, promote thyroid enlargement, and could worsen hypothyroidism in the already resistant tissues. The high score should therefore be read as network proximity, not as a therapeutic rationale.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [24165508](https://pubmed.ncbi.nlm.nih.gov/24165508/) | 2013 | Case report / differential diagnosis | BMJ Case Reports | A young man had been labelled hyperthyroid for 10 years, with persistently high free T4 and non-suppressed TSH, and was treated intermittently with carbimazole. The report discusses how to distinguish this pattern from true hyperthyroidism. It does not show that carbimazole benefits resistance to thyroid hormone. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 522 | Anti-Thyrox 10 Tablet | Bottle of 100 tablets | Valid |
| 813 | Anti-Thyrox 5 Tablet | Bottle of 100 tablets | Valid |
| 1021 | Anti-Thyrox 20 Tablet | Bottle of 100 tablets | Valid |
| 35454 | Carmazole 10mg Tablet | Bottle of 60 tablets | Valid |
| 38059 | Carkozom 10 Tablet | Bottle of 100 tablets | Valid |
| 39837 | Carmazole 5mg Tablet | Bottle of 60 tablets | Valid |
| 40216 | Carkozom 20 Tablet | Bottle of 100 tablets | Valid |
| 42271 | Carkozom 5 Tablet | Bottle of 100 tablets | Valid |
| 138406 | Metazole 5mg Tablet | Strip of 10 tablets | Valid |
| 150330 | Neo-Mercazole 10 Tablet | Bottle of 120 tablets | Valid |
| 150345 | Neo-Mercazole 5 Tablet | Bottle of 120 tablets | Valid |
| 150585 | Neo-Mercazole 20 Tablet | Bottle of 120 tablets | Valid |
| 205019 | Sterzole 10 Tablet | Bottle of 100 tablets | Valid |
| 206718 | Sterzole 20 Tablet | Bottle of 100 tablets | Valid |
| 216254 | Thyrodip 10mg Tablet | Bottle of 100 tablets | Valid |
| 217092 | Thyrodip 20mg Tablet | Bottle of 100 tablets | Valid |
| 217783 | Thyrozole 5mg Tablet | Strip of 10 tablets | Valid |
| 221036 | Thyrosim 10mg Tablet | Bottle of 100 tablets | Valid |
| 221282 | Thyrosim 5mg Tablet | Bottle of 100 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

Carbimazole is marketed in India under multiple single-ingredient tablet licences (for example Neo-Mercazole, Anti-Thyrox, Thyrodip, Carkozom). The local records do not carry approved-indication text.

<!-- review:begin in-lf-20261225-carbimazole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Carbimazole the data hold 19 product entries; entries not marked as discontinued: 19; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 100 tablets | 12 |
| Pack and dosage form | bottle of 120 tablets | 3 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | bottle of 60 tablets | 2 |
| Strength (first ingredient only, as recorded) | Carbimazole (5mg) | 7 |
| Strength (first ingredient only, as recorded) | Carbimazole (10mg) | 7 |
| Strength (first ingredient only, as recorded) | Carbimazole (20mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 19 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-carbimazole-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no trials and no study showing benefit in this disease. The mechanism suggests antithyroid treatment could raise TSH and worsen tissue hypothyroidism.

**To proceed, the following is needed:**
- Mechanism of action data and a clear mechanistic argument for why lowering hormone synthesis would help in THRB-mutation resistance
- Studies directly addressing this disease, including safety with respect to TSH rise and goitre
- Package insert warnings and contraindications for safety screening

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL508102 (carbimazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL508102) |
| 2026-12-25 | Registration facts for India (counted over 19 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

