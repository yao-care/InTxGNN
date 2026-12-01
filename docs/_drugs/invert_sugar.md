---
layout: default
title: Invert Sugar
parent: Model Prediction Only (L5)
nav_order: 441
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Invert Sugar: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not available"
monitor_inn: "Invert sugar"
drugbank_id: DB09344
predicted_indications: ["sclerosing cholangitis"]
---

# Invert Sugar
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

## Invert Sugar: From an Unspecified Original Indication to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Invert sugar is an equimolar mixture of glucose and fructose, generally used as a carbohydrate and fluid source, and no approved indication is recorded in the data compiled for this report.
The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but **no clinical trials and no publications** currently support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (the approved indication text of both registrations is blank) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Invert sugar is an equimolar mixture of glucose and fructose, used mainly as a carbohydrate and fluid source, including in parenteral nutrition. It has no known anti-cholestatic, anti-inflammatory, or immunomodulatory activity relevant to sclerosing cholangitis.

No mechanistic link to sclerosing cholangitis can be established from the available data. The very high TxGNN score (0.9962) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

There is also a plausible safety concern. Fructose and high-dose parenteral dextrose are associated with hepatic steatosis and parenteral nutrition-associated liver disease. This should be weighed carefully before any further consideration in a liver and biliary disease.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 187792 | Rgnil Syrup | Bottle of 100 ml Syrup | Valid |
| 192761 | Rgnil Syrup | Bottle of 60 ml Syrup | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, invert sugar is recorded as a syrup (Rgnil Syrup). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-invert_sugar-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both registrations are valid single-ingredient products from Unicure Remedies Pvt Ltd." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-invert_sugar-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Hepatic safety is a theoretical concern. Fructose and high-dose parenteral dextrose have been linked to hepatic steatosis and parenteral nutrition-associated liver disease. This is a general pharmacological consideration, not a finding from the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5). There are no clinical trials, no literature, and no plausible mechanistic link, and a potential hepatic safety concern exists. The drug's original indication is also not documented.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator's records, which are needed for safety screening
- Mechanism of action data for invert sugar
- The approved indications for the two registered products
- A literature and trial search for any link between invert sugar, fructose, or glucose and sclerosing cholangitis
- A hepatic safety assessment, given the known liver effects of fructose and parenteral dextrose
- Confirmation of route compatibility, which has not yet been assessed

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Both registrations are valid single-ingredient products from Unicure Remedies Pvt Ltd." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

