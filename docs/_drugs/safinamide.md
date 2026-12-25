---
layout: default
title: Safinamide
parent: Model Prediction Only (L5)
nav_order: 760
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Safinamide"
predicted_indications: ["Rasmussen subacute encephalitis", "myelitis", "PLA2G6-associated neurodegeneration"]
description: "Safinamide: predicted new indication Rasmussen subacute encephalitis (evidence level L5). In India: 6 listed products (6 not discontinued)"
---

# Safinamide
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

## Safinamide: Rasmussen subacute encephalitis
{: .text-alpha }

## One-Sentence Summary

Safinamide is a reversible MAO-B inhibitor, originally used to treat Parkinson disease and related parkinsonian syndromes.
The TxGNN model predicts it may be effective for **Rasmussen subacute encephalitis**,
but **no clinical trials and no publications** currently support this direction. It is a model-based prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rasmussen subacute encephalitis |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for safinamide: "The precise mechanism by which XADAGO exerts its therapeutic effects in PD is unknown. XADAGO is an inhibitor of monoamine oxidase B (MAO-B). Inhibition of MAO-B activity, by blocking the catabolism of dopamine, is thought to result in an increase in dopamine levels and a subsequent increase in dopaminergic activity in the brain." ([DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2), label version 2026-10-05; accessed 2026-11-19.) Based on known pharmacology, safinamide is a reversible MAO-B inhibitor that also blocks voltage-gated sodium channels and modulates glutamate release. Its efficacy in Parkinson disease is established.

Rasmussen encephalitis is a rare, immune-mediated chronic encephalitis. It causes inflammation in one cerebral hemisphere and refractory focal seizures. In theory, sodium channel blockade and reduced glutamate release could dampen neuronal hyperexcitability and seizures. However, nothing suggests safinamide addresses the underlying T-cell-mediated pathology, so the mechanistic link is speculative. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Two other candidates were also predicted:
- **Myelitis** (score 0.9946): the possible rationale is neuroprotection through glutamate inhibition, sodium channel blockade and reduced oxidative stress. This is untested in myelitis, and the causes of myelitis vary widely.
- **PLA2G6-associated neurodegeneration** (score 0.9922): the parkinsonian features overlap with safinamide's original use, so symptomatic benefit in later-onset cases with parkinsonism is plausible. This is the most coherent of the three, but there is still no direct evidence, and disease-modifying effects are unsupported.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-safinamide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Safinamide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00605683](https://clinicaltrials.gov/study/NCT00605683) | MOTION, Safinamide in Early IPD, as add-on to Dopamine Agonist | Phase 3 | Completed | 679 | Krishna Institute of Medical Sciences · Nizam's Institute of Medical Sciences · Mallikatta Neuro and Research Centre and 5 more | 2007-11 – 2012-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-safinamide-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 200331 | Safion 50mg Tablet | Strip of 10 tablets | Valid |
| 201255 | Safion 100mg Tablet | Strip of 10 tablets | Valid |
| 243785 | Xafinact 50 Tablet | Strip of 10 tablets | Valid |
| 243852 | Xafinact 100 Tablet | Strip of 10 tablets | Valid |
| 246661 | Zafimove 50mg Tablet | Strip of 10 tablets | Valid |
| 247222 | Zafimove 100 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All registrations are single-ingredient oral tablets.

<!-- review:begin in-lic-20261124b-safinamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "One further registration, 200331 (Safion 50mg Tablet, Intas Pharmaceuticals Ltd), is also valid. All six registrations are single-ingredient oral tablets." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-safinamide-1 -->

<!-- review:begin in-lf-20261225-safinamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Safinamide the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 6 |
| Strength (first ingredient only, as recorded) | Safinamide (100mg) | 3 |
| Strength (first ingredient only, as recorded) | Safinamide (50mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-safinamide-1 -->

## Safety Considerations

**Drug Interactions**: 110 interactions were identified in total. The first 20 retrieved include one Major and 19 Moderate interactions.
- **Major**: Bupropion
- **Moderate, antidiabetic agents**: chlorpropamide, glimepiride, acetohexamide, nateglinide, repaglinide, empagliflozin, and multiple insulin products (aspart, degludec, detemir, glargine, glulisine, human isophane, human regular, human inhaled rapid-acting)
- **Moderate, other**: isometheptene, diethylpropion, phentermine, metoclopramide, rosuvastatin

Please refer to the package insert for warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or publications and the mechanistic link is speculative. The evidence level is L5. Package insert warnings and contraindications are also missing, so safety screening cannot proceed.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source
- Detailed mechanism of action data (for example from DrugBank)
- A literature and trial search for Rasmussen encephalitis, and for PLA2G6-associated neurodegeneration, which is the most plausible alternative candidate
- Preclinical or mechanistic evidence showing an effect on the immune-mediated pathology
- Route and dosage compatibility assessment for the new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xadago (safinamide mesylate) prescribing information, MDD US Operations LLC, a subsidiary of Supernus Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c4d65f28-983f-42b4-bb23-023ae0fe81b2) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

