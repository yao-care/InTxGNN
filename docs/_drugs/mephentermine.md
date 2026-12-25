---
layout: default
title: Mephentermine
parent: Model Prediction Only (L5)
nav_order: 525
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Mephentermine: predicted new indication Postural orthostatic tachycardia syndrome (evidence level L5). Approved use: Hypotensive disorder"
monitor_inn: "Mephentermine"
predicted_indications: ["postural orthostatic tachycardia syndrome", "sinoatrial node disease", "sinoatrial block", "variably protease-sensitive prionopathy"]
---

# Mephentermine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Mephentermine: From Hypotensive Disorder to Postural Orthostatic Tachycardia Syndrome
{: .text-alpha }

## One-Sentence Summary

Mephentermine is an indirect sympathomimetic originally used to treat low blood pressure (hypotensive disorder).
The TxGNN model predicts it may be effective for **postural orthostatic tachycardia syndrome (POTS)**,
but currently there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the computational model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypotensive disorder (the registration records compiled for this report contain no approved indication text) |
| Predicted New Indication | Postural orthostatic tachycardia syndrome |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of mephentermine as: Adrenergic receptor agonist ([ChEMBL CHEMBL3184799 (mephentermine sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184799), CC BY-SA 3.0; accessed 2026-12-01.) Based on general pharmacology, mephentermine is an indirect sympathomimetic that releases endogenous norepinephrine and has alpha- and beta-adrenergic effects. This raises blood pressure and vascular tone, which is why it is used for low blood pressure.

In POTS, standing up causes blood to pool in the lower body and the heart rate rises sharply. Raising vascular tone could, in theory, counter the pooling and the orthostatic blood pressure component. This is the main reason the prediction looks plausible.

However, the same mechanism is likely to push the heart rate higher, and a rapid heart rate is the defining feature of POTS. The net effect is therefore uncertain and could be harmful. The high score of 0.9984 is a computational prediction only, and no trials or literature were found to back it up.

Other lower-ranked predictions were also generated, but they are weaker:
- **Sinoatrial node disease** (score 0.9933) and **sinoatrial block** (score 0.9933): a stimulant of heart rate might theoretically help a slow heartbeat, but it carries arrhythmia risk and established treatments are better supported. These two predictions are likely correlated and add little independent support.
- **Variably protease-sensitive prionopathy** (score 0.9911): no plausible mechanistic link was identified, and this is likely a false positive.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 133933 | Mephentine 30mg Injection | Vial of 10 ml Injection | Valid |
| 136078 | Mephentine 15mg Injection | Vial of 1 ml Injection | Valid |
| 179666 | Phentin 15mg Injection | Vial of 1 ml Injection | Valid |
| 214828 | Termin 30mg Injection | Vial of 10 ml Injection | Valid |
| 216311 | Termin 15mg Injection | Vial of 1 ml Injection | Valid |
| 216899 | Termiva Injection | Vial of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, mephentermine is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124b-mephentermine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "A sixth valid single-ingredient registration (216899, Termiva Injection, vial of 10 ml) is also on record. All six registrations are injectable products, and none is cancelled." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-mephentermine-1 -->

<!-- review:begin in-lf-20261225-mephentermine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mephentermine the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 10 ml Injection | 3 |
| Pack and dosage form | vial of 1 ml Injection | 3 |
| Strength (first ingredient only, as recorded) | Mephentermine (30mg) | 3 |
| Strength (first ingredient only, as recorded) | Mephentermine (15mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mephentermine-1 -->

## Safety Considerations

- **Drug Interactions**: 64 interactions are recorded. All of those reviewed are rated Moderate. They mainly involve:
  - Diabetes medicines: acarbose, metformin, pioglitazone, glimepiride, chlorpropamide, insulins (aspart, degludec, detemir, glargine)
  - GLP-1 and DPP-4 agents: albiglutide, dulaglutide, semaglutide, lixisenatide, alogliptin, linagliptin
  - SGLT2 inhibitors: canagliflozin, dapagliflozin, empagliflozin
  - Other stimulant or appetite-suppressant drugs: phentermine, diethylpropion
- **Cardiac caution**: As a sympathomimetic, mephentermine carries a risk of arrhythmia and rapid heart rate. This matters for all of the predicted indications, particularly POTS and sinoatrial conditions.

Please refer to the package insert for other safety information, including warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no supporting clinical trials or literature (evidence level L5). The drug's likely effect of raising heart rate conflicts with the core feature of POTS, so benefit is uncertain and harm is possible. Package insert safety information is also still missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator or manufacturer (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank to allow a proper mechanistic analysis
- Approved indication text for the registered products
- A literature and clinical trial search for sympathomimetics in POTS to see whether any supporting or opposing evidence exists
- A cardiac safety assessment (heart rate and arrhythmia risk) before any exploratory study is considered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3184799 (mephentermine sulfate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3184799) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

