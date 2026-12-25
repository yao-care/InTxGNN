---
layout: default
title: Dolutegravir
parent: Model Prediction Only (L5)
nav_order: 281
evidence_level: L5
indication_count: 3
monitor_inn: "Dolutegravir"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Dolutegravir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease, AIDS"
---

# Dolutegravir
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

## Dolutegravir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Dolutegravir is an HIV integrase inhibitor, originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome (FIV)**, but this is a veterinary indication.
There are **0 clinical trials** and **1 publication** (a preclinical study of a combination regimen in cats), so the evidence is model prediction only for this disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease, AIDS (relations recorded in the knowledge graph; the local licence records contain no indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for dolutegravir: "Dolutegravir is an HIV-1 antiretroviral agent. […] Dolutegravir inhibits HIV integrase by binding to the integrase active site and blocking the strand transfer step of retroviral DNA integration which is essential for the HIV replication cycle. Strand transfer biochemical assays using purified HIV-1 integrase and pre-processed substrate DNA resulted in IC 50 values of 2.7 nM and 12.6 nM." ([DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922), label version 2026-08-25; accessed 2026-11-19.) Based on general knowledge, dolutegravir belongs to the integrase strand transfer inhibitor class. Its activity in HIV infection is recorded in the knowledge graph, and mechanistically it may be applicable to related lentiviral infections.

Feline immunodeficiency virus (FIV) is a lentivirus related to HIV and has its own integrase enzyme, so inhibition is biologically plausible. However, the one retrieved publication tested a three-drug combination (dolutegravir, tenofovir, emtricitabine) in FIV-infected cats. It does not show what dolutegravir alone contributes. The very high TxGNN score is a computational prediction and probably reflects similarity to HIV.

FIV is also an animal disease, so human clinical development pathways do not apply. The evidence level is L5 because no cited study establishes dolutegravir-specific efficacy against this disease.

Two other predictions were also generated:
- **Simian immunodeficiency virus infection** (score 0.9985): macaque studies, including dolutegravir monotherapy in SIV-infected macaques, support a shared integrase target. This is a research and model-system use, not a human therapeutic indication.
- **A rare neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter** (score 0.9980): no mechanistic link, trials or literature were found. This is probably a TxGNN model (deep learning) artifact.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37112803](https://pubmed.ncbi.nlm.nih.gov/37112803/) | 2023 | Preclinical/veterinary study | Viruses | Evaluated pharmacokinetics and clinical outcomes of combination antiretroviral therapy (dolutegravir, tenofovir, emtricitabine) in FIV-infected domestic cats; no definitive therapy currently exists for FIV |

<!-- review:begin in-lt-20261225-dolutegravir-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dolutegravir is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03017872](https://clinicaltrials.gov/study/NCT03017872) | Dolutegravir and Darunavir Evaluation in Adults Failing Therapy | Phase 4 | Unknown | 831 | CART CRS, VHS Hospital | 2017-11-23 – 2023-10-31 |
| [NCT03675815](https://clinicaltrials.gov/study/NCT03675815) | Body Composition Sub-study of the D2EFT Trial | Phase 4 | Completed | 155 | Chennai Antiviral Research aznd Treatment (CART) Clinical Research Site | 2019-12-05 – 2024-01-15 |
| [NCT03048422](https://clinicaltrials.gov/study/NCT03048422) | Evaluating the Efficacy and Safety of Dolutegravir-Containing Versus Efavirenz-Containing Antiretroviral Therapy Regimens in HIV-1-Infected Pregnant W… | Phase 3 | Completed | 643 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2018-01-19 – 2020-10-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-dolutegravir-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35654 | Cipanec 50mg/300mg/300mg Tablet | Bottle of 30 tablets | Valid |
| 107978 | Instgra Tablet | Bottle of 30 tablets | Valid |
| 199998 | Spegra Tablet | Bottle of 30 tablets | Valid |
| 233352 | Viropil Tablet | Bottle of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-dolutegravir-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dolutegravir the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 30 tablets | 4 |
| Strength (first ingredient only, as recorded) | Dolutegravir (50mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dolutegravir-1 -->

## Safety Considerations

**Drug Interactions**: 62 interactions are recorded. Examples include:
- **Major**: aluminium hydroxide, attapulgite, kaolin, magaldrate, iron, and multiple calcium salts (acetate, carbonate, citrate, glubionate, gluconate, lactate, phosphate) and magnesium salts (carbonate, chloride, citrate). These are mostly polyvalent cation products that can bind dolutegravir and reduce absorption.
- **Minor**: aprepitant, cimetidine, clarithromycin, clotrimazole, dexamethasone.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only evidence for feline AIDS is a single veterinary study of a combination regimen, which cannot isolate dolutegravir's effect. The high TxGNN score is a prediction only, and FIV is not a human indication.

**To proceed, the following is needed:**
- Dolutegravir-specific efficacy data in FIV-infected animals
- Mechanism of action data
- Package insert warnings and contraindications from the Indian regulatory source
- A decision on whether the goal is veterinary development or use as a research model, since neither is a human therapeutic pathway

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tivicay (dolutegravir sodium) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=63df5af3-b8ac-4e76-9830-2dbb340af922) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

