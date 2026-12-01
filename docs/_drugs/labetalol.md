---
layout: default
title: Labetalol
parent: Model Prediction Only (L5)
nav_order: 466
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Labetalol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia"]
description: "Labetalol: predicted new indication Malignant hypertensive renal disease (evidence level L5). In India: at least 20 listed products"
---

# Labetalol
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

## Labetalol: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Labetalol is a combined alpha-1 and beta-adrenergic blocker, originally used to treat hypertension and hypertensive disorders.
but there are currently **no registered clinical trials** and only **1 publication** (a 1981 case report) supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9908 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for labetalol: "Labetalol has both competitive alpha1-adrenergic blocking and competitive beta-adrenergic blocking activity. In man, the ratio of alpha- to beta-blockade has been estimated to be approximately 1:7 following intravenous administration." ([DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55), label version 2025-12-19; accessed 2026-11-19.) Based on known information, labetalol combines alpha-1 and non-selective beta-adrenergic blockade, and its efficacy in hypertension and hypertensive emergencies is established. Mechanistically, it may be applicable to malignant renovascular hypertension.

However, caution is needed. In renovascular disease, blood pressure is driven largely by activation of the renin-angiotensin system, and beta-blockade only partly reduces renin release. This predicted indication is also very close to the drug's existing hypertension use, so it is better viewed as an extension of the current indication than as true repurposing.

The other predicted indications are weaker still:
- **Malignant hypertensive renal disease** (score 0.9908, L5): no trials or literature. Any benefit would come through general blood pressure control rather than a kidney-specific mechanism.
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (score 0.9908, L4): the retrieved literature concerns pregnancy, perioperative hypertension and animal studies, not pulmonary hypertension. Non-selective beta-blockade may worsen bronchospasm in lung disease.
- **Pulmonary hypertension with unclear multifactorial mechanism** (score 0.9908, L5): no supporting studies. Beta-blockade may be harmful in some patients with right ventricular dysfunction.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7242419](https://pubmed.ncbi.nlm.nih.gov/7242419/) | 1981 | Case report | The Medical Journal of Australia | A 20-year-old man with malignant hypertension after hallucinogenic drug use developed vasculitis of the renal vessels. The arteritis resolved with prednisone, and minoxidil and labetalol were used for initial blood pressure control. |

The literature retrieved for the pulmonary hypertension predictions is mostly about preeclampsia, perioperative hypertension, beta-blocker toxicity and animal studies. It does not directly address pulmonary hypertension and is therefore not listed here.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 6048 | Alpha Dip Tablet | Strip of 10 tablets | Valid |
| 63253 | DavaIndia Labetalol 100mg Tablet | Strip of 10 tablets | Valid |
| 74736 | Eubet Tablet | Strip of 10 tablets | Valid |
| 94468 | Gravidol Tablet | Strip of 10 tablets | Valid |
| 120858 | Labebet 100mg Tablet | Strip of 10 tablets | Valid |
| 120876 | Lobet 100mg Tablet | Strip of 10 tablets | Valid |
| 121186 | Lablol 100mg Tablet | Strip of 10 tablets | Valid |
| 121628 | Lablol 100mg Injection | Vial of 20 ml Injection | Valid |
| 121877 | Lebatens Tablet | Strip of 10 tablets | Valid |
| 122654 | Lablol 20mg Injection | Vial of 4 ml Injection | Valid |
| 122888 | Labil 20mg Injection | Vial of 4 ml Injection | Valid |
| 123236 | Labetol Tablet | Strip of 10 tablets | Valid |
| 124099 | Labetroy 20mg Injection | Vial of 4 ml Injection | Valid |
| 126998 | Labeta 5mg Injection | Vial of 4 ml Injection | Valid |
| 129476 | Labimeg 20mg Injection | Vial of 4 ml Injection | Valid |
| 154058 | Normadate 50mg Tablet | Strip of 10 tablets | Valid |
| 175101 | Pregnasafe Tablet | Strip of 10 tablets | Valid |
| 204753 | StayHappi Labetalol 100mg Tablet | Strip of 10 tablets | Valid |
| 224250 | Tiplab 20mg Injection | Vial of 4 ml Injection | Valid |
| 251859 | Zybelol 20mg Injection | Vial of 4 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The recorded products cover oral tablets and injectable vials (4 ml and 20 ml). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-labetalol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations in total, covering oral tablets and injectable vials (4 ml and 20 ml)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-labetalol-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: The knowledge graph links labetalol to contraindication with several conditions, including:
  - Liver conditions: liver failure, liver disease, hepatic coma, hepatic encephalopathy
  - Kidney and metabolic conditions: kidney disease, anuria, diabetes mellitus, diabetic ketoacidosis, gout
  - Cardiopulmonary conditions: atrioventricular block, hypotensive disorder, pulmonary emphysema, bronchial disease
  - Others: systemic lupus erythematosus, pancreatitis, gallbladder disease, intraoperative floppy iris syndrome
  
  These should be verified against the official package insert.
- **Drug Interactions**: 240 interactions were identified in total. Major interactions include **epinephrine** and **dolasetron**. Moderate interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), anticholinergics (atropine, hyoscyamine, methscopolamine, dicyclomine), morphine, cimetidine, canagliflozin, dapagliflozin and chlorpropamide.
- **Additional concern**: Non-selective beta-blockade may worsen bronchospasm in lung disease, which is relevant to the pulmonary hypertension predictions.

The package insert warnings could not be obtained for this report. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support for the top prediction is a single 1981 case report, with no registered clinical trials. The high TxGNN score likely reflects similarity to the existing hypertension indication rather than independent evidence. The pulmonary hypertension predictions lack mechanistic support and carry potential safety concerns.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India licences, which are required for safety screening
- Detailed mechanism of action data
- Controlled clinical evidence in malignant renovascular hypertension, including comparison with renin-angiotensin system–targeted therapy
- Clarification of whether this indication is a genuine new use or already covered by the existing hypertension label
- Approved indication text for the India registrations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Labetalol Hcl In Dextrose (labetalol hydrochloride) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=99a715a0-4579-410c-b102-7ef6fab8db55) |
| 2026-12-01 | "There are 20 valid single-ingredient registrations in total, covering oral tablets and inj" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

