---
layout: default
title: Lamivudine
parent: Model Prediction Only (L5)
nav_order: 469
evidence_level: L5
indication_count: 5
monitor_inn: "Lamivudine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia", "chronic hepatitis C virus infection"]
last_modified_at: 2026-11-24
description: "Lamivudine: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: Chronic hepatitis B virus infection, HIV infectious disease, AIDS"
---

# Lamivudine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Lamivudine: From HIV/Hepatitis B Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Lamivudine is a nucleoside reverse transcriptase inhibitor whose relations to chronic hepatitis B, HIV infection and AIDS are recorded in the knowledge graph, and it is marketed in India under many registrations.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome (FIV infection in cats)**, with **0 clinical trials** and **3 publications** (all veterinary or preclinical) currently supporting this direction.
This is a veterinary research question rather than a new human indication.

<!-- review:begin in-lic-20261124c-lamivudine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Lamivudine is a nucleoside reverse transcriptase inhibitor whose relations to chronic hepatitis B, HIV infection and AIDS are recorded in the knowledge graph, and it is marketed in India under many single-ingredient registrations." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-lamivudine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic hepatitis B virus infection, HIV infectious disease, AIDS (relations recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

The evidence level is L5 because no cited study investigates lamivudine alone in this disease. The three cat or in vitro FIV studies test multi-drug regimens, so the contribution of lamivudine cannot be separated. The system's preliminary rating was L3, but it is lowered here under the evidence ceiling rule.

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for lamivudine: "Lamivudine is an antiretroviral agent. […] Lamivudine is a synthetic nucleoside analogue. Intracellularly, lamivudine is phosphorylated to its active 5′-triphosphate metabolite, lamivudine triphosphate (3TC-TP). The principal mode of action of 3TC-TP is inhibition of HIV-1 reverse transcriptase (RT) via DNA chain termination after incorporation of the nucleotide analogue." ([DailyMed: Epivir (lamivudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89226149-47fa-4f7d-bb1f-1aa7034486b8), label version 2024-08-15; accessed 2026-11-19.) Lamivudine is known as a nucleoside reverse transcriptase inhibitor (NRTI), a class that blocks viral DNA synthesis by the viral reverse transcriptase.

Feline immunodeficiency virus (FIV) is a lentivirus that causes an AIDS-like disease in cats. Its reverse transcriptase is homologous to that of HIV-1, and several NRTIs active against HIV also act against FIV. FIV infection in cats is therefore used as an animal model of HIV. A shared mechanism is plausible.

The caveats are important. The studies retrieved are veterinary observations and in vitro work, not human trials. Lamivudine was always given in combination (with zidovudine, or with zidovudine and abacavir), so its individual effect is unknown. This prediction mainly supports the mechanism rather than opening a new human use.

Other predictions in the list were also reviewed:
- **Simian immunodeficiency virus infection (score 0.9993)**: macaque studies show viral suppression with combination regimens including lamivudine and the same M184V resistance mutation seen in HIV. This is an animal model of the existing HIV use, not a new human indication.
- **Chronic hepatitis C (score 0.9911)**: HCV replicates through an RNA-dependent RNA polymerase without a reverse transcription step, so direct anti-HCV activity is not expected. The retrieved papers are general HBV/HCV reviews, and the link likely reflects co-mention with HBV. Repurposing is not warranted.
- **A rare neurodevelopmental disorder and an obsolete familial combined hyperlipidemia term**: model output only, with no studies and no evident mechanism.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22816032](https://pubmed.ncbi.nlm.nih.gov/22816032/) | 2012 | Veterinary cohort | Viruses | Compared zidovudine alone and with interferon-α, lamivudine or valproic acid in naturally FIV-infected cats over one year, using clinical, viral load and CD4+/CD8+ measures |
| [25855689](https://pubmed.ncbi.nlm.nih.gov/25855689/) | 2016 | Veterinary long-term follow-up | J Feline Med Surg | Effects of long-term antiretroviral therapy (starting with zidovudine) over 5–6 years in FIV-infected domestic cats |
| [11684314](https://pubmed.ncbi.nlm.nih.gov/11684314/) | 2002 | In vitro / preclinical | Antiviral Res | Combined zidovudine, lamivudine and abacavir suppressed FIV replication in vitro; FIV is discussed as a model for HIV |

---

<!-- review:begin in-lt-20261225-lamivudine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Lamivudine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | YRG CARE Medical Ctr., VHS Chennai CRS · NARI Pune CRS · NARI Clinic at NIV CRS and 1 more | 2005-05 – 2010-05 |
| [NCT03675815](https://clinicaltrials.gov/study/NCT03675815) | Body Composition Sub-study of the D2EFT Trial | Phase 4 | Completed | 155 | Chennai Antiviral Research aznd Treatment (CART) Clinical Research Site | 2019-12-05 – 2024-01-15 |
| [NCT00380614](https://clinicaltrials.gov/study/NCT00380614) | A Randomized Controlled Trial of Lamivudine in Acute Hepatitis B | Phase 4 | Completed | – | G.B. Pant Hospital | 2002-01 – 2005-03 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | NARI Clinic at Gadikhana Dr. Kotnis Municipal Dispensary CRS · NARI Clinic at NIV CRS · NARI Pune CRS and 1 more | 2005-02 – 2015-05 |
| [NCT00410202](https://clinicaltrials.gov/study/NCT00410202) | Entecavir Plus Adefovir Combination Therapy Versus Entecavir Monotherapy vs Therapy With Adefovir Plus Lamivudine for Chronic Hepatitis B Infected Sub… | Phase 3 | Completed | 629 | Local Institution | 2008-03 – 2012-07 |
| [NCT01352715](https://clinicaltrials.gov/study/NCT01352715) | Study of Options for Second-Line Effective Combination Therapy (SELECT) | Phase 3 | Completed | 515 | BJ Medical College CRS (31441) · NARI Pune CRS · Y.R.G Ctr, for AIDS Research and Education (11701) | 2012-03-13 – 2014-10-29 |
| [NCT00076336](https://clinicaltrials.gov/study/NCT00076336) | Telbivudine Versus Lamivudine in Adults With Decompensated Chronic Hepatitis B and Evidence of Cirrhosis | Phase 3 | Completed | 232 | Novartis | 2003-12 |
| [NCT00332306](https://clinicaltrials.gov/study/NCT00332306) | Safety and Efficacy of Two Once Daily Anti Retroviral Treatment Regimens Along With Anti-tuberculosis Treatment | Phase 3 | Unknown | 180 | Tuberculosis Research Centre | 2006-06 – 2011-12 |
| [NCT03563742](https://clinicaltrials.gov/study/NCT03563742) | A Study to Determine the Safety and Efficacy of Rilpivirine in Treatment-naive Indian Participants With Human Immunodeficiency Virus Type 1 (HIV-1) In… | Phase 3 | Terminated | 58 | Chennai Antiviral Research and Treatment(CART) Clinical Research Site · YRGCARE · Manipal University-Kasturba Medical College and 2 more | 2018-09-24 – 2021-06-28 |
| [NCT00099632](https://clinicaltrials.gov/study/NCT00099632) | Comparison of Three Anti-HIV Regimens to Prevent Nevirapine Resistance in Women Who Take Nevirapine During Pregnancy | Phase 2 | Completed | 484 | Byramjee Jeejeebhoy Government Medical College CRS · Chennai Antiviral Research and Treatment (CART) CRS | 2006-03 – 2011-11 |
| [NCT00307151](https://clinicaltrials.gov/study/NCT00307151) | Antiviral Responses to NNRTI-Based vs. PI-Based ARV Therapy in HIV Infected Infants Who Have or Have Not Received Single Dose NVP for Prevention of Mo… | Phase 2 | Completed | 452 | BJ Medical College CRS | 2005-12 – 2016-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-lamivudine-1 -->

## India Market Information

At least 20 registrations are on record (the list may be partial). The records contain no approved-indication text.

<!-- review:begin in-lic-20261124c-lamivudine-2 -->

> **Review correction (2026-11-24)**: Originally stated: "At least 20 single-ingredient registrations are on record (the list may be partial)." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-lamivudine-2 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 104911 | Heptavir 150mg Tablet | Strip of 10 tablets | Valid |
| 105603 | Hivir 100mg Tablet | Strip of 10 tablets | Valid |
| 114439 | Jonvir 100 Tablet | Bottle of 60 tablets | Valid |
| 114590 | Jonvir-ET Tablet | Bottle of 30 tablets | Valid |
| 124322 | Lavir 150mg Tablet | Bottle of 60 tablets | Valid |
| 125461 | Lamidac 100mg Tablet | Strip of 10 tablets | Valid |
| 155082 | Nexvir Z Tablet | Strip of 10 tablets | Valid |
| 155121 | Nevilast Tablet | Strip of 10 tablets | Valid |
| 210934 | Stavex LN 150 mg/30 mg/200 mg Tablet | Strip of 30 tablets | Valid |
| 217309 | Telura Tablet | Strip of 30 tablets | Valid |
| 222959 | Trezav Ped Tablet | Bottle of 60 tablets | Valid |
| 226962 | Tapivir 100mg Tablet | Strip of 10 tablets | Valid |
| 230182 | Trilavir L Tablet | Bottle of 30 tablets | Valid |
| 234433 | Vonaday 300mg/300mg/600mg Tablet | Strip of 30 tablets | Valid |
| 236909 | Virolam 100mg Tablet | Strip of 10 tablets | Valid |
| 237436 | Virofovir 300 mg/300 mg Tablet | Strip of 30 tablets | Valid |
| 239119 | Virocomb E 150mg/300mg/600mg kit | Packet of 3 tablets | Valid |
| 239597 | Virolam 150mg Tablet | Strip of 10 tablets | Valid |
| 248500 | Zidolam N N 150 mg/300 mg/200 mg Tablet | Strip of 30 tablets | Valid |
| 251472 | Zidovex LN 150 mg/300 mg/200 mg Tablet | Strip of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All dosage forms listed are oral.

---

<!-- review:begin in-lf-20261225-lamivudine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lamivudine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | strip of 30 tablets | 6 |
| Pack and dosage form | bottle of 60 tablets | 3 |
| Pack and dosage form | bottle of 30 tablets | 2 |
| Pack and dosage form | packet of 3 tablets | 1 |
| Strength (first ingredient only, as recorded) | Lamivudine (150mg) | 9 |
| Strength (first ingredient only, as recorded) | Lamivudine (100mg) | 5 |
| Strength (first ingredient only, as recorded) | Lamivudine (300mg) | 5 |
| Strength (first ingredient only, as recorded) | Lamivudine (30mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lamivudine-1 -->

## Safety Considerations

Package insert warnings and contraindications are not available in the data compiled for this report. Please refer to the package insert for label safety information.

**Knowledge-graph contraindication relations** (these come from the knowledge graph, not label text): liver failure, liver disease, fatty liver disease, non-alcoholic steatohepatitis, kidney disease, pancreatitis, gallbladder disease, lactic acidosis, neutropenia, agranulocytosis, anemia, macrocytic anemia, myopathy, myositis, dermatomyositis, hypertriglyceridemia, obesity disorder, and others.

**Drug interactions:** 145 interactions were found. Those with a moderate level are lactitol, mannitol, naltrexone, orlistat and sorbitol. Others (for example metformin, omeprazole, pantoprazole, morphine and vancomycin) have an unclassified level.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting evidence is a few veterinary and preclinical studies of lamivudine-containing combinations, with no clinical trials and no isolated lamivudine effect. The prediction is mechanistically plausible but offers little new human therapeutic value, and the other high-scoring predictions have no meaningful support.

**To proceed, the following is needed:**
- Studies that test lamivudine alone against FIV, to establish a clear drug-specific effect
- Mechanism of action data for lamivudine
- Package insert warnings and contraindications from the India regulatory record
- A decision on whether a veterinary indication is within the scope of the repurposing programme

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Epivir (lamivudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89226149-47fa-4f7d-bb1f-1aa7034486b8) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

