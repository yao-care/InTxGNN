---
layout: default
title: Isosorbide Dinitrate
parent: Model Prediction Only (L5)
nav_order: 452
evidence_level: L5
indication_count: 10
monitor_inn: "Isosorbide dinitrate"
predicted_indications: ["alopecia", "congenital hypotrichosis milia", "hypotrichosis simplex of the scalp", "pulmonary hypertension", "diffuse alopecia areata", "vascular disease", "hypertrichosis (disease)", "kyphoscoliotic heart disease", "visceral calciphylaxis", "venous thoracic outlet syndrome"]
last_modified_at: 2026-11-24
description: "Isosorbide Dinitrate: predicted new indication Alopecia (evidence level L5). Approved use: Not stated in the licence records"
---

# Isosorbide Dinitrate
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

## Isosorbide Dinitrate: From a Marketed Nitrate Vasodilator (Indication Not Stated in Licence Records) to Alopecia
{: .text-alpha }

## One-Sentence Summary

Isosorbide dinitrate is a nitric oxide (NO) donor that is marketed in India under many licences, but the licence records compiled for this report do not state an approved indication. The TxGNN model predicts it may be useful for **alopecia**, with a very high score. There are **0 clinical trials** and **0 publications** for this prediction, so it rests on model output alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence records |
| Predicted New Indication | Alopecia |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for hydralazine hydrochloride and isosorbide dinitrate (a combination product containing isosorbide dinitrate): "Isosorbide dinitrate is a vasodilator affecting both arteries and veins." ([DailyMed: Bidil (hydralazine hydrochloride and isosorbide dinitrate) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e1e63cd5-d1e4-4af5-bad5-1ad41ea46b00), label version 2025-11-30; accessed 2026-11-19.) Isosorbide dinitrate is generally understood as an NO donor. NO release raises cGMP and relaxes vascular smooth muscle.

A speculative link is that this vasodilation could improve scalp blood flow, which would be conceptually similar to how minoxidil is thought to act. The very high score likely reflects network proximity to other vasoactive drugs rather than direct biological evidence. No trial or publication supports the link, so it should be treated as a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Other Predicted Indications With More Evidence

Alopecia is the top-ranked prediction, but two lower-ranked predictions have supporting data.

| Predicted Indication | TxGNN Score | Evidence Level | Supporting Data | Assessment |
|------|------|------|------|------|
| Pulmonary hypertension | 0.9998 | L3 | No registered trials; about 20 publications, mostly small hemodynamic studies (1979–1996) and recent work (2017 animal study, 2025 bolus study) showing lower pulmonary artery pressure | Research question. There is no outcome evidence of clinical benefit. Hypoxemia and hypotension are concerns. |
| Vascular disease | 0.9997 | L5 under the strict rule | Six trials listed, only one of which tests isosorbide dinitrate directly: NCT02789033, a Phase 3 trial (n=68, completed) of isosorbide dinitrate spray with chitosan in diabetic foot ulcers. Literature is mostly on coronary and general hemodynamics. | The category is broad and the trial studies diabetic foot ulcer, not "vascular disease" itself. The data pack's L2 grade is not supported under the rule that a study must address the predicted disease directly. |

The remaining predictions are all model-only (L5): congenital hypotrichosis milia, hypotrichosis simplex of the scalp, diffuse alopecia areata, hypertrichosis, kyphoscoliotic heart disease, visceral calciphylaxis and venous thoracic outlet syndrome.

---

<!-- review:begin in-lt-20261225-isosorbide_dinitrate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Isosorbide Dinitrate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00766805](https://clinicaltrials.gov/study/NCT00766805) | Endoscopic Variceal Ligation (EVL)+ Drugs Versus Endoscopic Variceal Ligation (EVL) Alone For Secondary Prophylaxis | N/A | Completed | 177 | Department of Gastroenterology, G B Pant Hospital | 2002-10 – 2007-06 |
| [NCT01418534](https://clinicaltrials.gov/study/NCT01418534) | Bioequivalence Study of Torrent Pharmaceutical Limited's ISMN 120 mg ER Tablets Under Fasting Condition | Phase 1 | Completed | – | Trident Life sciences Limited | – |
| [NCT01418547](https://clinicaltrials.gov/study/NCT01418547) | Bioequivalence Study of Torrent Pharmaceutical Limited's Isosorbide Mononitrate 120 mg ER Tablets Under Fed Conditions | Phase 1 | Completed | – | Trident Life sciences Limited | – |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-isosorbide_dinitrate-1 -->

## India Market Information

At least 20 valid licences were found, and the list may be partial. The licence records do not include approved indication text.

<!-- review:begin in-lic-20261124c-isosorbide_dinitrate-1 -->

> **Review correction (2026-11-24)**: Originally stated: "At least 20 valid single-ingredient licences were found, and the list may be partial." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-isosorbide_dinitrate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 793 | Apresol Plus Tablet | Strip of 10 tablets | Valid |
| 6650 | ANZIDIN 5MG TABLET | Strip of 10 tablets | Valid |
| 9680 | ANZIDIN 10MG TABLET | Strip of 10 tablets | Valid |
| 49706 | CARDICAP 40MG CAPSULE TR | Strip of 25 capsule tr | Valid |
| 50750 | Cardicap 20mg Capsule TR | Strip of 25 capsule tr | Valid |
| 107740 | Isolazine Tablet | Strip of 15 tablets | Valid |
| 107825 | Isordil 10 Tablet | Strip of 10 tablets | Valid |
| 108367 | Isorus Tablet | Strip of 15 tablets | Valid |
| 109388 | Isocrate 20mg Tablet | Strip of 10 tablets | Valid |
| 135774 | Muzika 20mg/37.5mg Tablet | Strip of 10 tablets | Valid |
| 139108 | Monocard 10mg Tablet | Strip of 10 tablets | Valid |
| 150523 | Nitrohart Tablet | Strip of 10 tablets | Valid |
| 155690 | Nonit 20mg Tablet | Strip of 10 tablets | Valid |
| 199525 | Sorbitrate 5 Tablet | Strip of 50 Sublingual tablet | Valid |
| 199607 | Sorbitrate 10 Tablet | Strip of 50 tablets | Valid |
| 200688 | Sorbitrate HF Tablet | Strip of 10 tablets | Valid |
| 202391 | Sosodil 10mg Tablet | Strip of 10 tablets | Valid |
| 208124 | Sorbidine 10mg Tablet | Strip of 10 tablets | Valid |
| 235452 | Vasolazine Tablet | Strip of 10 tablets | Valid |
| 237684 | Vasmocard 30mg Tablet CR | Strip of 15 tablet cr | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All listed forms are oral, including sublingual, tablet, capsule and controlled-release forms. No topical form appears in the records.

---

<!-- review:begin in-lf-20261225-isosorbide_dinitrate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Isosorbide Dinitrate the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 13 |
| Pack and dosage form | strip of 25 capsule tr | 2 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Pack and dosage form | strip of 50 tablets | 1 |
| Pack and dosage form | strip of 15 tablet cr | 1 |
| Pack and dosage form | strip of 50 Sublingual tablet | 1 |
| Strength (first ingredient only, as recorded) | Isosorbide Dinitrate (20mg) | 10 |
| Strength (first ingredient only, as recorded) | Isosorbide Dinitrate (10mg) | 6 |
| Strength (first ingredient only, as recorded) | Isosorbide Dinitrate (5mg) | 2 |
| Strength (first ingredient only, as recorded) | Isosorbide Dinitrate (40mg) | 1 |
| Strength (first ingredient only, as recorded) | Isosorbide Dinitrate (30mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-isosorbide_dinitrate-1 -->

## Safety Considerations

Label warnings and contraindications are not available in the compiled data. Please refer to the package insert for these.

- **Contraindication relations recorded in the knowledge graph (not label text):** hypotensive disorder, hypertrophic cardiomyopathy, coronary artery disease, myocardial infarction, stroke and cerebrovascular disorders, cerebral infarction, intracerebral hemorrhage, intracranial hypertension, pseudotumor cerebri, anemia and hemoglobinopathy, hyperthyroidism and Graves disease, and slow acetylation. These are database associations and should be checked against the official label.
- **Drug interactions:** 141 interactions were found. Moderate-level ones include bupropion, morphine, opium, dronabinol, nabilone, sapropterin, and the SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin). Rosiglitazone is also moderate. Omeprazole is minor.
- **Other concerns noted in the analysis:** nitrate tolerance, hypotension, and concomitant PDE5 inhibitors (contraindicated).

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The alopecia prediction has no supporting trials or publications, and the vasodilation hypothesis is speculative. The evidence level is L5. Safety data are incomplete, and the knowledge-graph contraindication list is long.

**To proceed, the following is needed:**
- Mechanistic and preclinical evidence linking NO donors to hair growth or scalp perfusion
- Package insert warnings and contraindications from the India licences, and the approved indication text
- Mechanism of action data from DrugBank
- A formulation and route plan, since all marketed forms are oral or sublingual and a scalp indication would likely need a topical product
- If the team wants a better-supported direction, re-prioritizing pulmonary hypertension (L3) or diabetic foot ulcer (NCT02789033, with its results verified) for further review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Bidil (hydralazine hydrochloride and isosorbide dinitrate) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e1e63cd5-d1e4-4af5-bad5-1ad41ea46b00) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

