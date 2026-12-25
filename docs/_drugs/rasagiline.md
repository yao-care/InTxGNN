---
layout: default
title: Rasagiline
parent: Model Prediction Only (L5)
nav_order: 728
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Rasagiline: predicted new indication PLA2G6-associated neurodegeneration (evidence level L5). Approved use: Parkinson disease"
monitor_inn: "Rasagiline"
predicted_indications: ["PLA2G6-associated neurodegeneration", "Rasmussen subacute encephalitis", "myelitis", "paralysis agitans, juvenile, of Hunt", "transaldolase deficiency", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis"]
---

# Rasagiline
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Rasagiline: From Parkinson Disease to PLA2G6-Associated Neurodegeneration
{: .text-alpha }

## One-Sentence Summary

Rasagiline is an irreversible MAO-B inhibitor, originally used to treat Parkinson disease and related parkinsonian syndromes.
The TxGNN model predicts it may be effective for **PLA2G6-associated neurodegeneration**, but **no clinical trials and no publications** currently support this direction. The prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Parkinson disease (the data compiled for this report also lists related parkinsonian syndromes; no approved indication text is available from Indian licences) |
| Predicted New Indication | PLA2G6-associated neurodegeneration |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rasagiline: "AZILECT is a selective, irreversible MAO-B inhibitor indicated for the treatment of idiopathic Parkinson’s disease. The results of a clinical trial designed to examine the effects of AZILECT on blood pressure when it is administered with increasing doses of tyramine indicates the functional selectivity can be incomplete when healthy subjects ingest large amounts of tyramine while receiving recommended doses of AZILECT. […] In ex vivo animal studies in brain, liver, and intestinal tissues, rasagiline was shown to be a potent, irreversible monoamine oxidase type B (MAO-B) selective inhibitor." ([DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60), label version 2020-06-30; accessed 2026-11-19.) Based on known pharmacology, rasagiline is an irreversible MAO-B inhibitor. It raises dopamine availability in the brain and provides symptomatic relief in Parkinson disease.

PLA2G6-associated neurodegeneration includes infantile neuroaxonal dystrophy and PLA2G6-related dystonia-parkinsonism (PARK14). A plausible link therefore exists for the parkinsonian features of the late-onset forms.

However, the underlying pathology (defective phospholipid remodelling, iron accumulation, alpha-synuclein pathology) is not addressed by MAO-B inhibition. The very high score likely reflects network proximity to the parkinsonism indications rather than disease-modifying biology. At best, the drug might offer symptomatic benefit in selected patients.

**Other predictions reviewed (all without trials or literature):**

| Predicted Indication | TxGNN Score | Evidence Level | Assessment |
|------|------|------|------|
| Paralysis agitans, juvenile, of Hunt | 0.9925 | L5 | Within the parkinsonism spectrum. This is closer to an extension of the existing indication than true repurposing, and needs juvenile and paediatric safety and efficacy confirmation. Recommendation: Research Question |
| Rasmussen subacute encephalitis | 0.9956 | L5 | No clear mechanistic rationale for a T-cell-mediated disease. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence |
| Myelitis | 0.9932 | L5 | No established anti-inflammatory role. Only indirect preclinical neuroprotection |
| Transaldolase deficiency | 0.9919 | L5 | No mechanistic link. Hepatic involvement would need caution given rasagiline's CYP1A2 metabolism |
| Perisylvian polymicrogyria with cerebellar hypoplasia and arthrogryposis | 0.9901 | L5 | A structural malformation is not expected to respond to a symptomatic MAO-B inhibitor |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 6734 | Afrelect 0.5mg Tablet | Strip of 10 tablets | Valid |
| 8858 | Afrelect 1mg Tablet | Strip of 10 tablets | Valid |
| 184302 | Rasalect 0.5 Tablet | Strip of 10 tablets | Valid |
| 184402 | Rasalect 1 Tablet | Strip of 10 tablets | Valid |
| 184676 | Relgin 0.5 Tablet | Strip of 10 tablets | Valid |
| 184809 | Relgin 1 Tablet | Strip of 10 tablets | Valid |
| 187644 | Rasagin 1mg Tablet | Strip of 30 tablets | Valid |
| 189450 | Rasipar 0.5mg Tablet | Strip of 10 tablets | Valid |
| 189515 | Rasagin 0.5mg Tablet | Strip of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, rasagiline is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-rasagiline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient oral registrations exist in total." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-rasagiline-1 -->

<!-- review:begin in-lf-20261225-rasagiline-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Rasagiline the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 7 |
| Pack and dosage form | strip of 30 tablets | 2 |
| Strength (first ingredient only, as recorded) | Rasagiline (0.5mg) | 5 |
| Strength (first ingredient only, as recorded) | Rasagiline (1mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-rasagiline-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text):** hypertension and hypertensive disorder; multiple system atrophy; postural orthostatic tachycardia syndrome; orthostatic hypotension; drug-induced dyskinesia; epilepsy; bipolar disorder and major affective disorder; liver disease; gallbladder disease; melanoma; phaeochromocytoma and sympathetic paraganglioma; and several cancers (duodenum, small intestine, heart, adrenal gland).
- **Drug Interactions:** 137 interactions were recorded. Examples:
  - **Major:** bupropion, morphine.
  - **Moderate:** epinephrine, cimetidine, phentermine, diethylpropion, dronabinol, obeticholic acid, chlorpropamide, glimepiride, and multiple insulin products (aspart, degludec, detemir, glargine, glulisine, human isophane, human regular, inhaled).

Please refer to the package insert for full label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials or literature. The mechanistic link is weak because MAO-B inhibition does not address the core pathology of PLA2G6-associated neurodegeneration. The juvenile parkinsonism prediction is the most coherent but is essentially an extension of the existing indication.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian products (a blocking gap for safety screening)
- Detailed mechanism of action data
- Case series, natural-history data, or preclinical evidence for MAO-B inhibition in PLA2G6-related dystonia-parkinsonism
- Juvenile and paediatric safety and efficacy data if the juvenile parkinsonism direction is pursued
- Review of hepatic safety, since liver disease appears among the graph-derived contraindications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Azilect (rasagiline mesylate) prescribing information, Teva Neuroscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a40d0e73-3f9f-4b01-979d-402c9cdaeb60) |
| 2026-12-01 | "Nine valid single-ingredient oral registrations exist in total." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

