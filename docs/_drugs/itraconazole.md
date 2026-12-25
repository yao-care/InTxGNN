---
layout: default
title: Itraconazole
parent: Model Prediction Only (L5)
nav_order: 457
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Itraconazole"
predicted_indications: ["pneumocystosis"]
description: "Itraconazole: predicted new indication Pneumocystosis (evidence level L5). In India: at least 20 listed products"
---

# Itraconazole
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

## Itraconazole: Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Itraconazole is an azole antifungal originally used for systemic fungal infections such as candidiasis, histoplasmosis, aspergillosis, blastomycosis and sporotrichosis.
The TxGNN model predicts it may be effective for **pneumocystosis**, but the evidence is currently **model prediction only**, with **0 clinical trials** and **20 publications** (all of low relevance to this specific indication, mostly reviews, case reports and cohort studies).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9934 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for itraconazole: "In vitro studies have demonstrated that itraconazole inhibits the cytochrome P450-dependent synthesis of ergosterol, which is a vital component of fungal cell membranes." ([DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0), label version 2026-07-13; accessed 2026-11-19.) Based on general pharmacology, itraconazole inhibits fungal lanosterol 14-alpha-demethylase (CYP51), which blocks ergosterol synthesis in the fungal cell membrane. Its efficacy in other invasive fungal infections is established.

The link to pneumocystosis is weak. *Pneumocystis jirovecii* was reclassified as a fungus, which may explain why the TxGNN model (deep learning) places it near other fungal diseases. This prediction may reflect similarities the model learned between related diseases, not biological evidence. The organism lacks ergosterol in its membrane and uses cholesterol instead, so the azole mechanism has no plausible target in it. Standard therapy (trimethoprim-sulfamethoxazole) works through folate pathway inhibition, not ergosterol disruption.

The high score of 0.9934 therefore most likely reflects network proximity to other fungal indications (histoplasmosis, aspergillosis, candidiasis) rather than a true mechanistic link. This prediction should be treated with caution.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The retrieved literature mentions pneumocystosis mostly in the context of opportunistic infections in immunocompromised patients. None of it demonstrates itraconazole efficacy against *Pneumocystis*. The relevance of each item has not yet been assessed.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11737382](https://pubmed.ncbi.nlm.nih.gov/11737382/) | 2001 | Randomized, double-blind, placebo-controlled trial (Phase III) | HIV Medicine | Itraconazole capsules for prevention of deep fungal infections in HIV-infected, immunodeficient patients; the abstract provided does not report pneumocystosis results |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clinical Pharmacokinetics | Penetration of antifungal and other anti-infective agents into pulmonary epithelial lining fluid |
| [21418688](https://pubmed.ncbi.nlm.nih.gov/21418688/) | 2010 | Review | BMJ Clinical Evidence | Primary and secondary prophylaxis of opportunistic infections in HIV |
| [15250025](https://pubmed.ncbi.nlm.nih.gov/15250025/) | 2004 | Review | Clinical Infectious Diseases | Antimicrobial prophylaxis in febrile neutropenia; trimethoprim-sulfamethoxazole is highly effective against *Pneumocystis* pneumonia |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Review | Drugs | Therapy and prophylaxis of systemic protozoan infections, including *Pneumocystis carinii* |
| [8016481](https://pubmed.ncbi.nlm.nih.gov/8016481/) | 1993 | Review | Seminars in Respiratory Infections | Infection after lung transplantation |
| [8397916](https://pubmed.ncbi.nlm.nih.gov/8397916/) | 1993 | Review | Current Clinical Topics in Infectious Diseases | Prophylaxis and treatment of infection in bone marrow transplant recipients |
| [26036497](https://pubmed.ncbi.nlm.nih.gov/26036497/) | 2015 | Cohort | Transplantation Proceedings | Invasive fungal infections after kidney transplantation, single-centre experience |
| [2233233](https://pubmed.ncbi.nlm.nih.gov/2233233/) | 1990 | Case series | Medicine | Disseminated histoplasmosis in AIDS: clinical findings, diagnosis and treatment |
| [36891307](https://pubmed.ncbi.nlm.nih.gov/36891307/) | 2023 | Case report and review | Frontiers in Immunology | *Talaromyces marneffei* and *Pneumocystis jirovecii* coinfection in a child with a STAT1 mutation |

<!-- review:begin in-lt-20261225-itraconazole-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Itraconazole is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03923010](https://clinicaltrials.gov/study/NCT03923010) | A Study of Itraconazole in the Management of Superficial Fungal Infections in India | Phase 4 | Terminated | 40 | Post Graduate Institute of Medical Education & Research (PGIMER) · Sri Ramachandra Medical Centre · Yenepoya Medical College and 1 more | 2019-08-06 – 2020-03-27 |
| [NCT01259336](https://clinicaltrials.gov/study/NCT01259336) | Efficacy Of Itraconazole In Chronic Cavitary Pulmonary Aspergillosis | Phase 4 | Completed | 31 | PGIMER | 2010-07 – 2011-12 |
| [NCT06174922](https://clinicaltrials.gov/study/NCT06174922) | A Randomized Trial of Prednisolone, Itraconazole, or Their Combination in Allergic Bronchopulmonary Aspergillosis | Phase 3 | Recruiting | 300 | Chest Clinic, Dept. of Pulmonary Medicine | 2023-12-01 – 2026-06 |
| [NCT07825259](https://clinicaltrials.gov/study/NCT07825259) | A Study of Itraconazole and Posaconazole for Chronic Pulmonary Aspergillosis | Phase 3 | Not Yet Recruiting | 220 | Chest Clinic, PGIMER, Chandigarh | 2026-11-01 – 2029-12-31 |
| [NCT02440009](https://clinicaltrials.gov/study/NCT02440009) | A Randomized Trial of Itraconazole in Acute Stages of Allergic Bronchopulmonary Aspergillosis | Phase 2/3 | Completed | 191 | Chest Clinic, PGIMER | 2014-05 – 2017-07-31 |
| [NCT03920527](https://clinicaltrials.gov/study/NCT03920527) | Six Months Versus 12 Months of Oral Itraconazole Therapy for Management of Treatment naïve Subjects With CPA | Phase 3 | Completed | 164 | Inderpaul Singh | 2019-07-01 – 2021-08-15 |
| [NCT04824417](https://clinicaltrials.gov/study/NCT04824417) | A Randomized Controlled Trial to Compare the Clinical Outcomes With Six Months of Therapy With Oral Itraconazole Versus Oral Voriconazole for Manageme… | Phase 3 | Completed | 116 | Chest clinic · Respiratory ICU, Department of Pulmonary Medicine, PGIMER | 2021-03-01 – 2024-05-31 |
| [NCT01321827](https://clinicaltrials.gov/study/NCT01321827) | Monotherapy of Itraconazole Versus Prednisolone in Allergic Bronchopulmonary Aspergillosis | Phase 2/3 | Completed | 100 | Postgraduate Institute of Medical Education and Research | 2011-04 – 2015-12 |
| [NCT06160713](https://clinicaltrials.gov/study/NCT06160713) | Compare Oral Itraconazole and Standard Care Versus Standard Care Alone in Patients With Non-cystic Fibrosis Related Bronchiectasis With Chronic Asperg… | Phase 3 | Recruiting | 80 | Chest clinic | 2023-12-01 – 2027-12-31 |
| [NCT05444946](https://clinicaltrials.gov/study/NCT05444946) | Oral Itraconazole Versus Combination of Systemic Glucorticoids and Oral Itraconazole in CPA-ABPA Overlap Syndrome | N/A | Recruiting | 104 | Chest clinic · Chest clinic, PGIMER | 2022-06-15 – 2027-02-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-itraconazole-1 -->

## India Market Information

Itraconazole is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence data compiled for this report do not include approved indication text.

<!-- review:begin in-lic-20261201p-itraconazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Itraconazole is marketed in India under 20 valid single-ingredient licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-itraconazole-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 8650 | Ace Itra 100 Capsule | Strip of 4 capsules | Valid |
| 61506 | Difit IT 200mg Capsule | Strip of 10 capsules | Valid |
| 84324 | Fungikem 200 Capsule | Strip of 4 capsules | Valid |
| 93319 | Fuzcon I 200mg Tablet | Strip of 4 tablets | Valid |
| 97177 | Grita Tablet | Strip of 10 tablets | Valid |
| 107918 | Itragreat 200 Capsule | Strip of 10 capsules | Valid |
| 107960 | Itragreat 100 Capsule | Strip of 10 capsules | Valid |
| 109948 | Itrasat 200 Capsule | Strip of 4 capsules | Valid |
| 110698 | Itronox 100mg Capsule | Strip of 10 capsules | Valid |
| 110943 | Itramedg 100mg Capsule | Strip of 10 capsules | Valid |
| 111282 | Itravic 200 Capsule | Strip of 4 capsules | Valid |
| 112179 | Itraoxy 200mg Capsule | Strip of 10 capsules | Valid |
| 113591 | Itana 200 Capsule | Strip of 4 capsules | Valid |
| 113658 | Imawin 200mg Capsule | Strip of 4 capsules | Valid |
| 113848 | Itrobox 200mg Capsule | Strip of 10 capsules | Valid |
| 116368 | Kapitra 100mg Capsule | Strip of 4 capsules | Valid |
| 151216 | Nixitral 200 Capsule | Strip of 10 capsules | Valid |
| 217608 | Traco Gold 100mg Capsule | Strip of 4 capsules | Valid |
| 227405 | Tolomet 100 Capsule | Strip of 4 capsules | Valid |
| 242682 | Welcon 200mg Capsule | Strip of 4 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral capsules or tablets.

<!-- review:begin in-lf-20261225-itraconazole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Itraconazole the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 4 capsules | 10 |
| Pack and dosage form | strip of 10 capsules | 8 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Pack and dosage form | strip of 4 tablets | 1 |
| Strength (first ingredient only, as recorded) | Itraconazole (200mg) | 12 |
| Strength (first ingredient only, as recorded) | Itraconazole (100mg) | 8 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-itraconazole-1 -->

## Safety Considerations

**Contraindication-related conditions (from drug-disease knowledge graph, not label text):** The knowledge graph links itraconazole to the following conditions, which may warrant caution:
- Cardiac: long QT syndrome, familial long QT syndrome, torsades de pointes, congestive heart failure, heart failure, cardiomyopathy, hypertrophic cardiomyopathy, myocardial ischemia, coronary artery disease, heart valve disease, endomyocardial fibrosis
- Hepatic and renal: liver disease, drug-induced liver injury, kidney disease, impaired renal function
- Other: chronic obstructive pulmonary disease, peripheral neuropathy, hearing loss, vision disorder, hypokalaemia (potassium deficiency), hypercalcaemia, achlorhydria

**Drug Interactions:** 295 interactions were identified. Examples of those graded **Major**:
- Loperamide
- Triamcinolone
- Budesonide

Examples graded **Moderate** include famotidine, ranitidine, cimetidine, omeprazole, rabeprazole, aprepitant, alosetron, dexamethasone, hydrocortisone and betamethasone. Acid-suppressing drugs are notable because they can reduce absorption of itraconazole capsules.

For warnings and contraindications from the package insert, please refer to the package insert, as these are not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone (Evidence Level L5). There are no registered clinical trials, and the retrieved literature does not show itraconazole activity against *Pneumocystis*. The biological rationale is also doubtful, since the organism lacks the ergosterol target and effective standard therapy already exists.

**To proceed, the following is needed:**
- Manual relevance screening of the literature, and a targeted search for in vitro, animal or clinical data on itraconazole against *Pneumocystis*
- Mechanistic evidence for a plausible target in *Pneumocystis* (e.g. sterol composition and azole sensitivity)
- Detailed mechanism of action data from DrugBank
- Package insert warnings and contraindications from Indian regulatory sources, needed before any safety screening
- A review of cardiac risk (QT prolongation, heart failure) and the major drug interactions, particularly in the immunocompromised populations in which pneumocystosis occurs
- Justification of any added value over standard trimethoprim-sulfamethoxazole therapy

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sporanox (itraconazole) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0) |
| 2026-12-01 | "Itraconazole is marketed in India under 20 valid single-ingredient licences." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

