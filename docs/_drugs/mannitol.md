---
layout: default
title: Mannitol
parent: Model Prediction Only (L5)
nav_order: 514
evidence_level: L5
indication_count: 9
monitor_inn: "Mannitol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "acute pulmonary heart disease", "exercise-induced malignant hyperthermia", "familial periodic paralysis", "hypokalemic periodic paralysis", "congenital multicore myopathy with external ophthalmoplegia", "moderate multiminicore disease with hand involvement", "nephrogenic diabetes insipidus", "central core myopathy"]
last_modified_at: 2026-11-24
description: "Mannitol: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Relations recorded in the knowledge graph (not label text): congestiv…"
---

# Mannitol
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

## Mannitol: From Intracranial Pressure and Edema Control to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Mannitol is an osmotic agent given by infusion.
The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis**, but there are **0 clinical trials** and only **1 general review** that does not address mannitol treatment, so the evidence is model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Relations recorded in the knowledge graph (not label text): congestive heart failure, brain edema, ocular hypertension, pseudotumor cerebri, intracranial hypertension, cystic fibrosis. The licence records contain no approved indication text. |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mannitol: "Mannitol, when administered intravenously, exerts its osmotic diuretic effect as a solute of relatively small molecular size being largely confined to the extracellular space. Mannitol hinders tubular reabsorption of water and enhances excretion of sodium and chloride by elevating the osmolarity of the glomerular filtrate." ([DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc), label version 2025-08-26; accessed 2026-11-19.) Mannitol is known as an osmotic agent: it stays largely in the blood and extracellular fluid, draws water out of tissue, and increases urine output. This is why it is associated with brain edema and raised intracranial or intraocular pressure.

The predicted disease is a gain-of-function disorder of the vasopressin V2 receptor (AVPR2), in which the kidney retains water and the patient develops low blood sodium. The link to mannitol is weak. Hyponatremia management depends on osmolar and water balance, but mannitol would add an osmotic load and is not an established therapy for this condition. The high TxGNN score is a computational prediction, not evidence of benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26706473](https://pubmed.ncbi.nlm.nih.gov/26706473/) | 2016 | Review | European Journal of Internal Medicine | General review of common pitfalls in evaluating hyponatremia; does not address mannitol treatment or this specific disease |

<!-- review:begin in-lt-20261225-mannitol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Mannitol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02719210](https://clinicaltrials.gov/study/NCT02719210) | High Volume Plasma Exchange in Children With Acute Liver Failure and Acute on Chronic Liver Failure | N/A | Completed | 75 | Institute of liver and Biliary Sciences | 2016-01-01 – 2018-11-30 |
| [NCT02460510](https://clinicaltrials.gov/study/NCT02460510) | Role of Hypertonic Saline Versus Mannitol in the Management of Raised Intracranial Pressure in Patients With ALF | N/A | Completed | 52 | Institute of Liver and Biliary Sciences | 2014-06 – 2015-11 |
| [NCT02718079](https://clinicaltrials.gov/study/NCT02718079) | High-Volume Plasma Exchange Versus Standard Medical Treatment in Patients With Acute Liver Failure | N/A | Completed | 40 | Institute of liver and Biliary Sciences | 2016-12-30 – 2018-10-18 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-mannitol-1 -->

## India Market Information

The licence records contain no approved indication text. All eight licences are single-ingredient mannitol infusions.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 3476 | Axatol 20IU Infusion | Bottle of 100 ml Infusion | Valid |
| 87612 | Fabitol 20% Infusion | Bottle of 100 ml Infusion | Valid |
| 133576 | Mannitol 20% Infusion | Bottle of 350 ml Infusion | Valid |
| 134062 | Manitol 20% Infusion | Bottle of 350 ml Infusion | Valid |
| 134615 | Mannitol IP 20% Infusion | Bottle of 350 ml Infusion | Valid |
| 135356 | Manogyl 10% Infusion | Bottle of 100 ml Infusion | Valid |
| 137907 | Mannitol 20% Infusion | Bottle of 100 ml Infusion | Valid |
| 138354 | Manilup 20% Infusion | Bottle of 100 ml Infusion | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-mannitol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mannitol the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 100 ml Infusion | 5 |
| Pack and dosage form | bottle of 350 ml Infusion | 3 |
| Strength (first ingredient only, as recorded) | Mannitol (20% w/v) | 6 |
| Strength (first ingredient only, as recorded) | Mannitol (20IU) | 1 |
| Strength (first ingredient only, as recorded) | Mannitol (10% w/v) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mannitol-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report, so please refer to the package insert for label safety information.

- **Knowledge-graph contraindication relations (not label text):** liver failure, hepatic coma and encephalopathy, liver disease, anuria, impaired renal function, pulmonary edema, intracranial hemorrhage, thrombocytopenia, neutropenia, agranulocytosis, anemia, porphyria, gallbladder disease, sleep apnea syndromes, anxiety and related disorders, and substance-related disorders.
- **Drug interactions:** 249 interactions were recorded. Examples include a Major interaction with amikacin, and Moderate interactions with lamivudine, formoterol, salbutamol, captopril, benazepril, carbamazepine, citalopram, canagliflozin and dapagliflozin.
- **Disease-specific concern:** mannitol causes osmotic diuresis and can expand intravascular volume. For this predicted indication, this adds an osmotic load and could worsen the underlying water and sodium imbalance.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a computational score. No trials exist, the single paper does not study mannitol in this disease, and the osmotic action does not logically fit a disorder of excess water retention.

**To proceed, the following is needed:**
- Label warnings and contraindications from the India package inserts
- Mechanism of action data
- A mechanistic or preclinical rationale showing why an osmotic diuretic could help in AVPR2 gain-of-function disease
- Any case-level or clinical data on mannitol use in this condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Osmitrol (mannitol) prescribing information, Baxter Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d914965-7001-45cb-ba51-d7c5964b05bc) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

