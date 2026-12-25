---
layout: default
title: Vinpocetine
parent: Model Prediction Only (L5)
nav_order: 893
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Vinpocetine: predicted new indication Coronary artery disease (evidence level L5). Approved use: Dementia"
monitor_inn: "Vinpocetine"
predicted_indications: ["coronary artery disease", "myocardial ischemia", "anomalous left coronary artery from the pulmonary artery", "lissencephaly", "alexia", "respiratory malformation", "Rienhoff syndrome"]
---

# Vinpocetine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Vinpocetine: From Dementia to Coronary Artery Disease
{: .text-alpha }

## One-Sentence Summary

Vinpocetine is a drug originally used for dementia and cerebrovascular and cognitive disorders.
The TxGNN model predicts it may be effective for **Coronary Artery Disease**,
but **no clinical trials** and only **2 loosely related publications** (neither specific to coronary disease) currently support this prediction. The evidence is essentially computational.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Dementia |
| Predicted New Indication | Coronary artery disease |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (13 of 13) – CDSCO approval status is not included in this data |
| Number of Listed Products | 13 (valid: 13) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Detailed mechanism-of-action data is not available in the data compiled for this report. Based on known pharmacology, vinpocetine inhibits phosphodiesterase 1 (PDE1A and PDE1C are listed as targets), which raises cyclic nucleotide levels and promotes vasodilation. It is also described as a voltage-gated sodium channel blocker with anti-inflammatory activity (for example, IKK inhibition).

Its established uses are in cerebrovascular disorders and age-related memory impairment, where it is thought to increase cerebral blood flow and provide neuroprotection. Coronary artery disease is also a vascular disease, so a vasodilatory and anti-inflammatory drug could plausibly be relevant.

This link is indirect. The available literature covers cerebrovascular disease and hypoxic pulmonary vascular remodelling, not coronary artery disease. The high TxGNN score is a computational prediction only.

Related preclinical work exists for a neighbouring indication, **myocardial ischemia** (ranked second). Two animal studies report cardioprotective effects of vinpocetine, one in isoproterenol-induced myocardial infarction in rats (2019) and one in mouse ischemia/reperfusion injury (2026). This supports a cardiovascular signal, but only in animals.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17631470](https://pubmed.ncbi.nlm.nih.gov/17631470/) | 2007 | Review | Orvosi Hetilap | Reviews human studies of vinpocetine in cerebrovascular disease. Increasing cerebral blood flow may help patients with chronic hypoperfusion. Not specific to coronary disease. |
| [15377497](https://pubmed.ncbi.nlm.nih.gov/15377497/) | 2005 | Preclinical | Am J Physiol Lung Cell Mol Physiol | cAMP phosphodiesterase inhibitors potentiate prostacyclin analogs in hypoxic pulmonary vascular remodelling. Indirect, non-coronary evidence. |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 28592 | Brainpro 10mg Tablet | Strip of 10 tablets | Valid |
| 35786 | COGNITOL 5 MG TABLET | Strip of 10 tablets | Valid |
| 36214 | Cogvin 5mg Tablet | Strip of 10 tablets | Valid |
| 40975 | Cogvin 10mg Tablet | Strip of 10 tablets | Valid |
| 128675 | Lucijet 5 Tablet | Strip of 10 tablets | Valid |
| 136771 | Maxvin 5mg Tablet | Strip of 10 tablets | Valid |
| 150661 | Neurovin Tablet | Strip of 10 tablets | Valid |
| 234344 | Vinpace 5mg Tablet | Strip of 10 tablets | Valid |
| 234900 | Vinpocare 5 Tablet | Strip of 10 tablets | Valid |
| 235411 | Vinpace 10mg Tablet | Strip of 10 tablets | Valid |
| 236032 | Vintrans 5mg Tablet | Strip of 10 tablets | Valid |
| 236428 | Vinpotag 5mg Tablet | Strip of 10 tablets | Valid |
| 239048 | Vinpotec 5 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, vinpocetine is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-vinpocetine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 13 valid single-ingredient registrations in total, all oral tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-vinpocetine-1 -->

---

<!-- review:begin in-lf-20261225-vinpocetine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Vinpocetine the data hold 13 product entries; entries not marked as discontinued: 13; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 13 |
| Strength (first ingredient only, as recorded) | Vinpocetine (5mg) | 10 |
| Strength (first ingredient only, as recorded) | Vinpocetine (10mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 13 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-vinpocetine-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction query completed with 2 entries. Both are pharmacological target relationships rather than drug-drug interactions: vinpocetine acts on phosphodiesterase 1A (PDE1A) and phosphodiesterase 1C (PDE1C). No interaction severity levels are available.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The coronary artery disease prediction rests only on a computational score. There are no clinical trials, and the supplied literature does not address coronary disease. Animal data for the related indication of myocardial ischemia are encouraging but preclinical.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory sources, which is a blocking gap for safety screening
- Detailed mechanism-of-action data (for example, from DrugBank)
- Direct evidence in coronary artery disease, such as targeted literature searches or preclinical models
- Further evaluation of myocardial ischemia as a more evidence-supported research question
- Human cardiac safety and efficacy data before any clinical development

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "There are 13 valid single-ingredient registrations in total, all oral tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 13 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

