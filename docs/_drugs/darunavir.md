---
layout: default
title: Darunavir
parent: Model Prediction Only (L5)
nav_order: 234
evidence_level: L5
indication_count: 4
monitor_inn: "Darunavir"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-11-24
description: "Darunavir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease"
---

# Darunavir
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

## Darunavir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Darunavir is an HIV protease inhibitor whose original uses, as recorded in the knowledge graph, are HIV infectious disease and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, a veterinary condition.
There are **0 clinical trials** and **0 publications** directly studying this disease, so the prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease; AIDS (relation recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for darunavir: "Darunavir is an HIV-1 antiviral drug. […] Darunavir is an inhibitor of the HIV-1 protease. It selectively inhibits the cleavage of HIV-1 encoded Gag-Pol polyproteins in infected cells, thereby preventing the formation of mature virus particles." ([DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f), label version 2025-08-29; accessed 2026-11-19.) Based on known information, darunavir belongs to the HIV protease inhibitor class. Its use against HIV and AIDS is recorded in the knowledge graph, and mechanistically it may be applicable to related lentiviral diseases.

Feline immunodeficiency virus (FIV) is a lentivirus related to HIV-1, so a conceptual rationale for protease inhibition exists. However, FIV protease differs from HIV-1 protease in substrate specificity and inhibitor sensitivity. No data compiled for this report show darunavir activity against FIV protease.

The high TxGNN score is a model prediction only. This is also a veterinary indication and is not directly relevant to human drug repurposing.

Other predictions in the list are weaker:
- **Simian immunodeficiency virus (SIV) infection** (score 0.9997) has four publications, all nonhuman primate studies of combination antiretroviral therapy. These are indirect: they concern SIV rather than feline disease, and darunavir's contribution cannot be isolated from the combinations. Under the evidence rules, no cited study directly addresses the top-ranked disease, so it stays at L5.
- **A rare neurodevelopmental disorder with ataxic gait** (score 0.9997) has no plausible mechanistic link and likely reflects network-proximity artefacts.
- **Obsolete familial combined hyperlipidemia** (score 0.9919) has only an adverse-effect link, since protease inhibitors can cause dyslipidemia. The disease term is obsolete in the ontology.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for feline acquired immunodeficiency syndrome.

For the related prediction, simian immunodeficiency virus infection, the following nonhuman primate studies were found. They are indirect evidence and do not study the predicted disease:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25033210](https://pubmed.ncbi.nlm.nih.gov/25033210/) | 2014 | Preclinical (nonhuman primate) | PloS one | Suppressive combination antiretroviral therapy plus the histone deacetylase inhibitor SAHA in SIV-infected Chinese rhesus macaques, as a model of the viral reservoir |
| [26150024](https://pubmed.ncbi.nlm.nih.gov/26150024/) | 2016 | Preclinical (nonhuman primate) | AIDS Res Hum Retroviruses | Comparison of two coformulated injectable combination antiretroviral regimens in SIV-infected rhesus macaques |
| [21505294](https://pubmed.ncbi.nlm.nih.gov/21505294/) | 2011 | Preclinical (nonhuman primate) | AIDS | Auranofin restricted the viral reservoir in the monkey AIDS model and contained viral load after ART suspension |
| [22737073](https://pubmed.ncbi.nlm.nih.gov/22737073/) | 2012 | Preclinical (nonhuman primate) | PLoS Pathogens | A highly intensified ART regimen induced long-term viral suppression and restricted the viral reservoir in a simian AIDS model |

The supplied abstracts are truncated, so whether darunavir is part of these regimens should be verified.

---

<!-- review:begin in-lt-20261225-darunavir-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Darunavir is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03017872](https://clinicaltrials.gov/study/NCT03017872) | Dolutegravir and Darunavir Evaluation in Adults Failing Therapy | Phase 4 | Unknown | 831 | CART CRS, VHS Hospital | 2017-11-23 – 2023-10-31 |
| [NCT01641367](https://clinicaltrials.gov/study/NCT01641367) | A5288/MULTI-OCTAVE: Management Using Latest Technologies to Optimize Combination Therapy After Viral Failure | Phase 4 | Completed | 545 | BJ Medical College CRS (31441) · Chennai Antiviral Research and Treatment (CART) CRS (11701) | 2013-02-22 – 2018-12-31 |
| [NCT03675815](https://clinicaltrials.gov/study/NCT03675815) | Body Composition Sub-study of the D2EFT Trial | Phase 4 | Completed | 155 | Chennai Antiviral Research aznd Treatment (CART) Clinical Research Site | 2019-12-05 – 2024-01-15 |
| [NCT01138605](https://clinicaltrials.gov/study/NCT01138605) | TMC114-TiDP29-C232 - Study Providing Continued Access to Treatment With Darunavir (DRV)/Ritonavir (Rtv) for Children Coming From Any of the Three Ongo… | Phase 2 | Completed | 46 | Chennai | 2010-10-13 – 2017-11-23 |
| [NCT00919854](https://clinicaltrials.gov/study/NCT00919854) | A Safety Study to Evaluate the Antiviral Activity of Darunavir in Combination With Ritonavir in HIV 1 Infected Children | Phase 2 | Completed | 27 | Chennai | 2009-09 – 2011-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-darunavir-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261106-darunavir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "At least the following authorisations are recorded (8 single-ingredient licences, all valid, none cancelled)." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-darunavir-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 59933 | Daruvir 600mg Tablet | Bottle of 60 tablets | Valid |
| 61245 | Durart-R 450 Tablet | Bottle of 60 tablets | Valid |
| 63166 | Daruvir 600 R Tablet | Bottle of 60 tablets | Valid |
| 63782 | Danavir 600 Tablet | Bottle of 60 tablets | Valid |
| 64510 | Daruvir 800 R Tablet | Bottle of 30 tablets | Valid |
| 66955 | Danavir 300mg Tablet | Bottle of 30 tablets | Valid |
| 236379 | Virem 600mg Tablet | Bottle of 60 tablets | Valid |
| 238628 | Virem 300mg Tablet | Bottle of 120 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All products are oral tablets.

---

<!-- review:begin in-lf-20261225-darunavir-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Darunavir the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 60 tablets | 5 |
| Pack and dosage form | bottle of 30 tablets | 2 |
| Pack and dosage form | bottle of 120 tablets | 1 |
| Strength (first ingredient only, as recorded) | Darunavir (600mg) | 4 |
| Strength (first ingredient only, as recorded) | Darunavir (300mg) | 2 |
| Strength (first ingredient only, as recorded) | Darunavir (400mg) | 1 |
| Strength (first ingredient only, as recorded) | Darunavir (800mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-darunavir-1 -->

## Safety Considerations

- **Contraindications recorded in the knowledge graph (not label text):** liver failure, liver disease, cirrhosis of liver, gallbladder disease, hyperglycemia, diabetes mellitus, diabetic ketoacidosis, chronic hepatitis B virus infection, hepatitis C virus infection (acute and chronic), hypertriglyceridemia, hemophilia, and symptomatic hemophilia in female carriers.
- **Drug interactions:** 209 interactions were identified. Most of those listed are Moderate, including:
  - antidiabetic agents (acarbose, metformin, pioglitazone, alogliptin, saxagliptin, canagliflozin, dapagliflozin, chlorpropamide, acetohexamide, albiglutide)
  - corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone)
  - aprepitant and clarithromycin
  
  **Cisapride is a Major interaction.**
- **Metabolic note:** protease inhibitors are associated with dyslipidemia and glucose disturbance. This matters particularly for the hyperlipidemia prediction.

Package insert warnings and contraindications were not available for this report; please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for feline acquired immunodeficiency syndrome is supported only by a model score, with no directly relevant trials or publications (L5). It is also a veterinary indication. The related SIV literature is indirect and preclinical.

**To proceed, the following is needed:**
- Mechanism of action data for darunavir
- Evidence of darunavir activity against FIV protease (in vitro enzyme or cell assays)
- Package insert warnings and contraindications from the Indian regulator, which are currently missing and block safety screening
- Verification of the regimen composition in the SIV studies, to see whether darunavir was actually used
- Confirmation of whether a veterinary indication falls within the scope of this repurposing programme

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Prezista (darunavir) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814301f9-c990-46a5-b481-2879a521a16f) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

