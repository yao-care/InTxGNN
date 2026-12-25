---
layout: default
title: Ranolazine
parent: Model Prediction Only (L5)
nav_order: 727
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Ranolazine: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not stated in the Indian license records"
monitor_inn: "Ranolazine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ranolazine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Ranolazine: From Chronic Angina to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Ranolazine is an anti-anginal drug that is widely marketed in India as a single-ingredient product. The TxGNN model predicts it may be effective for **Nephrogenic Syndrome of Inappropriate Antidiuresis (NSIAD)**, but the prediction is computational only: **0 clinical trials** and **0 publications** currently support it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Indian license records (approved indication text is empty for all registrations) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ranolazine: "The mechanism of action of ranolazine's antianginal effects has not been determined. Ranolazine has anti-ischemic and antianginal effects that do not depend upon reductions in heart rate or blood pressure. It does not affect the rate-pressure product, a measure of myocardial work, at maximal exercise." ([DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e), label version 2025-01-29; accessed 2026-11-19.) Ranolazine is generally known as a late sodium current (INaLate) inhibitor used for angina, but this could not be confirmed from the compiled data, and its efficacy in the original indication is not documented here.

NSIAD is a rare disorder caused by gain-of-function mutations in the vasopressin V2 receptor (AVPR2). These mutations cause water retention and low blood sodium (hyponatremia) even though vasopressin levels are not elevated. No direct pathway linking late sodium current inhibition to V2 receptor signalling or renal water handling has been established.

The very high TxGNN score (0.9965) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not a validated mechanism. The prediction should be treated as a hypothesis only.

<!-- review:begin in-lt-20261225-ranolazine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ranolazine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01555164](https://clinicaltrials.gov/study/NCT01555164) | A Phase 3 Study of Ranolazine in Subjects With Type 2 Diabetes Who Are Inadequately Controlled on Metformin Alone | Phase 3 | Completed | 442 | Diabetomics India · DHL Research Centre, 2nd Floor · Dia Care- A Complete Diabetes Care Center and 19 more | 2012-06 – 2013-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ranolazine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 22108 | Axecor 500mg Tablet | Strip of 10 tablets | Valid |
| 24760 | Axecor 1000mg Tablet | Strip of 10 tablets | Valid |
| 34980 | Cartinex Tablet ER | Strip of 10 tablet er | Valid |
| 102188 | Genericart Ranolazine 500mg Tablet SR | Strip of 10 tablet sr | Valid |
| 153647 | Nexzine 500mg Tablet | Strip of 10 tablets | Valid |
| 156848 | Nefazor XR 500 Tablet | Strip of 10 tablet er | Valid |
| 184227 | Ranolaz 500mg Tablet SR | Strip of 10 tablet sr | Valid |
| 184371 | Ranogard Tablet ER | Strip of 10 tablet er | Valid |
| 184610 | Rolazin 500mg Tablet | Strip of 10 tablets | Valid |
| 185355 | Rozo 500 ER Tablet | Strip of 10 tablet er | Valid |
| 185457 | Renolzin 500 SR Tablet | Strip of 10 tablet sr | Valid |
| 185675 | Rolazin Tablet ER | Strip of 10 tablet er | Valid |
| 186021 | Ranowin 500mg Tablet ER | Strip of 10 tablet er | Valid |
| 187424 | Ranozex 1gm Tablet ER | Strip of 10 tablet er | Valid |
| 188321 | Razine 500mg Tablet | Strip of 10 tablets | Valid |
| 192148 | Ranofit 100mg Tablet | Strip of 10 tablets | Valid |
| 194044 | Ranomeg 1000mg Tablet | Strip of 10 tablets | Valid |
| 194783 | Riyolazine 500 Tablet ER | Strip of 10 tablet er | Valid |
| 195899 | Ranomine 1000mg Tablet XR | Strip of 10 tablet xr | Valid |
| 202118 | Stozina 500mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-ranolazine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ranolazine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablet er | 8 |
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | strip of 10 tablet sr | 3 |
| Pack and dosage form | strip of 10 tablet xr | 1 |
| Strength (first ingredient only, as recorded) | Ranolazine (500mg) | 15 |
| Strength (first ingredient only, as recorded) | Ranolazine (1000mg) | 4 |
| Strength (first ingredient only, as recorded) | Ranolazine (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ranolazine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (derived from drug-disease edges in the knowledge graph, not from label text): long QT syndrome, familial long QT syndrome, torsades de pointes, kidney disease, pyoureter, cirrhosis of liver.
- **Drug Interactions**: 233 interactions were recorded. Major-level interactions among those listed include:
  - Aprepitant
  - Dexamethasone
  - Clarithromycin
  - Dolasetron
  - Eliglustat

  Moderate-level examples include famotidine, metformin, loperamide, canagliflozin, dapagliflozin and empagliflozin. Interactions likely involve CYP3A4/P-gp pathways and QT prolongation, and would need careful assessment in a hyponatremic population.

Please refer to the package insert for label warnings and contraindications, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on model output (Evidence Level L5), with no clinical trials or literature, no established mechanistic link to V2 receptor biology, and safety signals (QT-related and renal contraindications) that are relevant to the target population.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian licences (currently blocking safety screening)
- Confirmed mechanism of action data, and a plausible mechanistic link to AVPR2 or renal water handling
- Preclinical or in vitro evidence testing ranolazine in NSIAD-relevant models
- A literature and clinical trial search for any supporting evidence
- A pharmacokinetic and QT-risk assessment in patients with hyponatremia or renal impairment
- Assessment of route compatibility (oral extended-release tablets are the only forms marketed)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aspruzyo Sprinkle (ranolazine) prescribing information, SUN PHARMACEUTICAL INDUSTRIES, INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dd9f81e4-50da-4551-aed5-559d304df42e) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

