---
layout: default
title: Cyclandelate
parent: Model Prediction Only (L5)
nav_order: 215
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Cyclandelate"
drugbank_id: DB04838
predicted_indications: ["Prinzmetal angina", "Raynaud disease", "migraine disorder", "migraine with brainstem aura", "pulmonary hypertension", "gout", "kyphoscoliotic heart disease", "benign prostatic hyperplasia (disease)", "exostosis"]
description: "Cyclandelate: predicted new indication Prinzmetal angina (evidence level L5). In India: 9 listed products (9 not discontinued)"
---

# Cyclandelate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Cyclandelate: Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Cyclandelate is a direct-acting smooth muscle relaxant and vasodilator that is currently marketed in India.
The TxGNN model predicts it may be useful for **Prinzmetal angina**, with a score of **0.9980**.
No clinical trials or publications directly studying this use were found, so the evidence rests on the model prediction and a mechanistic rationale.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Cyclandelate relaxes vascular smooth muscle directly. It is also reported to have calcium-antagonist-like activity. This description comes from general pharmacological knowledge. ChEMBL (EMBL-EBI) records the mechanism of action of cyclandelate as: Unknown ([ChEMBL CHEMBL1480987 (cyclandelate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1480987), CC BY-SA 3.0; accessed 2026-11-19.)

Vasospasm of the coronary arteries is the core pathophysiology of Prinzmetal angina. Drugs that relax vascular smooth muscle and limit calcium-driven contraction are therefore mechanistically plausible candidates. Calcium-channel blockers are a recognised treatment approach for this condition.

This remains a hypothesis. The high model score is a computational prediction. No trials or publications that directly study cyclandelate in Prinzmetal angina were provided, so the efficacy and dose in this condition are unknown.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

Cyclandelate is listed in the Indian Medicine Dataset as oral tablets and capsules. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-cyclandelate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Cyclandelate is marketed in India. All 9 licences are valid single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-cyclandelate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 36220 | Cyclo 200mg Tablet | Strip of 10 tablets | Valid |
| 37493 | Cyclospasmol 400 Capsule | Strip of 10 capsules | Valid |
| 38414 | Cyclospasmol Capsule | Strip of 10 capsules | Valid |
| 41658 | Cyclo 400mg Tablet | Strip of 10 tablets | Valid |
| 45032 | CYCLASYN 400MG TABLET | Strip of 10 tablets | Valid |
| 49224 | Cevadil 400mg Capsule | Strip of 10 capsules | Valid |
| 50613 | Cevadil 200mg Capsule | Strip of 10 capsules | Valid |
| 237485 | VASODAL 400MG CAPSULE | Strip of 10 capsules | Valid |
| 238002 | VASODAL 200MG CAPSULE | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 17 interacting drugs were identified, all rated Moderate. Examples:
  - SGLT2 inhibitors: canagliflozin, dapagliflozin, empagliflozin, ertugliflozin
  - Prostacyclin-pathway agents: selexipag, treprostinil, epoprostenol, iloprost
  - Other agents: pentoxifylline, promethazine, amifostine, ozanimod, procarbazine, topical minoxidil, brimonidine (ophthalmic and topical), nitrous acid

  Several of these have blood-pressure-lowering or vasodilatory effects, so additive hypotension should be considered.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanistic rationale is reasonable, because coronary vasospasm is the core problem in Prinzmetal angina and cyclandelate relaxes vascular smooth muscle. However, there are no clinical trials or publications directly studying this use, so the evidence level is L5 and the prediction rests on the model score alone.

**To proceed, the following is needed:**
- A systematic search for clinical or observational studies of cyclandelate in Prinzmetal angina
- Confirmed mechanism-of-action data, particularly on calcium-channel activity in coronary vessels
- Package insert warnings and contraindications, to complete the safety review, especially for patients with low blood pressure or taking other vasodilators
- A dose and formulation assessment against the existing marketed oral capsules and tablets
- If early evidence is supportive, a small proof-of-concept study with careful blood-pressure monitoring

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data are not available in the compiled data, so this description comes from general pharmacological knowledge" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [ChEMBL CHEMBL1480987 (cyclandelate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1480987) |
| 2026-12-01 | "Cyclandelate is marketed in India. All 9 licences are valid single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

