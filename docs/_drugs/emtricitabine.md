---
layout: default
title: Emtricitabine
parent: Model Prediction Only (L5)
nav_order: 304
evidence_level: L5
indication_count: 3
monitor_inn: "Emtricitabine"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Emtricitabine: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV infection and AIDS"
---

# Emtricitabine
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

## Emtricitabine: From HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Emtricitabine is an antiretroviral drug (a nucleoside reverse transcriptase inhibitor) used for HIV infection and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, a primate model of the same disease family.
There are **no registered clinical trials**, but **20 publications**, mostly macaque studies, touch on this direction. This is a preclinical or veterinary question rather than a new human therapeutic use.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infection and AIDS (relation recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

The evidence level is L5 even though the macaque literature is substantial. No cited study is a human clinical trial, and the macaque studies mostly examine SHIV (a chimeric virus) challenge for prevention, not SIV infection treatment in humans. Under the evidence rules, no study directly establishes this predicted disease as a human therapeutic target.

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for emtricitabine: "Emtricitabine is an antiretroviral drug. […] FTC, a synthetic nucleoside analog of cytidine, is phosphorylated by cellular enzymes to form emtricitabine 5'-triphosphate (FTC-TP), which inhibits the activity of the HIV-1 reverse transcriptase (RT) by competing with the natural substrate deoxycytidine 5'-triphosphate and by being incorporated into nascent viral DNA resulting in chain termination. FTC-TP is a weak inhibitor of mammalian DNA polymerases α, β, ε, and mitochondrial DNA polymerase γ." ([DailyMed: Emtriva (emtricitabine) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6599395-3944-44f9-97f2-e0424c6b6a1f), label version 2026-11-06; accessed 2026-11-19.) Based on known pharmacology, emtricitabine is a nucleoside reverse transcriptase inhibitor. It acts on the reverse transcriptase enzyme that lentiviruses need to replicate. SIV and HIV have closely related reverse transcriptases, so activity against SIV is mechanistically plausible.

The relationship between the original and predicted indications is close. SIV is the primate counterpart of HIV and is widely used as a model for HIV research. Macaque studies show that emtricitabine combined with tenofovir (TDF or TAF) protected animals from rectal and vaginal SHIV challenge. The M184V mutation, the resistance mutation associated with emtricitabine, has also been characterised in SIV.

This is therefore best read as a preclinical or veterinary model of the drug's existing antiviral use, not as a new human therapeutic indication.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Most listed studies are macaque or other animal studies, and none is a human RCT. Only a selection is shown.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27465645](https://pubmed.ncbi.nlm.nih.gov/27465645/) | 2016 | Preclinical (macaque) | J Infect Dis | Oral emtricitabine plus tenofovir alafenamide protected macaques from repeated rectal SHIV exposure |
| [31362305](https://pubmed.ncbi.nlm.nih.gov/31362305/) | 2019 | Preclinical (macaque) | J Infect Dis | Oral TAF/emtricitabine or TAF alone tested against vaginal SHIV infection |
| [26743846](https://pubmed.ncbi.nlm.nih.gov/26743846/) | 2016 | Preclinical (macaque) | J Infect Dis | Emtricitabine/TDF prevention was tested in macaques coinfected with Chlamydia and Trichomonas |
| [24914761](https://pubmed.ncbi.nlm.nih.gov/24914761/) | 2014 | Preclinical (macaque) | AIDS Res Hum Retroviruses | A virus-like-particle vaccine combined with partially protective oral PrEP prevented SHIV infection |
| [12021341](https://pubmed.ncbi.nlm.nih.gov/12021341/) | 2002 | Preclinical virology | J Virol | The M184V mutation emerged within 5 weeks in SIV-infected newborn macaques treated with lamivudine or emtricitabine, with reduced viral fitness |
| [22964889](https://pubmed.ncbi.nlm.nih.gov/22964889/) | 2012 | Review | Curr Opin HIV AIDS | Lessons from animal models of antiretroviral prophylaxis |
| [22918448](https://pubmed.ncbi.nlm.nih.gov/22918448/) | 2012 | Review | Curr Opin HIV AIDS | Considerations for antiretroviral chemoprophylaxis in men who have sex with men |
| [20874040](https://pubmed.ncbi.nlm.nih.gov/20874040/) | 2010 | Review | Pharmacotherapy | Systemic pre-exposure prophylaxis for HIV infection |
| [23633402](https://pubmed.ncbi.nlm.nih.gov/23633402/) | 2013 | Preclinical (macaque) | J Infect Dis | Oral emtricitabine/TDF was tested against a tenofovir-resistant SHIV carrying the K65R mutation |
| [21632769](https://pubmed.ncbi.nlm.nih.gov/21632769/) | 2011 | Preclinical (macaque) | J Virol | Intermittent Truvada prophylaxis was tested against an emtricitabine-resistant SHIV (M184V) |

---

<!-- review:begin in-lt-20261225-emtricitabine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Emtricitabine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | YRG CARE Medical Ctr., VHS Chennai CRS · NARI Pune CRS · NARI Clinic at NIV CRS and 1 more | 2005-05 – 2010-05 |
| [NCT01641367](https://clinicaltrials.gov/study/NCT01641367) | A5288/MULTI-OCTAVE: Management Using Latest Technologies to Optimize Combination Therapy After Viral Failure | Phase 4 | Completed | 545 | BJ Medical College CRS (31441) · Chennai Antiviral Research and Treatment (CART) CRS (11701) | 2013-02-22 – 2018-12-31 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | NARI Clinic at Gadikhana Dr. Kotnis Municipal Dispensary CRS · NARI Clinic at NIV CRS · NARI Pune CRS and 1 more | 2005-02 – 2015-05 |
| [NCT03048422](https://clinicaltrials.gov/study/NCT03048422) | Evaluating the Efficacy and Safety of Dolutegravir-Containing Versus Efavirenz-Containing Antiretroviral Therapy Regimens in HIV-1-Infected Pregnant W… | Phase 3 | Completed | 643 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2018-01-19 – 2020-10-03 |
| [NCT01352715](https://clinicaltrials.gov/study/NCT01352715) | Study of Options for Second-Line Effective Combination Therapy (SELECT) | Phase 3 | Completed | 515 | BJ Medical College CRS (31441) · NARI Pune CRS · Y.R.G Ctr, for AIDS Research and Education (11701) | 2012-03-13 – 2014-10-29 |
| [NCT00099632](https://clinicaltrials.gov/study/NCT00099632) | Comparison of Three Anti-HIV Regimens to Prevent Nevirapine Resistance in Women Who Take Nevirapine During Pregnancy | Phase 2 | Completed | 484 | Byramjee Jeejeebhoy Government Medical College CRS · Chennai Antiviral Research and Treatment (CART) CRS | 2006-03 – 2011-11 |
| [NCT00799864](https://clinicaltrials.gov/study/NCT00799864) | A Study to Evaluate the Pharmacokinetics, Safety, Tolerability, and Antiviral Activity of Rilpivirine (TMC278) in Human Immunodeficiency Virus Infecte… | Phase 2 | Completed | 54 | Chennai · Mangalore | 2011-01 – 2022-08 |
| [NCT00357552](https://clinicaltrials.gov/study/NCT00357552) | Safety and Effectiveness of Lopinavir/Ritonavir in Individuals Who Have Failed Prior HIV Therapy | N/A | Completed | 123 | Y.R.G Ctr, for AIDS Research and Education (11701) | 2008-01 – 2012-05 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 9 trials found, 9 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-emtricitabine-1 -->

## India Market Information

At least 20 valid registrations were found, and the list may be partial. The records compiled for this report contain no approved-indication text, so indications are not shown.

<!-- review:begin in-lic-20261124c-emtricitabine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "At least 20 valid single-ingredient registrations were found, and the list may be partial." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-emtricitabine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 80332 | Emfovir Tablet | Bottle of 30 tablets | Valid |
| 86059 | Forstavir-EM Tablet | Strip of 30 tablets | Valid |
| 87325 | Forstavir 200 mg/300 mg/600 mg Tablet | Strip of 30 tablets | Valid |
| 149641 | Myvajra Tablet | Bottle of 30 tablets | Valid |
| 187224 | Ricovir EM 200 mg/300 mg Tablet | Strip of 30 tablets | Valid |
| 215299 | Tenvir-EM Tablet | Strip of 30 tablets | Valid |
| 215917 | Trustiva Tablet | Bottle of 30 tablets | Valid |
| 216228 | Tenof EM Tablet | Strip of 30 tablets | Valid |
| 216555 | Tavin EM Tablet | Strip of 30 tablets | Valid |
| 216634 | Teevir Tablet | Bottle of 30 tablets | Valid |
| 216754 | Tafero EM Tablet | Strip of 30 tablets | Valid |
| 217279 | Tafmune-EM 10 Tablet | Bottle of 30 tablets | Valid |
| 223481 | Teefavir Tablet | Bottle of 30 tablets | Valid |
| 223644 | Tofoday 200 mg/300 mg/600 mg Tablet | Strip of 30 tablets | Valid |
| 223651 | Tentide EM Tablet | Strip of 30 tablets | Valid |
| 224996 | Tofocom 200 mg/300 mg Tablet | Strip of 30 tablets | Valid |
| 227746 | Timeovir-EM Tablet | Bottle of 30 tablets | Valid |
| 230186 | Trilavir E Tablet | Bottle of 30 tablets | Valid |
| 234231 | Vonavir Tablet | Bottle of 30 tablets | Valid |
| 237368 | Virotrenz Tablet | Strip of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-emtricitabine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Emtricitabine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 30 tablets | 11 |
| Pack and dosage form | bottle of 30 tablets | 9 |
| Strength (first ingredient only, as recorded) | Emtricitabine (200mg) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-emtricitabine-1 -->

## Safety Considerations

**Contraindication relations recorded in the knowledge graph** (these are not label text and should not be read as official contraindications): long QT syndrome, torsades de pointes, liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, kidney disease, lactic acidosis, Fanconi renotubular syndrome, hypophosphatemia, osteomalacia, rickets, chronic hepatitis B and C virus infection, epilepsy, anxiety disorder, hypertriglyceridemia, and obesity disorder, among others.

**Drug interactions** (20 recorded, from DDInter):
- **Major**: leflunomide, teriflunomide
- **Moderate**: orlistat, naltrexone, cobicistat, methotrexate, cladribine, clofarabine, epirubicin, idelalisib, cabozantinib, interferon beta-1a and beta-1b, peginterferon beta-1a, brentuximab vedotin, asparaginase, pegaspargase, tioguanine, trabectedin
- **Minor**: eribulin

Please refer to the package insert for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The high model score (0.9992) is backed only by animal studies, mainly macaque SHIV prevention studies, and there are no registered clinical trials. The prediction mostly restates the drug's existing antiviral activity in a primate model. It does not point to a new human therapeutic use.

**To proceed, the following is needed:**
- A clear definition of the goal, for example use of the SIV/SHIV macaque model for research, or a veterinary use
- Detailed mechanism-of-action data
- Package insert warnings and contraindications from the India regulator
- Approved-indication text for the India licences

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Emtriva (emtricitabine) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d6599395-3944-44f9-97f2-e0424c6b6a1f) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 9 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

