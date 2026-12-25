---
layout: default
title: Tenofovir Disoproxil
parent: Moderate Evidence (L3-L4)
nav_order: 818
evidence_level: L4
indication_count: 4
last_modified_at: 2026-11-24
description: "Tenofovir Disoproxil: predicted new indication Simian immunodeficiency virus infection (evidence level L4). Approved use: Chronic hepatitis B virus infection, HIV infectious disease, AIDS"
monitor_inn: "Tenofovir disoproxil"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
---

# Tenofovir Disoproxil
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **4** 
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

## Tenofovir Disoproxil: From Chronic Hepatitis B and HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Tenofovir disoproxil is an antiviral originally used to treat chronic hepatitis B virus infection, HIV infection and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, but this is an animal-model disease, supported by **0 registered clinical trials** and **20 publications** (mostly preclinical macaque studies and reviews).
The data therefore mainly reinforce the existing HIV indication rather than point to a new human indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic hepatitis B virus infection, HIV infectious disease, AIDS (the Indian licence records contain no approved-indication text) |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L4 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for tenofovir disoproxil: "Tenofovir disoproxil fumarate is an antiviral drug. […] Tenofovir disoproxil fumarate is an acyclic nucleoside phosphonate diester analog of adenosine monophosphate. Tenofovir disoproxil fumarate requires initial diester hydrolysis for conversion to tenofovir and subsequent phosphorylations by cellular enzymes to form tenofovir diphosphate (TFV-DP), an obligate chain terminator." ([DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418), label version 2025-02-18; accessed 2026-11-19.) Based on known information, tenofovir disoproxil is a nucleotide reverse transcriptase inhibitor. Its efficacy in HIV and hepatitis B is established, and mechanistically it may be applicable to related retroviruses.

Simian immunodeficiency virus (SIV) and the chimeric SHIV are lentiviruses closely related to HIV-1 and use the same reverse transcriptase target. Macaque studies show partial to substantial protection against SIV/SHIV acquisition with tenofovir disoproxil fumarate (TDF), alone or combined with emtricitabine.

However, SIV infection is a preclinical or veterinary model, not a human disease. The prediction is biologically sensible, but it validates the existing HIV indication rather than creating a new one for patients.

Other predictions from the model are weaker:
- **Feline acquired immunodeficiency syndrome**: a veterinary indication with a single 2023 publication (combination antiretroviral therapy in FIV-infected cats). It has limited value for human repurposing.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter**: score 0.9995, but no trials, no literature and no plausible mechanistic link. It is likely a TxGNN model (deep learning) artefact.
- **Obsolete familial combined hyperlipidemia**: no evidence, the disease term is obsolete, and tenofovir has no lipid-lowering mechanism.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The most relevant publications are listed below. All are preclinical or review articles, and no randomised controlled trials in humans were identified.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16960777](https://pubmed.ncbi.nlm.nih.gov/16960777/) | 2006 | Preclinical (macaque) | J Infect Dis | TDF chemoprophylaxis gave partial protection against repeated SHIV challenges |
| [26743846](https://pubmed.ncbi.nlm.nih.gov/26743846/) | 2016 | Preclinical (macaque) | J Infect Dis | Emtricitabine/TDF prevented vaginal SHIV infection despite coinfection with Chlamydia and Trichomonas |
| [16810108](https://pubmed.ncbi.nlm.nih.gov/16810108/) | 2006 | Preclinical (macaque) | J Acquir Immune Defic Syndr | Oral TDF and topical GS-7340 evaluated in infant macaques against repeated oral SIV challenges |
| [12404171](https://pubmed.ncbi.nlm.nih.gov/12404171/) | 2002 | Preclinical (macaque) | J Infect Dis | Topical low-dose TDF tested in infant macaques against repeated low-dose oral SIV exposures |
| [24043812](https://pubmed.ncbi.nlm.nih.gov/24043812/) | 2013 | Preclinical (macaque) | PNAS | TDF-eluting intravaginal ring completely protected macaques from multiple vaginal SHIV challenges |
| [23633402](https://pubmed.ncbi.nlm.nih.gov/23633402/) | 2013 | Preclinical (macaque) | J Infect Dis | Oral emtricitabine/TDF PrEP tested against tenofovir-resistant (K65R) SHIV |
| [24914761](https://pubmed.ncbi.nlm.nih.gov/24914761/) | 2014 | Preclinical (macaque) | AIDS Res Hum Retroviruses | VLP HIV vaccine plus partially protective oral PrEP prevented SHIV infection |
| [20497048](https://pubmed.ncbi.nlm.nih.gov/20497048/) | 2010 | Preclinical (macaque) | J Infect Dis | In SIV-infected macaques, HAART reduced CNS viral replication and inflammation, but viral DNA persisted |
| [14557287](https://pubmed.ncbi.nlm.nih.gov/14557287/) | 2003 | Review | Clin Microbiol Rev | Acyclic nucleoside phosphonates (cidofovir, adefovir, tenofovir) are active against DNA viruses and retroviruses |
| [20874040](https://pubmed.ncbi.nlm.nih.gov/20874040/) | 2010 | Review | Pharmacotherapy | Overview of systemic pre-exposure prophylaxis for HIV |

<!-- review:begin in-lt-20261225-tenofovir_disoproxil-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tenofovir Disoproxil is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | YRG CARE Medical Ctr., VHS Chennai CRS · NARI Pune CRS · NARI Clinic at NIV CRS and 1 more | 2005-05 – 2010-05 |
| [NCT01641367](https://clinicaltrials.gov/study/NCT01641367) | A5288/MULTI-OCTAVE: Management Using Latest Technologies to Optimize Combination Therapy After Viral Failure | Phase 4 | Completed | 545 | BJ Medical College CRS (31441) · Chennai Antiviral Research and Treatment (CART) CRS (11701) | 2013-02-22 – 2018-12-31 |
| [NCT01694017](https://clinicaltrials.gov/study/NCT01694017) | Economic, Clinical and Quality of Life Assessment in Patients on Antiretroviral Therapy | Phase 4 | Completed | 68 | Christian Medical College | 2012-11 – 2014-08 |
| [NCT01074645](https://clinicaltrials.gov/study/NCT01074645) | Randomized Controlled Trial of Tenofovir in Patients of Reactivation of Hepatitis B Presenting as Acute on Chronic Liver Failure | Phase 4 | Completed | 27 | Department of Gastroenterology, GB Pant Hospital, | 2007-11 – 2009-10 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | NARI Clinic at Gadikhana Dr. Kotnis Municipal Dispensary CRS · NARI Clinic at NIV CRS · NARI Pune CRS and 1 more | 2005-02 – 2015-05 |
| [NCT02670772](https://clinicaltrials.gov/study/NCT02670772) | Dose Optimisation of Stavudine for the Treatment of HIV Infection | Phase 3 | Completed | 1077 | VHS-YRG Care Medical Centre | 2012-07 – 2015-12 |
| [NCT00410072](https://clinicaltrials.gov/study/NCT00410072) | Entecavir Plus Tenofovir Combination Therapy Versus Entecavir Monotherapy in Naive Subjects With Chronic Hepatitis B | Phase 3 | Completed | 669 | Local Institution | 2007-04 – 2010-10 |
| [NCT03048422](https://clinicaltrials.gov/study/NCT03048422) | Evaluating the Efficacy and Safety of Dolutegravir-Containing Versus Efavirenz-Containing Antiretroviral Therapy Regimens in HIV-1-Infected Pregnant W… | Phase 3 | Completed | 643 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2018-01-19 – 2020-10-03 |
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |
| [NCT01352715](https://clinicaltrials.gov/study/NCT01352715) | Study of Options for Second-Line Effective Combination Therapy (SELECT) | Phase 3 | Completed | 515 | BJ Medical College CRS (31441) · NARI Pune CRS · Y.R.G Ctr, for AIDS Research and Education (11701) | 2012-03-13 – 2014-10-29 |
| [NCT01651403](https://clinicaltrials.gov/study/NCT01651403) | Study to Evaluate the Antiviral Efficacy, Safety and Tolerability of Tenofovir Disoproxil Fumarate Versus Placebo in Pediatric Participants With Chron… | Phase 3 | Active Not Recruiting | 90 | Nirmal Hospital Private Limited · Medanta -The Medicity · Colors Children Hospital and 3 more | 2012-12-06 – 2027-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 24 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tenofovir_disoproxil-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261124c-tenofovir_disoproxil-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient licences are registered." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-tenofovir_disoproxil-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 105503 | Hepdoze Tablet | Bottle of 30 tablets | Valid |
| 182888 | Qvir Kit | Packet of 1 Kit | Valid |
| 184862 | Ricovir 300mg Tablet | Bottle of 30 tablets | Valid |
| 188177 | Reatix Kit | Packet of 1 Kit | Valid |
| 203714 | Synfovir Tablet | Strip of 10 tablets | Valid |
| 211210 | Synflovir Tablet | Strip of 10 tablets | Valid |
| 214916 | Tenvir Tablet | Bottle of 30 tablets | Valid |
| 215576 | Tenohep Tablet | Strip of 10 tablets | Valid |
| 217104 | Tavin Tablet | Bottle of 30 tablets | Valid |
| 217770 | Tenof Tablet | Strip of 30 tablets | Valid |
| 217914 | Teravir Tablet | Strip of 30 tablets | Valid |
| 219209 | Tenfoclear 300mg Tablet | Bottle of 30 tablets | Valid |
| 219978 | Tenarica Tablet | Bottle of 30 tablets | Valid |
| 221171 | Tenolam-AR Kit | Strip of 2 kit | Valid |
| 222834 | Tinovir Tablet | Bottle of 30 tablets | Valid |
| 223534 | Timeovir 300 Tablet | Bottle of 30 tablets | Valid |
| 225647 | Tudofovir Tablet | Bottle of 30 tablets | Valid |
| 236550 | Viro 4 Kit | Packet of 1 Kit | Valid |
| 236608 | Valten 300mg Tablet | Bottle of 30 tablets | Valid |
| 237117 | Vipteno 300mg Tablet | Bottle of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-tenofovir_disoproxil-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tenofovir Disoproxil the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 30 tablets | 11 |
| Pack and dosage form | strip of 10 tablets | 3 |
| Pack and dosage form | packet of 1 Kit | 3 |
| Pack and dosage form | strip of 30 tablets | 2 |
| Pack and dosage form | strip of 2 kit | 1 |
| Strength (first ingredient only, as recorded) | Tenofovir disoproxil fumarate (300mg) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tenofovir_disoproxil-1 -->

## Safety Considerations

The data compiled for this report contain no package-insert warnings, contraindications or drug-interaction records. Please refer to the package insert for safety information.

The knowledge graph links the drug to a number of conditions as potential contraindications. These come from graph edges, not label text, and should be verified against the label. The main groups are:
- **Cardiac rhythm**: long QT syndrome, familial long QT syndrome, torsades de pointes
- **Liver**: liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, gallbladder disease, hepatitis C virus infection
- **Kidney and bone/mineral**: kidney disease, Fanconi renotubular syndrome, hypophosphatemia, osteomalacia, rickets
- **Metabolic**: lactic acidosis, hypertriglyceridemia, obesity
- **Neuropsychiatric**: epilepsy, anxiety disorder, dysthymic disorder, delusional disorder, paranoid schizophrenia

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on preclinical macaque studies and reviews (evidence level L4), with no clinical trials. SIV infection is an animal model, so the findings support the existing HIV indication rather than a new human one. The other predicted indications have little or no supporting evidence.

**To proceed, the following is needed:**
- A clear human-disease target, since SIV and feline AIDS are not human indications. Any repurposing work should look at other human conditions.
- Mechanism of action data for tenofovir disoproxil, which is not available.
- Package insert warnings and contraindications from the Indian regulator, which are required before safety screening can proceed.
- Review of the knowledge-graph contraindication signals (liver, kidney, bone and QT-related) against the label.
- Remapping of the obsolete disease term (familial combined hyperlipidemia) and verification of the unsupported rare neurodevelopmental prediction before any further consideration.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Viread (tenofovir disoproxil fumarate) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=33fd6418-fbdc-42ca-a50d-ce2a476a5418) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

