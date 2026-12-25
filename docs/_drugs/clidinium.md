---
layout: default
title: Clidinium
parent: Model Prediction Only (L5)
nav_order: 192
evidence_level: L5
indication_count: 9
monitor_inn: "Clidinium"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "gastroduodenitis", "myasthenia gravis with thymus hyperplasia", "myasthenia, limb-girdle, autoimmune", "neonatal myasthenia gravis", "autoimmune disease of peripheral nervous system", "disease of receptor activity", "large intestine disease"]
last_modified_at: 2026-11-24
description: "Clidinium: predicted new indication cauda equina syndrome (evidence level L5). In India: at least 20 listed products"
---

# Clidinium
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

## Clidinium: Muscarinic antagonist (quaternary anticholinergic) → cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Clidinium is a quaternary anticholinergic (muscarinic antagonist) that is marketed in India in fixed-dose tablets.
The TxGNN model predicts it may be relevant for **cauda equina syndrome**, with a prediction score of 0.9993.
There are **no clinical trials and no publications** on this disease, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | cauda equina syndrome |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of clidinium as: Muscarinic acetylcholine receptor M3 antagonist; Muscarinic acetylcholine receptor M1 antagonist ([ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950), CC BY-SA 3.0; accessed 2026-12-01.) Clidinium is known as a quaternary anticholinergic that blocks muscarinic receptors, which reduces smooth muscle spasm and secretion in the gut.

Cauda equina syndrome involves nerve root compression that often leads to bladder and bowel dysfunction. In principle, an antimuscarinic could ease detrusor or bowel overactivity symptoms. This would be symptom relief only. It would not treat the underlying compression, which needs urgent decompression.

No trials or publications support this use. The prediction should be treated as a hypothesis only. Other antimuscarinics with established bladder evidence, such as oxybutynin and solifenacin, are more natural candidates for such symptoms.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

The data compiled for this report show 20 valid licences, and this list may be partial. The licence records carry no approved-indication text. All listed products are oral tablets.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 11104 | Avidip 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 35759 | Cibiriv Tablet | Strip of 10 tablets | Valid |
| 38061 | Coldax 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 39483 | Calm Spas Tablet | Strip of 10 tablets | Valid |
| 43601 | Chlosan Forte 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 46448 | Clibtab D 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 46752 | Clipoxt 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 86687 | Famish Tablet | Strip of 10 tablets | Valid |
| 94491 | Gutrex D 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 102134 | Gesispas AC 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 124838 | Lipox Plus Tablet | Strip of 10 tablets | Valid |
| 152510 | Noribs Tablet | Strip of 10 tablets | Valid |
| 159452 | Nedee 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 167483 | Orlidox-D Tablet | Strip of 10 tablets | Valid |
| 179708 | Pylonorm Tablet | Strip of 10 tablets | Valid |
| 201867 | Spasburg-D Tablet | Strip of 10 tablets | Valid |
| 202677 | Surex D Tablet | Strip of 30 tablets | Valid |
| 208220 | StayHappi Clidinium+Chlordiazepoxide+Dicyclomine 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 241051 | Vepoxid CD 2.5mg/5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 247490 | Zibra 2.5 mg/5 mg/10 mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-clidinium-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Clidinium the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 19 |
| Pack and dosage form | strip of 30 tablets | 1 |
| Strength (first ingredient only, as recorded) | Clidinium (2.5mg) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-clidinium-1 -->

## Safety Considerations

- **Disease-level cautions (from relationship data, not label text)**: Clidinium is recorded as contraindicated or to be used with caution in several conditions. Those relevant here include angle-closure glaucoma, myasthenia gravis, benign prostatic hyperplasia, coronary artery disease, hypertension, gastric ulcer, liver disease, kidney disease, gallbladder disease, porphyria, psychotic and anxiety disorders, and sleep apnoea or lung disease.
- **Drug Interactions**: 192 interactions are recorded. Most of those listed are moderate. They include other anticholinergics (aclidinium, hyoscyamine, amitriptyline), opioids (fentanyl, codeine, tramadol, hydrocodone, alfentanil, dihydrocodeine, loperamide), sedating antihistamines (acrivastine, phenyltoloxamine), ethanol, amantadine, botulinum toxin type A, acetylcholine, phenylephrine and acebutolol. Minor interactions include acetaminophen and hydrochlorothiazide.
- **Specific concern for this prediction**: Anticholinergics can cause urinary retention. In a condition that already affects bladder function, this would need careful monitoring.

Please also refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9993), but no trial or publication studies clidinium in cauda equina syndrome. The mechanistic link is only symptomatic and theoretical, and the evidence level is L5.

**To proceed, the following is needed:**
- Any clinical or preclinical data on clidinium in neurogenic bladder or bowel dysfunction
- Mechanism of action data for clidinium
- Package insert warnings and contraindications
- A comparison against established antimuscarinic options and a plan to monitor for urinary retention

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200950 (clidinium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200950) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

