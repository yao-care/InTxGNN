---
layout: default
title: Ivabradine
parent: Model Prediction Only (L5)
nav_order: 458
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Ivabradine: predicted new indication Hypertrichosis (disease) (evidence level L5). Approved use: Not stated in the India license data compiled for this report"
monitor_inn: "Ivabradine"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Ivabradine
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

## Ivabradine: From Cardiovascular Use (Heart Failure / Heart-Rate Control) to hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Ivabradine is a heart-rate-lowering drug that blocks HCN channels (the If current) in the sinoatrial node, and it is widely marketed in India. The TxGNN model predicts it may be effective for **hypertrichosis**, but **no clinical trials and no publications** currently support this direction. The prediction is a network-based computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India license data compiled for this report (the licensed product names, e.g. "Beat HF", suggest heart failure use) |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ivabradine: "Corlanor blocks the hyperpolarization-activated cyclic nucleotide-gated (HCN) channel responsible for the cardiac pacemaker I f current, which regulates heart rate. In clinical electrophysiology studies, the cardiac effects were most pronounced in the sinoatrial (SA) node, but prolongation of the AH interval has occurred as has PR interval prolongation." ([DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d), label version 2026-11-09; accessed 2026-11-19.) Based on known pharmacology, ivabradine inhibits HCN channels (the If current) in the sinoatrial node, which lowers heart rate. Its established use is cardiovascular.

Mechanistically, the link to hypertrichosis is weak. There is no established connection between HCN channel inhibition and hair follicle biology or hair growth regulation. HCN channel expression in hair follicles is not an established pathway. Hypertrichosis is a known adverse effect of some drugs (for example minoxidil), but that is unrelated to HCN inhibition.

The high score (0.9979) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or a true mechanistic relationship. The other top predictions follow the same pattern. They are mostly congenital or genetic conditions that a heart-rate-lowering ion channel blocker is unlikely to correct:

| Rank | Predicted Disease | Score | Assessment |
|---|---|---|---|
| 2 | Ambras type hypertrichosis universalis congenita | 0.9972 | Genetic rearrangement near TRPS1 (chromosome 8q22); no plausible link to HCN blockade |
| 3 | Malformation syndrome with odontal and/or periodontal component | 0.9972 | Broad developmental category; no known role of ivabradine in tooth or periodontal development |
| 4 | Syndrome with a Dandy-Walker malformation as major feature | 0.9970 | Structural brain malformation; not a plausible pharmacological target |
| 5 | Isolated genetic hair shaft abnormality | 0.9969 | Structural keratin or protein defects; no link to HCN channels |
| 6 | Nephrogenic syndrome of inappropriate antidiuresis | 0.9908 | Caused by gain-of-function AVPR2 mutations; ivabradine does not act on this pathway |

<!-- review:begin in-lt-20261225-ivabradine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ivabradine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01022463](https://clinicaltrials.gov/study/NCT01022463) | Effect of Ivabradine on Heart Rate & Effort Tolerance in Mitral Stenosis in Sinus Rhythm | Phase 3 | Completed | 50 | G. B. Pant Hospital | 2009-11 – 2010-10 |
| [NCT02294292](https://clinicaltrials.gov/study/NCT02294292) | Therapeutic Approach to Diastolic Dysfunction in Chronic Liver Disease Patients and Its Impact on Morbidity and Mortality | N/A | Completed | 189 | Institute of Liver & Biliary Sciences | 2014-07-01 – 2016-08-31 |
| [NCT04111133](https://clinicaltrials.gov/study/NCT04111133) | Ivabradine in Cirrhotic Cardiomyopathy | N/A | Active Not Recruiting | 153 | Postgraduate Institute of Medical Education and Research | 2020-01-01 – 2026-12-31 |
| [NCT06505668](https://clinicaltrials.gov/study/NCT06505668) | Effect of Atenolol Versus Ivabradine on HRV in TRS Patients on Clozapine With Tachycardia: A Randomised Control Trial. | N/A | Unknown | 40 | All India Institute of Medical Sciences | 2023-08-01 – 2025-06-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ivabradine-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text was empty for all of them.

<!-- review:begin in-lic-20261124c-ivabradine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations were found." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-ivabradine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 5322 | Albadin 5mg Tablet | Strip of 10 tablets | Valid |
| 25936 | Beat HF 5 Tablet | Strip of 10 tablets | Valid |
| 28413 | Beat HF 7.5 Tablet | Strip of 10 tablets | Valid |
| 31731 | Bradinita 5mg Tablet | Strip of 10 tablets | Valid |
| 42985 | Cardifill 7.5 Tablet | Strip of 10 tablets | Valid |
| 44225 | Cgbrad 5mg Tablet | Strip of 10 tablets | Valid |
| 62046 | DavaIndia Ivabradine 5mg Tablet | Strip of 10 tablets | Valid |
| 96609 | Genericart Ivabradine Hydrochloride 5mg Tablet | Strip of 10 tablets | Valid |
| 108083 | Ivanode OD 10mg Tablet | Strip of 10 tablets | Valid |
| 108141 | Irban OD 10 Tablet PR | Strip of 10 Tablet pr | Valid |
| 108150 | Ivabratco 5 Tablet | Strip of 10 tablets | Valid |
| 108395 | Ivabid OD 15mg Tablet | Strip of 10 tablets | Valid |
| 108523 | Ivaniche 15mg Tablet | Strip of 10 tablets | Valid |
| 108930 | Ivabrad M 5mg/25mg Tablet | Strip of 10 tablets | Valid |
| 109084 | Ivabrate 5mg Tablet | Strip of 10 tablets | Valid |
| 109853 | Ivamax 7.5 Tablet | Strip of 10 tablets | Valid |
| 111852 | Ivaford 7.5mg Tablet | Strip of 15 tablets | Valid |
| 112119 | Ivagold 5 Tablet | Strip of 10 tablets | Valid |
| 206226 | StayHappi Ivabradine 5mg Tablet | Strip of 10 tablets | Valid |
| 234805 | Vabcard 5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral tablets.

<!-- review:begin in-lf-20261225-ivabradine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ivabradine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Pack and dosage form | strip of 10 Tablet pr | 1 |
| Strength (first ingredient only, as recorded) | Ivabradine (5mg) | 12 |
| Strength (first ingredient only, as recorded) | Ivabradine (7.5mg) | 4 |
| Strength (first ingredient only, as recorded) | Ivabradine (15mg) | 2 |
| Strength (first ingredient only, as recorded) | Ivabradine (10mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ivabradine-1 -->

## Safety Considerations

- **Drug Interactions**: 138 interactions were recorded. The listing includes several Major-level interactions, for example:
  - Aprepitant
  - Clarithromycin
  - Cisapride
  - Clotrimazole
  - Cobicistat
  - Dolasetron
  - Granisetron
  - Levofloxacin
  - Ondansetron
  - Palonosetron
  - Papaverine
  
  Moderate-level interactions include famotidine, ranitidine, cimetidine, nizatidine, dexamethasone, miconazole, metreleptin and troglitazone.

Please refer to the package insert for warnings and contraindications, as this information was not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials or publications, and the mechanistic link between HCN channel inhibition and hypertrichosis, or any of the other top-ranked conditions, is not plausible. The drug's established safety profile does not justify pursuing a new indication without supporting evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator, which are required for safety screening
- Detailed mechanism-of-action data
- Preclinical evidence of HCN channel involvement in hair follicle biology
- Evidence of route compatibility and similarity to the original indication
- An approved-indication statement for the India licenses

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for ivabradine is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Corlanor (ivabradine) prescribing information, Amgen Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92018a65-38f6-45f7-91d4-a34921b81d0d) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

