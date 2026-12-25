---
layout: default
title: Efonidipine
parent: Model Prediction Only (L5)
nav_order: 300
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Efonidipine"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease"]
description: "Efonidipine: predicted new indication Pulmonary hypertension with unclear multifactorial mechanism (evidence level L5). In India: 7 listed products (7 not discontinued)"
---

# Efonidipine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Efonidipine: Pulmonary hypertension with unclear multifactorial mechanism
{: .text-alpha }

## One-Sentence Summary

Efonidipine is a calcium channel blocker originally used to treat hypertension.
The TxGNN model predicts it may be effective for **pulmonary hypertension (with unclear multifactorial mechanism)**,
but **no clinical trials** and **no directly relevant publications** currently support this direction, so the prediction remains model-based only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pulmonary hypertension with unclear multifactorial mechanism |
| TxGNN Prediction Score | 0.9914 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available from the data compiled for this report. Based on known information, efonidipine is a dual L-type/T-type calcium channel blocker with vasodilatory activity, and its blood-pressure-lowering efficacy in systemic hypertension is established (it is authorised for this use in Japan and India). Mechanistically, it may be applicable to pulmonary hypertension, because pulmonary vascular tone and smooth muscle proliferation also depend on calcium signalling.

Other predictions from the model follow a similar pattern:
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (score 0.9914): hypoxia-driven pulmonary vasoconstriction and remodelling involve calcium signalling and the HIF-1 pathway. The only related publication is an in vitro study of a different drug, cilnidipine, which is class-level hint at best.
- **Malignant hypertensive renal disease** and **malignant renovascular hypertension** (both 0.9904): these are close to the approved use. Efonidipine's vasodilation of glomerular arterioles gives a rationale for renal protection. However, these are more severe disease forms than the labelled use, and no trials or literature were found.

The mechanistic rationale is therefore plausible but speculative.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No publications directly support efonidipine in pulmonary hypertension. Two indirect publications were found for the hypoxia-related prediction:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19374868](https://pubmed.ncbi.nlm.nih.gov/19374868/) | 2009 | Preclinical (in vitro) | European Journal of Pharmacology | Compared several L-type calcium channel blockers (including efonidipine) on HIF-1 activity in vascular cells; the title highlights selective suppression by cilnidipine, a different drug |
| [7557732](https://pubmed.ncbi.nlm.nih.gov/7557732/) | 1995 | Preclinical (animal) | Nihon Yakurigaku Zasshi | Efonidipine showed protective effects in mouse and rat models of cerebral ischaemia and anoxia; not related to pulmonary hypertension |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72455 | Efnocar 40 Tablet | Strip of 10 tablets | Valid |
| 72675 | Efnocar 20 Tablet | Strip of 10 tablets | Valid |
| 72983 | Efonta 40mg Tablet | Strip of 15 tablets | Valid |
| 73106 | Efnocar-MX 40/25 Tablet MR | Strip of 10 tablet mr | Valid |
| 73173 | Efonta 20 Tablet | Strip of 15 tablets | Valid |
| 73277 | Efonta T 20mg/40mg Tablet | Strip of 10 tablets | Valid |
| 76085 | Efnocar 10mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The registrations include Efnocar-MX 40/25 Tablet MR and Efonta T 20mg/40mg Tablet. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-efonidipine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Seven valid single-ingredient registrations exist in total (the two not shown are Efnocar-MX 40/25 Tablet MR and Efonta T 20mg/40mg Tablet)." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-efonidipine-1 -->

<!-- review:begin in-lf-20261225-efonidipine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Efonidipine the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Pack and dosage form | strip of 10 tablet mr | 1 |
| Strength (first ingredient only, as recorded) | Efonidipine (20mg) | 3 |
| Strength (first ingredient only, as recorded) | Efonidipine (40mg) | 3 |
| Strength (first ingredient only, as recorded) | Efonidipine (10mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-efonidipine-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

One pharmacology record indicates that efonidipine acts on the Cav3.2 (T-type calcium channel, CACNA1H) target; no specific drug–drug interactions were identified in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9914), but there are no clinical trials and no efonidipine-specific publications for pulmonary hypertension, so the evidence is at the model-prediction level only (L5). The mechanistic rationale is plausible but unverified, and the key safety information is missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India market (currently blocking for safety screening)
- Detailed mechanism of action data (MOA)
- Preclinical studies of efonidipine in pulmonary hypertension models (e.g., hypoxia-induced or monocrotaline models)
- A literature search focused on efonidipine and pulmonary vascular effects
- Safety assessment for pulmonary hypertension populations, including haemodynamic effects of systemic vasodilation
- Review of the closer-to-label predictions (malignant hypertensive renal disease, malignant renovascular hypertension) as possibly lower-risk alternatives to explore

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

