---
layout: default
title: Fenofibrate
parent: Model Prediction Only (L5)
nav_order: 344
evidence_level: L5
indication_count: 1
monitor_inn: "Fenofibrate"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-24
description: "Fenofibrate: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). Approved use: Hypertriglyceridemia and related hyperlipidaemias"
---

# Fenofibrate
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

## Fenofibrate: From Hypertriglyceridemia to Cholesterol-Ester Transfer Protein Deficiency
{: .text-alpha }

## One-Sentence Summary

Fenofibrate is a lipid-lowering drug whose recorded uses in the knowledge graph centre on hypertriglyceridemia and other hyperlipidaemias.
The TxGNN model predicts it may be effective for **cholesterol-ester transfer protein (CETP) deficiency**, but there are **0 clinical trials** and only **3 publications** (all preclinical or mechanistic, none directly studying this disease), so the evidence is model-driven.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertriglyceridemia and related hyperlipidaemias (relations recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fenofibrate: "The active moiety of Antara is fenofibric acid. The pharmacological effects of fenofibric acid in both animals and humans have been studied through oral administration of fenofibrate. The lipid-modifying effects of fenofibric acid seen in clinical practice have been explained in vivo in transgenic mice and in vitro in human hepatocyte cultures by the activation of PPAR alpha receptor." ([DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce), label version 2025-10-01; accessed 2026-11-19.) Based on known information, fenofibrate is a PPAR-alpha agonist that lowers triglycerides and raises HDL cholesterol, partly by increasing expression of apolipoprotein A-I/A-II and phospholipid transfer protein (PLTP).

CETP deficiency is a condition of markedly elevated HDL cholesterol with impaired cholesteryl ester transfer. The link to fenofibrate is indirect: PPAR-alpha agonism acts on the same lipoprotein remodelling pathway (for example, HDL enlargement through PLTP induction in mice). Preclinical work combining CETP inhibition with PPAR-alpha agonism shows additive HDL-raising effects.

However, CETP deficiency is already a high-HDL state, so raising HDL further is not an evident therapeutic goal, and the clinical rationale for treating it with fenofibrate is unclear. The high score most likely reflects network proximity of lipid-metabolism genes (PPARA, CETP, PLTP) rather than a defined therapeutic need.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20332533](https://pubmed.ncbi.nlm.nih.gov/20332533/) | 2010 | Preclinical | J Cardiovasc Pharmacol Ther | In human ApoB100/CETP transgenic mice, CETP inhibition (torcetrapib) and PPAR-alpha agonism (fenofibrate) raised HDL cholesterol and lowered LDL cholesterol |
| [11342537](https://pubmed.ncbi.nlm.nih.gov/11342537/) | 2001 | Mechanistic | J Biol Chem | Fenofibrate induced the PLTP gene, accounting for HDL enlargement in treated mice |
| [30271349](https://pubmed.ncbi.nlm.nih.gov/30271349/) | 2018 | Mechanistic/cohort-type | Front Physiol | Plasma HDL did not correlate with fecal cholesterol or cholesterol efflux capacity, suggesting HDL function matters more than HDL level |

Currently no clinical trials are registered for this prediction.

<!-- review:begin in-lt-20261225-fenofibrate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Fenofibrate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00261352](https://clinicaltrials.gov/study/NCT00261352) | GALLANT 14 Tesaglitazar vs. Metformin and Fenofibrate | Phase 3 | Terminated | 1000 | Research Site | 2005-03 – 2006-12 |
| [NCT00362323](https://clinicaltrials.gov/study/NCT00362323) | Fenofibrate and Metformin Fixed Combination vs Metformin - FAME METFO | Phase 3 | Completed | 482 | C LF23-0121 06 01 Site 501 · C LF23-0121 06 01 Site 504 · C LF23-0121 06 01 Site 516 and 13 more | 2006-10 – 2009-03 |
| [NCT01539616](https://clinicaltrials.gov/study/NCT01539616) | A Clinical Trial to Evaluate the Safety and Efficacy of ZYH7 Compared to Fenofibrate in Patients With Dyslipidemia | Phase 2 | Completed | 109 | Vijayratna Diabetes Diagnosis & Treatment Centre, Upper Ground Floor, Sumeru Centre, Nr Parimal Underbridge, Paldi · Devi Hospital,Ground floor, Naranpura · Private clinic, 4, Stadium House, Ground Floor, Navrangpura and 15 more | 2011-11 – 2012-08 |
| [NCT00775827](https://clinicaltrials.gov/study/NCT00775827) | Bioequivalency Study of Fenofibrate 160mg Tablets Under Fasting Conditions | N/A | Completed | 40 | Ranbaxy Research Laboratories | 2002-11 – 2002-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-fenofibrate-1 -->

## India Market Information

At least 20 licences were found (the list may be partial). The Quick Overview and the product table under India Market Information show the current number and status of the product records. None of the records include approved-indication text, and the product names suggest they are mostly fixed-dose combinations with a statin, so they should not be taken as describing fenofibrate alone.

<!-- review:begin in-lic-20261201p-fenofibrate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 listed are valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-fenofibrate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 85904 | Finabate 145mg Tablet | Strip of 10 tablets | Valid |
| 97159 | Glyvas F Tablet | Strip of 10 tablets | Valid |
| 104604 | Hivast F 145mg/10mg Tablet | Strip of 10 tablets | Valid |
| 120868 | Lipicard 160 Tablet | Strip of 10 tablets | Valid |
| 126831 | Lipitrack F 160mg/5mg Tablet | Strip of 10 tablets | Valid |
| 152827 | Normalip F 5 Tablet | Strip of 10 tablets | Valid |
| 184300 | Rosuvas F 20 Tablet | Strip of 10 tablets | Valid |
| 185695 | Rosovas F 160mg/10mg Tablet | Strip of 10 tablets | Valid |
| 186566 | Rolipitin F Forte 160mg/20mg Tablet | Strip of 10 tablets | Valid |
| 187501 | Rolistat F 67 mg/5 mg Tablet | Strip of 10 tablets | Valid |
| 187649 | Rexovas F 10 Tablet | Strip of 10 tablets | Valid |
| 190620 | Rosucus F 145mg/10mg Tablet | Strip of 15 tablets | Valid |
| 190696 | Rosudoc F 160mg/10mg Tablet | Strip of 10 tablets | Valid |
| 195008 | Rosudin F 160mg/10mg Tablet | Strip of 10 tablets | Valid |
| 195770 | Rotovas FB 160mg/10mg Tablet | Strip of 10 tablets | Valid |
| 196228 | Rosutab F 145mg/10mg Tablet | Strip of 10 tablets | Valid |
| 198615 | Rosuyug F 145mg/10mg Tablet | Strip of 10 tablets | Valid |
| 228618 | Thunor F 75mg/10mg Tablet | Strip of 10 tablets | Valid |
| 233997 | Valros-F Tablet | Strip of 10 tablets | Valid |
| 241980 | Wassross F 145mg/10mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-fenofibrate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fenofibrate the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 19 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Strength (first ingredient only, as recorded) | Fenofibrate (160mg) | 11 |
| Strength (first ingredient only, as recorded) | Fenofibrate (145mg) | 7 |
| Strength (first ingredient only, as recorded) | Fenofibrate (75mg) | 1 |
| Strength (first ingredient only, as recorded) | Fenofibrate (67mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fenofibrate-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** contraindication links include liver failure and liver disease, pancreatitis, gallbladder disease and cholelithiasis, thrombocytopenia, myopathy and rhabdomyolysis, impaired renal function, anaemia, and leukopenia and neutropenia (including several congenital neutropenia syndromes).
- **Drug Interactions:** 199 interactions were recorded. The listed ones are all moderate, and include sulfonylureas (acetohexamide, chlorpropamide, glimepiride, glipizide, glyburide), many insulin products, chenodeoxycholic acid, and esomeprazole.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies fenofibrate in CETP deficiency; the three cited papers are preclinical or mechanistic. The high TxGNN score appears to reflect gene-network proximity, and since the condition already involves high HDL, a therapeutic need is not apparent.

**To proceed, the following is needed:**
- A clear clinical rationale showing a treatment goal in CETP deficiency
- Mechanism of action data for fenofibrate
- Package insert warnings and contraindications from the India licence holders
- Clinical or human data directly in CETP-deficient patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Antara (fenofibrate) prescribing information, Lupin Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=24790a18-0291-4b88-a724-acac43b616ce) |
| 2026-12-01 | "All 20 listed are valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

