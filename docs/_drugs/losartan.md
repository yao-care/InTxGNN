---
layout: default
title: Losartan
parent: Model Prediction Only (L5)
nav_order: 504
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Losartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "Prinzmetal angina", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies"]
description: "Losartan: predicted new indication Malignant hypertensive renal disease (evidence level L5). In India: at least 20 listed products"
---

# Losartan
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

## Losartan: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Losartan is an angiotensin II receptor blocker originally used to treat hypertension and diabetic nephropathy.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but the data compiled for this report contain **no clinical trials** and only **1 supporting publication** (an animal model study).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for losartan: "Angiotensin II [formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II)] is a potent vasoconstrictor, the primary vasoactive hormone of the renin-angiotensin system, and an important component in the pathophysiology of hypertension. It also stimulates aldosterone secretion by the adrenal cortex. […] Losartan and its principal active metabolite block the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor found in many tissues, (e.g., vascular smooth muscle, adrenal gland)." ([DailyMed: Losartan Potassium 50 Mg (losartan potassium) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498f26a1-5030-4f9b-9599-07d50e912d41), label version 2026-09-15; accessed 2026-11-19.) Based on known pharmacology, losartan blocks the angiotensin II type 1 (AT1) receptor. Its efficacy in hypertension and diabetic kidney disease is established, and mechanistically it may be applicable to hypertensive kidney injury.

Malignant hypertensive renal disease is a severe form of kidney damage driven by very high blood pressure. It overlaps closely with losartan's existing uses in blood pressure control and renal protection. The only supporting paper is a rat model study showing that angiotensin II and NF-κB signaling contribute to malignant hypertensive nephrosclerosis. This makes AT1 blockade biologically plausible, but it is preclinical evidence only.

Other predictions in the list have similarly limited support:
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (score 0.9971, L4): a small human study showed losartan abolished intermittent-hypoxia-induced oxidative stress, and rat studies link AT1 blockade to hypoxia-induced right ventricular hypertrophy. A high-altitude trial found no benefit. No study tests pulmonary hypertension outcomes in patients.
- **Brain small vessel disease 1 with or without ocular anomalies** (score 0.9937, L4): evidence is indirect, drawn from Marfan syndrome ARB reviews, Alport syndrome, and sporadic small vessel disease studies.
- Pulmonary hypertension with unclear multifactorial mechanism, Braddock syndrome, Prinzmetal angina, and a rare COL4A1-related hematuria syndrome are prediction-only, with no trials or literature.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30809002](https://pubmed.ncbi.nlm.nih.gov/30809002/) | 2019 | Preclinical animal model | Hypertension Research | Angiotensin II and the NF-κB system play a pathogenic role in a rat model of malignant hypertensive nephrosclerosis |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1374 | Amlozaar Tablet | Strip of 15 tablets | Valid |
| 5302 | Angilo 50 Tablet | Strip of 10 tablets | Valid |
| 32327 | Bristan AM Tablet | Strip of 10 tablets | Valid |
| 74533 | Espin-LT Tablet | Strip of 10 tablets | Valid |
| 92790 | Felow 25mg Tablet | Strip of 10 tablets | Valid |
| 94577 | Giftan-HC Tablet | Strip of 10 tablets | Valid |
| 124849 | Losasun HT Tablet | Strip of 10 tablets | Valid |
| 126491 | Lopassium 50mg Tablet | Strip of 10 tablets | Valid |
| 126927 | Losartar 25mg Tablet | Strip of 10 tablets | Valid |
| 127803 | Losit 50mg Tablet | Strip of 10 tablets | Valid |
| 128730 | Losaline H 50mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 128974 | Losarpen Tablet | Strip of 10 tablets | Valid |
| 130017 | Losamax 25 Tablet | Strip of 10 tablets | Valid |
| 130686 | Lpcare 25mg Tablet | Strip of 10 tablets | Valid |
| 130911 | Loripta 50mg Tablet | Strip of 10 tablets | Valid |
| 131577 | Losris A 50mg/5mg Tablet | Strip of 10 tablets | Valid |
| 132727 | Losris H 50mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 133326 | Losawun 25mg Tablet | Strip of 10 tablets | Valid |
| 206074 | Strok Rok 50 mg/12.5 mg Tablet | Strip of 10 tablets | Valid |
| 238121 | Vilos H 50mg/12.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-losartan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-losartan-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (disease-level links, not label text): pancreatitis, liver disease, gallbladder disease, systemic lupus erythematosus, potassium deficiency, diabetes mellitus, diabetic ketoacidosis, hypotensive disorder, hyperparathyroidism, hepatic coma/encephalopathy, neonatal jaundice, anuria, gout, hypercalcemia, nephrocalcinosis, renal artery obstruction, and impaired renal function. These should be verified against the official label, since several appear to reflect combination products such as losartan with hydrochlorothiazide.
- **Drug Interactions**: 253 interactions were recorded. Major interactions include **potassium citrate** and **potassium bicarbonate** (risk of hyperkalaemia). Moderate interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin), insulins, acetylsalicylic acid, morphine, bupropion, aprepitant and dronabinol.
- **Renal perfusion caution**: ARBs can reduce renal perfusion in bilateral renal artery stenosis, which is relevant to the renovascular hypertension prediction.

Package insert warnings and contraindications were not available. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, and AT1 blockade is mechanistically plausible for hypertensive kidney injury. However, the only evidence is one animal study, with no clinical trials, so the evidence level is L5. Among the other predictions, pulmonary hypertension due to lung disease/hypoxia and brain small vessel disease are the most promising as research questions (L4), but both rely on indirect evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently blocking safety screening)
- Mechanism of action data from DrugBank
- Human clinical data (observational studies or trials) in malignant hypertensive nephrosclerosis
- Review of the knowledge-graph contraindications against the official label
- A safety plan covering potassium monitoring, renal function, and renal artery stenosis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Losartan Potassium 50 Mg (losartan potassium) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498f26a1-5030-4f9b-9599-07d50e912d41) |
| 2026-12-01 | "All 20 registrations are currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

