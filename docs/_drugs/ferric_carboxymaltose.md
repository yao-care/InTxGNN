---
layout: default
title: Ferric Carboxymaltose
parent: Model Prediction Only (L5)
nav_order: 347
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Ferric carboxymaltose"
predicted_indications: ["bronchitis"]
description: "Ferric Carboxymaltose: predicted new indication Bronchitis (evidence level L5). In India: 14 listed products (14 not discontinued)"
---

# Ferric Carboxymaltose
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

## Ferric Carboxymaltose: Bronchitis
{: .text-alpha }

## One-Sentence Summary

Ferric carboxymaltose is an intravenous iron replacement product marketed in India. Evidence is limited to model prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Bronchitis |
| TxGNN Prediction Score | 0.9900 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (14 of 14) – CDSCO approval status is not included in this data |
| Number of Listed Products | 14 (valid: 14) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ferric carboxymaltose: "Ferric carboxymaltose is a colloidal iron (III) hydroxide in complex with carboxymaltose, a carbohydrate polymer that releases iron." ([DailyMed: ferric carboxymaltose prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e8e95f4-8d3a-4658-9f6c-09edf2210341), label version 2026-09-16; accessed 2026-11-19.) Based on known information, ferric carboxymaltose is an intravenous iron preparation used to correct iron deficiency, and its efficacy in iron repletion is established.

For bronchitis, no identifiable mechanistic link exists in the data compiled for this report. Nothing connects iron repletion to airway inflammation or infection.

Other top-ranked predictions were also reviewed:
- This is a supportive-care benefit, not disease modification.

## Clinical Trial Evidence

Currently no related clinical trials registered for bronchitis.

## Literature Evidence

Currently no related literature available for bronchitis.

It is indirect and does not support bronchitis.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36282723](https://pubmed.ncbi.nlm.nih.gov/36282723/) | 2023 | Review | European Heart Journal | Iron deficiency is common in cardiovascular disease, including coronary artery disease, heart failure and pulmonary hypertension |
| [41912474](https://pubmed.ncbi.nlm.nih.gov/41912474/) | 2026 | Cohort | Renal Failure | IV ferric carboxymaltose in non-dialysis CKD patients with iron deficiency; effects on platelet counts and transferrin, with possible implications for thrombogenicity |
| [32079699](https://pubmed.ncbi.nlm.nih.gov/32079699/) | 2021 | Preclinical (animal) | Haematologica | In rats, iron deficiency-induced thrombocytosis increased thrombotic tendency; ferric carboxymaltose was used to reverse iron deficiency |
| [42785516](https://pubmed.ncbi.nlm.nih.gov/42785516/) | 2026 | Review/Observational | Journal of Pediatrics | Comparison of effectiveness and safety of IV iron formulations in children with iron deficiency |

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available in the license data.

<!-- review:begin in-lic-20261201s-ferric_carboxymaltose-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Fourteen valid single-ingredient registrations are on record." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-ferric_carboxymaltose-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72357 | Encicarb Injection | Vial of 10 ml Injection | Valid |
| 72439 | Encicarb Injection | Vial of 2 ml Injection | Valid |
| 72698 | Encicarb 1K Injection | Vial of 20 ml Injection | Valid |
| 84071 | Ferinject 50mg/ml Solution for Injection | Vial of 10 ml Solution for Injection | Valid |
| 84168 | Ferium Injection | Vial of 10 ml Injection | Valid |
| 84292 | Ferium 1K Injection | Vial of 20 ml Injection | Valid |
| 84405 | Ferinject 50mg/ml Solution for Injection | Vial of 2 ml Solution for Injection | Valid |
| 84463 | Ferinject 50mg/ml Solution for Injection | Vial of 20 ml Solution for Injection | Valid |
| 120929 | Larinject 50mg Injection | Vial of 10 ml Injection | Valid |
| 121253 | Larinject-She Injection | Vial of 10 ml Injection | Valid |
| 161643 | Orofer FCM Injection | Vial of 10 ml Injection | Valid |
| 161707 | Orofer FCM 1K Injection | Vial of 20 ml Injection | Valid |
| 175193 | Paldela 50mg Injection | Vial of 10 ml Injection | Valid |
| 184334 | Revofer Solution for Injection | Vial of 10 ml Solution for Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions** (5 recorded):
  - **Major**: Dimercaprol
  - **Moderate**: Iron, ferrous fumarate, ferrous gluconate, chloramphenicol
- **Other safety note**: Ferric carboxymaltose is known to cause hypophosphatemia, which is relevant to bone health with repeated dosing.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The bronchitis prediction has no clinical trials, no literature and no identifiable mechanism, so it rests on the TxGNN score alone (evidence level L5).

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator or manufacturers, since safety screening cannot proceed without them
- Mechanism of action data (for example from DrugBank)
- Approved indication text for the registered products
- Any preclinical or clinical rationale connecting iron repletion to airway disease, before further investment
- If a repurposing direction is pursued, consider the better-supported iron-deficiency anaemia settings (for example inflammatory rheumatic disease or cardiovascular disease) rather than bronchitis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ferric carboxymaltose prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e8e95f4-8d3a-4658-9f6c-09edf2210341) |
| 2026-12-01 | "Fourteen valid single-ingredient registrations are on record." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

