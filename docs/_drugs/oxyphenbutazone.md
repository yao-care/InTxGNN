---
layout: default
title: Oxyphenbutazone
parent: Model Prediction Only (L5)
nav_order: 632
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Oxyphenbutazone"
drugbank_id: DB03585
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
description: "Oxyphenbutazone: predicted new indication Colobomatous microphthalmia-rhizomelic dysplasia syndrome (evidence level L5). In India: 3 listed products (3 not discontinued)"
---

# Oxyphenbutazone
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

## Oxyphenbutazone: Colobomatous microphthalmia-rhizomelic dysplasia syndrome
{: .text-alpha }

## One-Sentence Summary

Oxyphenbutazone is an oral non-steroidal anti-inflammatory drug that is currently marketed in India.
The TxGNN model predicts it may be relevant to **colobomatous microphthalmia-rhizomelic dysplasia syndrome**, but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Colobomatous microphthalmia-rhizomelic dysplasia syndrome |
| TxGNN Prediction Score | 0.9907 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of oxyphenbutazone as: Cyclooxygenase inhibitor ([ChEMBL CHEMBL3989676 (oxyphenbutazone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989676), CC BY-SA 3.0; accessed 2026-11-19.) Oxyphenbutazone belongs to the pyrazolone-type NSAID class, which acts mainly by inhibiting cyclooxygenase enzymes and reducing prostaglandin-mediated inflammation.

The predicted condition is a rare developmental disorder involving eye malformations (coloboma, microphthalmia) and skeletal abnormalities (rhizomelic dysplasia). It is a structural, developmental condition, and cyclooxygenase inhibition has no plausible disease-modifying role in it. No mechanistic link is evident.

The high model score (0.9907) is therefore best treated as a computational output without biological or clinical support, and may well be an artifact of the model.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 85358 | Flanil 100mg Tablet | Strip of 10 tablets | Valid |
| 164045 | Oxy Triactin 100mg Tablet | Strip of 10 tablets | Valid |
| 204215 | Sioril 100mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, oxyphenbutazone is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-oxyphenbutazone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are single-ingredient oral products and are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-oxyphenbutazone-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications and no plausible mechanistic link between cyclooxygenase inhibition and this developmental syndrome. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Detailed mechanism of action data for the drug
- A biological rationale connecting the drug's pharmacology to the pathology of this syndrome
- Preclinical or mechanistic studies that directly address this disease
- Package insert warnings and contraindications for a safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available for this drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3989676 (oxyphenbutazone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989676) |
| 2026-12-01 | "All three licences are single-ingredient oral products and are currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

