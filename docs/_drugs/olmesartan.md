---
layout: default
title: Olmesartan
parent: Model Prediction Only (L5)
nav_order: 617
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Olmesartan: predicted new indication Prinzmetal angina (evidence level L5). Approved use: Not stated in the available licence data (olmesartan is an ARB…"
monitor_inn: "olmesartan"
predicted_indications: ["Prinzmetal angina", "hypotrichosis simplex of the scalp", "migraine disorder", "alopecia", "pulmonary hypertension", "congenital hypotrichosis milia", "diffuse alopecia areata", "migraine with brainstem aura", "kyphoscoliotic heart disease", "open-angle glaucoma"]
---

# Olmesartan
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

## Olmesartan: From Hypertension to Prinzmetal Angina
{: .text-alpha }

## One-Sentence Summary

Olmesartan is an angiotensin II receptor blocker (ARB) marketed in India, mainly in antihypertensive products, though the registered indication text is not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **Prinzmetal angina**, but this is a model prediction only, with **0 clinical trials** and **0 publications** behind it.
The strongest evidence among the top 10 predictions is for **migraine disorder** (3 publications, including a 2019 systematic review of ACE inhibitors and ARBs).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available licence data (olmesartan is an ARB, typically used for hypertension) |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for olmesartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation and renal reabsorption of sodium. […] Olmesartan blocks the vasoconstrictor effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in vascular smooth muscle." ([DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df), label version 2025-09-23; accessed 2026-12-01.) Olmesartan belongs to the ARB class, which blocks the angiotensin II type 1 (AT1) receptor. This lowers vasoconstriction and blood pressure.

For Prinzmetal angina (coronary vasospasm), a plausible but speculative link is that reduced angiotensin II-driven vasoconstriction could affect coronary spasm. No trials or publications support this, and the high score comes from the TxGNN model (deep learning). It may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the top 10 vary in plausibility:
- **Migraine disorder** has the most supporting literature (see below). The evidence is mostly from hypertensive patients, so benefit in people with normal blood pressure is unclear.
- **Pulmonary hypertension** has preclinical support only (rat and mouse models, evidence level L4).
- **Hair-related conditions** (hypotrichosis simplex of the scalp, alopecia, congenital hypotrichosis milia, diffuse alopecia areata) have no plausible mechanism and no evidence. The scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
- **Open-angle glaucoma** has only a general treatment review with no olmesartan-specific data.
- **Migraine with brainstem aura** and **kyphoscoliotic heart disease** have no subtype-specific evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for Prinzmetal angina.

For reference, the only trial in the top 10 predictions was linked to pulmonary hypertension and is not relevant to it:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04330300](https://clinicaltrials.gov/study/NCT04330300) | Phase 4 | Suspended | 2414 | Continuing vs stopping ACE inhibitor/ARB in COVID-19 patients (CORONACION); does not address pulmonary hypertension |

---

## Literature Evidence

Currently no related literature is available for Prinzmetal angina.

The best-supported alternative prediction is migraine disorder:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31515634](https://pubmed.ncbi.nlm.nih.gov/31515634/) | 2019 | Systematic review | Curr Pain Headache Rep | ACE inhibitors and ARBs for preventing episodic migraine in adults; identifies research gaps and guides future trials |
| [16618270](https://pubmed.ncbi.nlm.nih.gov/16618270/) | 2006 | Clinical study | Headache | Effect of olmesartan on migraine frequency and severity in patients with hypertension or prehypertension |
| [16942482](https://pubmed.ncbi.nlm.nih.gov/16942482/) | 2006 | Commentary | Headache | Commentary on olmesartan, migraine and blood pressure |

Preclinical evidence for pulmonary hypertension:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18209564](https://pubmed.ncbi.nlm.nih.gov/18209564/) | 2008 | Preclinical | J Cardiovasc Pharmacol | Olmesartan medoxomil tested in the rat monocrotaline pulmonary hypertension model |
| [16336959](https://pubmed.ncbi.nlm.nih.gov/16336959/) | 2005 | Preclinical | Eur J Pharmacol | Olmesartan medoxomil in chronic hypoxic rats, evaluating hypoxic pulmonary hypertension |
| [17089097](https://pubmed.ncbi.nlm.nih.gov/17089097/) | 2006 | Preclinical | Naunyn Schmiedebergs Arch Pharmacol | Olmesartan reduced hypoxia-induced ERK1/2 activation and pro-inflammatory signalling in mouse lung |

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available for any of them.

<!-- review:begin in-lic-20261201p-olmesartan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid registrations are listed." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-olmesartan-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 127841 | Levisar 40mg Tablet | Strip of 10 tablets | Valid |
| 161843 | Olmin Trio 40 Tablet | Strip of 10 tablets | Valid |
| 162087 | Olmy-D 40 Tablet SR | Strip of 10 tablet sr | Valid |
| 162176 | Olkem 20 AM Tablet | Strip of 15 tablets | Valid |
| 162356 | Olmeblu 40 Tablet | Strip of 15 tablets | Valid |
| 162396 | Omen 20 Tablet | Strip of 10 tablets | Valid |
| 163724 | Osarten AH 40mg/5mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 164044 | Olzox-Trio Tablet | Strip of 10 tablets | Valid |
| 164105 | Omnitrol AM 40mg/5mg Tablet | Strip of 10 tablets | Valid |
| 164446 | Olmy-CH 20mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 164832 | Olmedox 20mg Tablet | Strip of 10 tablets | Valid |
| 166153 | Olmark M 20mg/25mg Tablet | Strip of 10 tablets | Valid |
| 166163 | Olmefit 20mg Tablet | Strip of 10 tablets | Valid |
| 166748 | Ozarb 40mg Tablet | Strip of 10 tablets | Valid |
| 168667 | Olmicar 20mg Tablet | Strip of 10 tablets | Valid |
| 169144 | Olmesat AM 20mg/5mg Tablet | Strip of 10 tablets | Valid |
| 169802 | Oliprime 20mg Tablet | Strip of 10 tablets | Valid |
| 211345 | Seaol CH 20mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 240277 | Volmisar 10mg Tablet | Strip of 10 tablets | Valid |
| 253916 | Zione DS O 20mg/12.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

## Safety Considerations

- **Drug Interactions**: 94 interactions were identified. Notable examples:
  - **Major**: potassium chloride and potassium bicarbonate (risk of hyperkalaemia).
  - **Moderate**: hydrocortisone, eluxadoline, exenatide, polyethylene glycol with electrolytes, and numerous insulin products (insulin human, aspart, degludec, detemir, glargine, glulisine, lispro and others).
- **Pregnancy**: A 2026 case report notes that ARBs are contraindicated in pregnancy because of risks such as oligohydramnios, renal dysgenesis and pulmonary hypoplasia.

Please refer to the package insert for other warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Prinzmetal angina prediction rests on a model score alone (evidence level L5) with no trials or literature, and the mechanistic link is speculative. Migraine is the most promising alternative, with a systematic review and olmesartan-specific reports, but the evidence is mostly from hypertensive populations and warrants further research rather than a go decision.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator (a blocking gap for safety screening)
- Mechanism of action data (for example, from DrugBank)
- Registered indication text for the Indian licences
- Any clinical or mechanistic evidence for coronary vasospasm
- For migraine, a controlled trial that includes normotensive patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Twenty valid registrations are listed." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Benicar (olmesartan medoxomil) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dc3f1fd4-5578-4c5d-be7b-12e3f8f3e7df) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

