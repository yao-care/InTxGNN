---
layout: default
title: Nevirapine
parent: Model Prediction Only (L5)
nav_order: 589
evidence_level: L5
indication_count: 3
monitor_inn: "Nevirapine"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Nevirapine: predicted new indication Simian immunodeficiency virus infection (evidence level L5). In India: 9 listed products (9 not discontinued)"
---

# Nevirapine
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

## Nevirapine: Simian immunodeficiency virus infection
{: .text-alpha }

## One-Sentence Summary

Nevirapine is an HIV-1 reverse transcriptase inhibitor, originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus infection**, but there are **no registered clinical trials** and the **14 publications** retrieved are mostly laboratory or animal-model studies, none of which test nevirapine as a treatment for this disease. This is a model prediction with little direct support.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for nevirapine: "Nevirapine is an antiretroviral drug. […] Nevirapine is a non-nucleoside reverse transcriptase inhibitor (NNRTI) of HIV-1. Nevirapine binds directly to reverse transcriptase (RT) and blocks the RNA-dependent and DNA-dependent DNA polymerase activities by causing a disruption of the enzyme's catalytic site." ([DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15), label version 2026-10-08; accessed 2026-11-19.) Based on known information, nevirapine is a non-nucleoside reverse transcriptase inhibitor (NNRTI). Its efficacy in HIV infection is established, and the predicted disease involves a closely related lentivirus that also depends on reverse transcriptase.

The high score most likely reflects this shared viral target class rather than true susceptibility. SIV reverse transcriptase is generally intrinsically resistant to NNRTIs. Only chimeric SIV/HIV constructs (SHIV) carrying the HIV-1 reverse transcriptase gene are expected to respond. The retrieved studies use such chimeras as laboratory and animal models for studying antiviral resistance. None of them evaluates nevirapine as a treatment for SIV infection itself.

The indication is relevant mainly to veterinary or preclinical-model research. It offers no human clinical need beyond the already established HIV use. No cited study directly addresses SIV infection as a treatment target for nevirapine, so the evidence level is L5.

The other two predictions are weaker:
- **Feline acquired immunodeficiency syndrome** (score 0.9985): supported by a single biochemical and structural comparison of NNRTIs against feline and human immunodeficiency virus reverse transcriptases (PMID 38031646). It is indirect and has no clinical data.
- **A rare neurodevelopmental disorder with ataxic gait, absent speech and decreased cortical white matter** (score 0.9982): no mechanistic link, trials or literature.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The table lists the most relevant publications. None tests nevirapine as a treatment for SIV infection in a controlled clinical setting.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11020686](https://pubmed.ncbi.nlm.nih.gov/11020686/) | 2000 | Review | Annals of Emergency Medicine | Non-occupational HIV post-exposure prophylaxis; animal studies of antiretrovirals against SIV provide indirect support |
| [11375059](https://pubmed.ncbi.nlm.nih.gov/11375059/) | 2001 | Animal model study | AIDS Research and Human Retroviruses | RT-SHIV monkey model for studying emergence and reversal of reverse transcriptase drug resistance |
| [19195672](https://pubmed.ncbi.nlm.nih.gov/19195672/) | 2009 | Animal model study | Virology | RT-SHIV carrying HIV-1 reverse transcriptase transmits efficiently by the vaginal route in rhesus macaques |
| [15564466](https://pubmed.ncbi.nlm.nih.gov/15564466/) | 2004 | In vitro study | Journal of Virology | SIV/HIV chimera expressing HIV-1 reverse transcriptase to study NNRTI resistance, because NNRTIs do not effectively inhibit SIV reverse transcriptase |
| [7541200](https://pubmed.ncbi.nlm.nih.gov/7541200/) | 1995 | In vitro study | Biochem Biophys Res Commun | SIV carrying HIV-1 reverse transcriptase is sensitive to NNRTIs, whereas wild-type SIV is not |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro study | Antiviral Therapy | Activity of 16 approved anti-HIV drugs against HIV-2, SIV and SHIV, relevant to treatment and prophylaxis |
| [16859727](https://pubmed.ncbi.nlm.nih.gov/16859727/) | 2006 | In vitro study | Virology | Inhibition of endogenous reverse transcription in HIV-1 and SIV virions by NRTIs and NNRTIs |
| [12234864](https://pubmed.ncbi.nlm.nih.gov/12234864/) | 2002 | In vitro study | Antimicrob Agents Chemother | Integrase inhibitor L-708,906 tested in combination with nevirapine, zidovudine and nelfinavir; combinations were subsynergistic |

<!-- review:begin in-lt-20261225-nevirapine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Nevirapine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | NARI Clinic at Gadikhana Dr. Kotnis Municipal Dispensary CRS · NARI Clinic at NIV CRS · NARI Pune CRS and 1 more | 2005-02 – 2015-05 |
| [NCT00061321](https://clinicaltrials.gov/study/NCT00061321) | Daily Nevirapine to Prevent Mother to Infant Transmission of HIV | Phase 3 | Completed | 770 | BJ Medical College | 2002-08 – 2007-09 |
| [NCT00332306](https://clinicaltrials.gov/study/NCT00332306) | Safety and Efficacy of Two Once Daily Anti Retroviral Treatment Regimens Along With Anti-tuberculosis Treatment | Phase 3 | Unknown | 180 | Tuberculosis Research Centre | 2006-06 – 2011-12 |
| [NCT01805258](https://clinicaltrials.gov/study/NCT01805258) | Efficacy and Safety of Concomitant Use of Nevirapine and Rifampicin With HIV-TB | Phase 3 | Completed | 135 | All India Institute of Medical Sciences | 2007-06 – 2013-02 |
| [NCT00099632](https://clinicaltrials.gov/study/NCT00099632) | Comparison of Three Anti-HIV Regimens to Prevent Nevirapine Resistance in Women Who Take Nevirapine During Pregnancy | Phase 2 | Completed | 484 | Byramjee Jeejeebhoy Government Medical College CRS · Chennai Antiviral Research and Treatment (CART) CRS | 2006-03 – 2011-11 |
| [NCT00307151](https://clinicaltrials.gov/study/NCT00307151) | Antiviral Responses to NNRTI-Based vs. PI-Based ARV Therapy in HIV Infected Infants Who Have or Have Not Received Single Dose NVP for Prevention of Mo… | Phase 2 | Completed | 452 | BJ Medical College CRS | 2005-12 – 2016-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 7 trials found, 7 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-nevirapine-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261201s-nevirapine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient registrations are on record." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-nevirapine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 151136 | Nevimune Tablet | Strip of 10 tablets | Valid |
| 152025 | Nevimune 400mg Tablet XR | Strip of 10 tablet xr | Valid |
| 154488 | Nevihope 200mg Tablet | Bottle of 60 tablets | Valid |
| 155632 | Nevir 200mg Tablet | Bottle of 60 tablets | Valid |
| 156337 | Nevimune Tablet | Bottle of 60 tablets | Valid |
| 156576 | Nevipan 200mg Tablet | Bottle of 60 tablets | Valid |
| 157101 | Neviretro 200mg Tablet | Strip of 10 tablets | Valid |
| 157236 | Nevirex 200mg Tablet | Strip of 10 tablets | Valid |
| 157478 | Nevir -ER Tablet | Packet of 30 tablet er | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-nevirapine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Nevirapine the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 60 tablets | 4 |
| Pack and dosage form | strip of 10 tablets | 3 |
| Pack and dosage form | strip of 10 tablet xr | 1 |
| Pack and dosage form | packet of 30 tablet er | 1 |
| Strength (first ingredient only, as recorded) | Nevirapine (200mg) | 7 |
| Strength (first ingredient only, as recorded) | Nevirapine (400mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-nevirapine-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** contraindication-type relations are recorded with liver failure, liver disease, drug-induced liver injury, gallbladder disease, chronic hepatitis B and C virus infection, rash (exanthem), Stevens-Johnson syndrome, toxic epidermal necrolysis (Lyell syndrome), rhabdomyolysis and nodular fasciitis. These point mainly to liver and severe skin reaction risks.
- **Drug Interactions:** 207 interactions are recorded. The first 20 listed are all of moderate level, including rabeprazole, bupropion, aprepitant, clarithromycin, dexamethasone, prednisolone, budesonide, ondansetron, granisetron and naltrexone.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model scoring alone. SIV reverse transcriptase is generally resistant to NNRTIs, no clinical trials exist, and no cited study directly tests nevirapine against this disease. The indication also has no apparent human clinical need beyond the existing HIV use, while nevirapine carries liver and severe skin reaction risks and a large interaction burden.

**To proceed, the following is needed:**
- Direct in vitro or animal data on nevirapine activity against wild-type SIV (not only SHIV chimeras)
- Mechanism of action data
- Package insert warnings and contraindications from the India licence holders
- A clear human or veterinary use case that justifies the safety risks

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: nevirapine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f6c3eed-2a5d-46ed-9a7c-59715f338a15) |
| 2026-12-01 | "Nine valid single-ingredient registrations are on record." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 7 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

