---
layout: default
title: Entecavir
parent: Model Prediction Only (L5)
nav_order: 309
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Entecavir"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "hepatitis, viral, animal", "hepatitis E virus infection", "hepatitis A virus infection"]
description: "Entecavir: predicted new indication Chronic hepatitis C virus infection (evidence level L5). In India: at least 20 listed products"
---

# Entecavir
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

## Entecavir: Chronic hepatitis C virus infection
{: .text-alpha }

## One-Sentence Summary

Entecavir is a guanosine nucleoside analogue that inhibits hepatitis B virus polymerase. The TxGNN model predicts it may be relevant to **chronic hepatitis C virus infection**, but none of the **2 clinical trials** and **20 publications** compiled for this report tests entecavir as a treatment for hepatitis C. The evidence is indirect and limited to HBV/HCV co-infection management.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Chronic hepatitis C virus infection |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for entecavir: "Entecavir is an antiviral drug against hepatitis B virus. […] Entecavir, a deoxyguanosine nucleoside analogue with activity against HBV reverse transcriptase (rt), is efficiently phosphorylated to the active triphosphate form, which has an intracellular half-life of 15 hours. By competing with the natural substrate deoxyguanosine triphosphate, entecavir triphosphate functionally inhibits all three activities of the HBV reverse transcriptase: base priming, reverse transcription of the negative strand from the pregenomic messenger RNA, and synthesis of the positive strand of HBV DNA." ([DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20), label version 2019-11-06; accessed 2026-11-19.) Entecavir is known to act on the polymerase of hepatitis B virus, a DNA virus. Hepatitis C virus is an RNA virus that replicates through its own NS5B RNA-dependent RNA polymerase. Entecavir has no recognized direct activity against that target.

The only plausible link is clinical rather than pharmacological. Some patients carry both hepatitis viruses, and during direct-acting antiviral treatment for hepatitis C the hepatitis B virus can reactivate. Entecavir has been studied as a way to prevent that reactivation. This is management of the co-infection, not evidence that entecavir treats hepatitis C. The high TxGNN score most likely reflects the closeness of the hepatitis viruses in the model's network, and should not be read as evidence of anti-HCV efficacy.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Completed | 23 | Direct-acting antivirals in HCV/HBV co-infected patients, studying how often HBV reactivates during anti-HCV therapy. The intervention is the HCV antiviral, not entecavir. |
| [NCT04405011](https://clinicaltrials.gov/study/NCT04405011) | Not applicable | Unknown | 60 | Three-arm open-label randomized study of whether nucleos(t)ide analogue prophylaxis (12 vs 24 weeks) prevents HBV reactivation during anti-HCV therapy. It targets HBV prophylaxis, not HCV treatment. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34864158](https://pubmed.ncbi.nlm.nih.gov/34864158/) | 2022 | Randomized trial | Clin Gastroenterol Hepatol | Entecavir prevents HBV reactivation during direct-acting antiviral therapy in HCV/HBV dual infection. It does not show an anti-HCV effect. |
| [28230928](https://pubmed.ncbi.nlm.nih.gov/28230928/) | 2017 | Study | J Gastroenterol Hepatol | Risk of HBV reactivation in chronic hepatitis C patients with HBV infection treated with direct-acting antivirals. |
| [35108715](https://pubmed.ncbi.nlm.nih.gov/35108715/) | 2022 | Study | Dig Dis | Incidence and clinical course of HBV reactivation in patients treated with direct-acting antivirals for hepatitis C. |
| [36146665](https://pubmed.ncbi.nlm.nih.gov/36146665/) | 2022 | Cohort | Viruses | HCV reactivation in 66 anti-HCV-positive chronic hepatitis B patients receiving anti-HBV nucleos(t)ide analogues. |
| [24773464](https://pubmed.ncbi.nlm.nih.gov/24773464/) | 2014 | Review | Expert Opin Pharmacother | Advances in treating HBV/HCV coinfection. |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | Antivirals for hepatitis B and C and their effects on kidney function. |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Review | Wien Med Wochenschr | Treatment and future prospects for chronic hepatitis B and C. |
| [32173307](https://pubmed.ncbi.nlm.nih.gov/32173307/) | 2020 | Review | Clin Res Hepatol Gastroenterol | Present and future management of viral hepatitis B and C in children. |
| [24868325](https://pubmed.ncbi.nlm.nih.gov/24868325/) | 2014 | Review | World J Hepatol | Management of hepatitis B and C before and after liver and kidney transplantation. |
| [35327336](https://pubmed.ncbi.nlm.nih.gov/35327336/) | 2022 | Review | Biomedicines | Overview of therapy for chronic viral hepatitis. |

<!-- review:begin in-lt-20261225-entecavir-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Entecavir is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00410072](https://clinicaltrials.gov/study/NCT00410072) | Entecavir Plus Tenofovir Combination Therapy Versus Entecavir Monotherapy in Naive Subjects With Chronic Hepatitis B | Phase 3 | Completed | 669 | Local Institution | 2007-04 – 2010-10 |
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |
| [NCT00065507](https://clinicaltrials.gov/study/NCT00065507) | Comparison of Entecavir to Adefovir in Chronic Hepatitis B Virus (HBV) Patients With Hepatic Decompensation | Phase 3 | Completed | 195 | Local Institution | 2003-08 – 2013-05 |
| [NCT01079806](https://clinicaltrials.gov/study/NCT01079806) | A Phase III Study of the Safety and Efficacy of Entecavir in Pediatric Patients With Chronic Hepatitis B Virus Infection | Phase 3 | Completed | 180 | Local Institution | 2010-06-30 – 2018-03-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-entecavir-1 -->

## India Market Information

Entecavir is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The records may be partial. The approved indication text is not recorded in the local data.

<!-- review:begin in-lic-20261201p-entecavir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Entecavir is marketed in India, with 20 valid single-ingredient licences and no cancelled licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-entecavir-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 14427 | Austavir 0.5 Tablet | Strip of 10 tablets | Valid |
| 16148 | Austavir 1mg Tablet | Strip of 10 tablets | Valid |
| 42536 | Cgtec 0.5mg Tablet | Strip of 10 tablets | Valid |
| 72382 | Entavir 0.5mg Tablet | Strip of 10 tablets | Valid |
| 72781 | Entehep 0.5 Tablet | Bottle of 30 tablets | Valid |
| 72804 | Entavir 1mg Tablet | Strip of 10 tablets | Valid |
| 72839 | Encure Tablet | Strip of 10 tablets | Valid |
| 74199 | Entehep 1 Tablet | Bottle of 30 tablets | Valid |
| 75200 | Entimate Tablet | Bottle of 30 tablets | Valid |
| 75964 | Entarica 0.5 Tablet | Strip of 10 tablets | Valid |
| 76215 | Entarica 1mg Tablet | Strip of 10 tablets | Valid |
| 76470 | Entarica 0.5 Tablet | Bottle of 30 tablets | Valid |
| 77129 | Entimate 0.5 Tablet | Strip of 10 tablets | Valid |
| 77463 | Entabest 0.5 Tablet | Bottle of 30 tablets | Valid |
| 77802 | Entarica 1 Tablet | Bottle of 30 tablets | Valid |
| 80034 | Entacover 0.5 Tablet | Strip of 10 tablets | Valid |
| 81560 | Encarvir 0.5mg Tablet | Strip of 10 tablets | Valid |
| 105508 | Hepalo 0.5 Tablet | Strip of 10 tablets | Valid |
| 243915 | X Vir 0.5mg Tablet | Bottle of 30 tablets | Valid |
| 244186 | X Emo 0.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-entecavir-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Entecavir the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 13 |
| Pack and dosage form | bottle of 30 tablets | 7 |
| Strength (first ingredient only, as recorded) | Entecavir (0.5mg) | 15 |
| Strength (first ingredient only, as recorded) | Entecavir (1mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-entecavir-1 -->

## Safety Considerations

- **Drug Interactions**: 44 interactions were found. The ones listed here are all moderate-level: famotidine, ranitidine, cimetidine, metformin, amphotericin B (including lipid, cholesteryl sulfate and liposomal forms), amoxicillin, mesalazine, balsalazide, olsalazine, sulfasalazine, vancomycin, kanamycin, neomycin, polymyxin B, levofloxacin and orlistat.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Entecavir has no recognized activity against hepatitis C virus. The only related studies use it to prevent hepatitis B reactivation during hepatitis C therapy. The evidence level is L5, because no study tests entecavir as a treatment for hepatitis C.

**To proceed, the following is needed:**
- Mechanism of action data and any laboratory evidence of anti-HCV activity
- A study that directly tests entecavir against hepatitis C virus, if a mechanistic basis is found
- Package insert warnings and contraindications for the Indian products
- Clarification of whether the co-infection prophylaxis use is the actual clinical question, since it is a different question from treating hepatitis C

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Baraclude (entecavir) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046e61c9-9298-4b2e-b76e-b26b81fecd20) |
| 2026-12-01 | "Entecavir is marketed in India, with 20 valid single-ingredient licences and no cancelled " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

