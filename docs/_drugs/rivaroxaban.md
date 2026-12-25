---
layout: default
title: Rivaroxaban
parent: Model Prediction Only (L5)
nav_order: 747
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Rivaroxaban: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Not available"
monitor_inn: "Rivaroxaban"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
---

# Rivaroxaban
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

## Rivaroxaban: From Thromboembolic Disease to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Rivaroxaban is an oral Factor Xa inhibitor (anticoagulant) that is widely marketed in India; the data compiled for this report do not list its approved indication text.
The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but **no clinical trials** and **no publications testing rivaroxaban in this disease** currently support the prediction.
The evidence is model-prediction only and should be treated as a hypothesis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (approved indication text is blank in all registrations) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rivaroxaban: "XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610), label version 2026-09-10; accessed 2026-11-19.) Based on known information, rivaroxaban belongs to the direct oral anticoagulant class that inhibits Factor Xa, and it is used to prevent and treat thrombosis. Mechanistically, it may be applicable to rheumatoid arthritis, but only at the hypothesis level.

A plausible biological rationale exists. Inflammation and autoimmunity are linked to a hypercoagulable state, and Factor Xa and thrombin signalling (for example via PAR-1/PAR-2) may contribute to synovial inflammation. Rheumatoid arthritis also carries an elevated risk of venous thromboembolism, so anticoagulants may be used in these patients for thrombosis. That is a different question from whether the drug modifies the disease itself.

The TxGNN score is very high, but the retrieved literature does not test rivaroxaban in rheumatoid arthritis. The prediction should not be read as evidence of efficacy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | Review of diagnosis and treatment of lower extremity venous thromboembolism; background on thrombosis, not rheumatoid arthritis |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Review | La Revue de medecine interne | Thrombin generation assay in autoimmune disease; conceptually relevant to the rationale, but not evidence of efficacy |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohort | PloS one | Adherence to rivaroxaban versus apixaban in non-valvular atrial fibrillation; not related to rheumatoid arthritis |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Case report | Cureus | Perioperative thromboembolic cerebral infarction in an 88-year-old woman with atrial fibrillation on anticoagulation, who also had rheumatoid arthritis and took oral steroids |

---

<!-- review:begin in-lt-20261225-rivaroxaban-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Rivaroxaban is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00809965](https://clinicaltrials.gov/study/NCT00809965) | An Efficacy and Safety Study for Rivaroxaban in Patients With Acute Coronary Syndrome | Phase 3 | Completed | 15526 | Ahmedabad · Allahābād · Bangalore and 26 more | 2008-11 – 2011-09 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Ahmedabad · Bangalore · Bikaner and 15 more | 2006-12 – 2010-09 |
| [NCT00571649](https://clinicaltrials.gov/study/NCT00571649) | Venous Thromboembolic Event (VTE) Prophylaxis in Medically Ill Patients | Phase 3 | Completed | 8101 | Ahmedabad · Bangalore · Calicut and 9 more | 2007-12 – 2010-11 |
| [NCT04324463](https://clinicaltrials.gov/study/NCT04324463) | Anti-Coronavirus Therapies to Prevent Progression of Coronavirus Disease 2019 (COVID-19) Trial | Phase 3 | Completed | 6667 | St. John's Medical College and Hospital · Bharathi Hospital and Research Center · Sanjeevan Hospital and 4 more | 2020-04-21 – 2022-12-30 |
| [NCT00439777](https://clinicaltrials.gov/study/NCT00439777) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Pulmonary Embolism - The EINSTEIN PE Study | Phase 3 | Completed | 4833 | Kochi · Hyderabad · New Delhi and 1 more | 2007-03 – 2011-12 |
| [NCT02832544](https://clinicaltrials.gov/study/NCT02832544) | INVestIgation of rheumatiC AF Treatment Using Vitamin K Antagonists, Rivaroxaban or Aspirin Studies, Non-Inferiority | Phase 3 | Completed | 4565 | Sri Jayadev Institute of Cardiovascular Sciences and Research · Dr. Ram Manohar Lohia Hospital @ PGIMER · Govind Ballabh Pant Hospital (GIPMER) and 4 more | 2016-08-22 – 2022-08-18 |
| [NCT00440193](https://clinicaltrials.gov/study/NCT00440193) | Oral Direct Factor Xa Inhibitor Rivaroxaban in Patients With Acute Symptomatic Deep Vein Thrombosis - The EINSTEIN DVT Study | Phase 3 | Completed | 3449 | Kochi · Mumbai · Hyderabad and 3 more | 2007-03 – 2010-04 |
| [NCT00362232](https://clinicaltrials.gov/study/NCT00362232) | Regulation of Coagulation in Orthopedic Surgery to Prevent Deep Vein Thromboembolism (DVT) and Pulmonary Embolism (PE). A Study of BAY59-7939 in the P… | Phase 3 | Completed | 3148 | Hyderabad · Secunderabad · Secundrabad and 7 more | 2006-06 – 2008-01 |
| [NCT00332020](https://clinicaltrials.gov/study/NCT00332020) | Regulation of Coagulation in Orthopedic Surgery to Prevent DVT and PE, a Controlled, Double-blind, Randomized Study of BAY 59-7939 in the Extended Pre… | Phase 3 | Completed | 2457 | Hyderabad · Secundrabad · Bangalore and 2 more | 2006-02 – 2007-06 |
| [NCT03969953](https://clinicaltrials.gov/study/NCT03969953) | Treatment of Cardiovascular Disease With Low Dose Rivaroxaban in Advanced Chronic Kidney Disease | Phase 3 | Completed | 1753 | All India Institute Of Medical Sciences, Raipur · Muljibhai Patel Urological Hospital · Noble Annex Hospital and 17 more | 2021-01-18 – 2025-10-30 |
| [NCT00439725](https://clinicaltrials.gov/study/NCT00439725) | Once - Daily Oral Direct Factor Xa Inhibitor Rivaroxaban In The Long-Term Prevention Of Recurrent Symptomatic Venous Thromboembolism In Patients With… | Phase 3 | Completed | 1197 | Kochi · Vellore · Mumbai and 4 more | 2007-02 – 2009-09 |
| [NCT03148457](https://clinicaltrials.gov/study/NCT03148457) | Early Versus Late Initiation of Direct Oral Anticoagulants in Post-ischaemic Stroke Patients With Atrial fibrillatioN (ELAN): an International, Multic… | N/A | Completed | 2013 | Lalitha Super Speciality Hospitals · Narayana Hrudayalaya Bangalore · Amrita Institute of Medical Sciences and 4 more | 2017-11-06 – 2023-05-24 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 12 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-rivaroxaban-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 8026 | Aana 2.5mg Tablet | Strip of 10 tablets | Valid |
| 73223 | Exafib 20mg Tablet | Strip of 14 tablets | Valid |
| 84459 | Flovas 10 Tablet | Strip of 14 tablets | Valid |
| 108701 | Ifaxa 10mg Tablet | Strip of 15 tablets | Valid |
| 155933 | Nanotril 10mg Tablet | Strip of 10 tablets | Valid |
| 184510 | Ricosprin 2.5 Tablet | Strip of 15 tablets | Valid |
| 185038 | Rivared 20mg Tablet | Strip of 10 tablets | Valid |
| 185068 | Rivared 2.5mg Tablet | Strip of 10 tablets | Valid |
| 185361 | Rivared 15mg Tablet | Strip of 10 tablets | Valid |
| 185505 | Rivaxon 10mg Tablet | Strip of 7 tablets | Valid |
| 185545 | Rivalto 20mg Tablet | Strip of 14 tablets | Valid |
| 185549 | Rivoxamac 15mg Tablet | Strip of 10 tablets | Valid |
| 185614 | Ricosprin 15 Tablet | Strip of 15 tablets | Valid |
| 186238 | Rivalto 2.5mg Tablet | Strip of 14 tablets | Valid |
| 186643 | Rivatop 15mg Tablet | Strip of 14 tablets | Valid |
| 187074 | Rivaxab 10 Tablet | Strip of 14 tablets | Valid |
| 230762 | Unclot 15 Tablet | Strip of 10 tablets | Valid |
| 243926 | Xarelto 20mg Tablet | Box of 98 tablets | Valid |
| 244514 | Xarocad 20mg Tablet | Strip of 14 tablets | Valid |
| 250306 | Zeroclot 20mg Tablet | Strip of 15 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-rivaroxaban-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The data list 20 valid single-ingredient registrations in total." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-rivaroxaban-1 -->

---

<!-- review:begin in-lf-20261225-rivaroxaban-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Rivaroxaban the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 7 |
| Pack and dosage form | strip of 14 tablets | 7 |
| Pack and dosage form | strip of 15 tablets | 4 |
| Pack and dosage form | box of 98 tablets | 1 |
| Pack and dosage form | strip of 7 tablets | 1 |
| Strength (first ingredient only, as recorded) | Rivaroxaban (20mg) | 6 |
| Strength (first ingredient only, as recorded) | Rivaroxaban (15mg) | 5 |
| Strength (first ingredient only, as recorded) | Rivaroxaban (10mg) | 5 |
| Strength (first ingredient only, as recorded) | Rivaroxaban (2.5mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-rivaroxaban-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: liver failure, kidney disease, pyoureter, liver disease, gallbladder disease, blood coagulation disease.
- **Drug Interactions**: 313 interactions were identified. Major-level interactions include:
  - Acetylsalicylic acid
  - Cobicistat
  - Deferasirox
  - Ibritumomab tiuxetan
  - Tositumomab (I-131)

  Moderate-level examples include aprepitant, dexamethasone, cimetidine, clarithromycin, eliglustat, miconazole, clotrimazole and sugammadex.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but there are no clinical trials and no literature testing rivaroxaban in rheumatoid arthritis. The biological rationale is hypothesis-level only, so the evidence is L5.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications for the India registrations
- Detailed mechanism of action data
- Preclinical or mechanistic studies of Factor Xa/thrombin signalling in synovial inflammation
- Evidence of disease-modifying benefit, beyond thrombosis prevention, in rheumatoid arthritis
- A bleeding-risk assessment for the target population, including concomitant steroids, NSAIDs and aspirin

---

## Other Predicted Indications (for reference)

The same analysis also produced the following lower-priority predictions. None is supported by direct efficacy evidence, and all are currently **Hold**.

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|
| Gout | 0.9951 | L5 | No trials; the retrieved papers cover a benzbromarone–CYP interaction and a varicose vein case, neither supporting efficacy |
| HIV infectious disease | 0.9917 | L4 | One Phase 2 trial (NCT00786422) is a DVT/PE study with a CYP3A4 inducer and not an HIV trial; the literature addresses safe co-administration and bleeding risk with antiretrovirals, not treatment of HIV |
| Brachydactyly-syndactyly syndrome | 0.9910 | L5 | No trials or literature; no plausible mechanistic link |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610) |
| 2026-12-01 | "The data list 20 valid single-ingredient registrations in total." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

