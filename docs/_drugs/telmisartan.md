---
layout: default
title: Telmisartan
parent: Model Prediction Only (L5)
nav_order: 812
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Telmisartan"
predicted_indications: ["Prinzmetal angina", "brain stem infarction", "ABri amyloidosis", "cerebral artery occlusion", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "intracerebral hemorrhage", "Braddock syndrome"]
description: "Telmisartan: predicted new indication Prinzmetal angina (evidence level L5). In India: at least 20 listed products"
---

# Telmisartan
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

## Telmisartan: Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Telmisartan is an angiotensin receptor blocker, originally used to treat hypertension and to reduce stroke and cerebral infarction risk.
The TxGNN model predicts it may be effective for **Prinzmetal angina** (vasospastic angina) with a very high score, but **no clinical trials and no publications** were found for this specific indication, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 (model prediction only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for telmisartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the reninangiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Telmisartan blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10), label version 2026-11-02; accessed 2026-11-19.) Based on known pharmacology, telmisartan blocks the angiotensin II type 1 (AT1) receptor. It is also a partial agonist of PPAR-gamma. Its efficacy in hypertension and cerebrovascular disease is established, and mechanistically it may be applicable to vasospastic angina.

Prinzmetal angina is caused by spasm and hypercontractility of coronary smooth muscle. AT1 blockade and PPAR-gamma activity could plausibly modulate vascular tone and endothelial function. This connects the drug's established vascular effects to the predicted disease.

This link is a hypothesis only. No trial or publication supporting telmisartan in Prinzmetal angina was retrieved. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so it should not be read as clinical evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261201p-telmisartan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid registrations were found, all with valid status." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-telmisartan-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 29986 | Bpgo H 40mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 129212 | Lintel-CT 80 Tablet | Strip of 10 tablets | Valid |
| 138835 | Metocap Tel 50 Tablet | Strip of 10 tablets | Valid |
| 182832 | Peritel 40 Tablet | Strip of 10 tablets | Valid |
| 197631 | Rapisart-H Tablet | Strip of 10 tablets | Valid |
| 201139 | Stamlo-T 80 Tablet | Strip of 10 tablets | Valid |
| 215249 | Telplus Trio 40mg/10mg/6.25mg Tablet | Strip of 10 tablets | Valid |
| 215633 | Telsartan-CT 40 Tablet | Strip of 10 tablets | Valid |
| 216483 | Tetan Beta 50 Tablet ER | Strip of 15 tablet er | Valid |
| 217181 | Temmy Plus 40 mg/5 mg Tablet | Strip of 10 tablets | Valid |
| 220313 | Teltop H 40mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 221559 | Temy 40 AM Tablet | Strip of 10 tablets | Valid |
| 222905 | Telmaxx H 40mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 222920 | Telgo-AH Tablet | Strip of 10 tablets | Valid |
| 223347 | Telindia CH 40mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 226234 | Temcar 40mg Tablet | Strip of 10 tablets | Valid |
| 227250 | Telmivas 3mg Tablet | Strip of 10 tablets | Valid |
| 227759 | Teloris 40mg Tablet | Strip of 10 tablets | Valid |
| 232777 | Ukotel-A Tablet | Strip of 10 tablets | Valid |
| 245760 | Xeltelm CH 40mg/12.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

## Safety Considerations

- **Contraindication-related conditions (knowledge-graph derived, not label text)**: liver failure, liver disease, hepatic coma and encephalopathy, cholestasis (including benign recurrent and familial intrahepatic forms), kidney disease, anuria, renal artery obstruction, pancreatitis, gallbladder disease, systemic lupus erythematosus (including pediatric), diabetes mellitus, diabetic ketoacidosis, hypotensive disorder, potassium deficiency, hypercalcemia, nephrocalcinosis, hyperparathyroidism, osteitis fibrosa, phosphorus metabolism disease, gout, hyperuricemia, pyoureter, neonatal jaundice. Many of these likely reflect hydrochlorothiazide combination products, so they need confirmation against the actual package inserts.
- **Drug Interactions**: 185 interactions were recorded.
  - **Major**: potassium citrate and potassium bicarbonate, which carry a hyperkalemia risk.
  - **Moderate examples**:
    - Corticosteroids: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide
    - Acetylsalicylic acid
    - SGLT2 inhibitors: canagliflozin, dapagliflozin, empagliflozin
    - Insulin products and exenatide
    - Bupropion
    - Morphine
    - Dronabinol
    - Bowel-preparation laxatives

Package insert warnings were not available, so please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Prinzmetal angina prediction has a very high model score but no supporting trials or literature (L5). Telmisartan is already widely marketed in India, so access is not a barrier. The barrier is the absence of any indication-specific evidence.

**To proceed, the following is needed:**
- Targeted literature and trial searches for ARBs and telmisartan in vasospastic angina
- Mechanism of action data (MOA) to support the AT1 and PPAR-gamma hypothesis
- Package insert warnings and contraindications for the marketed products
- A comparison with established first-line therapy for vasospastic angina (calcium channel blockers)

**Note on other predictions:** Among the other predicted indications, **intracerebral hemorrhage** has the strongest support (L1). It is backed by the completed Phase 3 TRIDENT trial (NCT02699645, n=1671) and a 2026 NEJM publication. That trial tested a three-drug low-dose pill, so telmisartan's own contribution cannot be separated. **Cerebral artery occlusion** has Phase 4 trial and preclinical support (L2). A separate evaluation of these indications is worth considering.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: telmisartan prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=56a72ddf-c2a2-45ce-91b1-1fcfbff52c10) |
| 2026-12-01 | "Twenty valid registrations were found, all with valid status." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

