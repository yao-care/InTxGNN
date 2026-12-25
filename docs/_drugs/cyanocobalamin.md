---
layout: default
title: Cyanocobalamin
parent: Model Prediction Only (L5)
nav_order: 214
evidence_level: L5
indication_count: 1
monitor_inn: "Cyanocobalamin"
predicted_indications: ["biotin metabolic disease"]
last_modified_at: 2026-11-24
description: "Cyanocobalamin: predicted new indication biotin metabolic disease (evidence level L5). In India: 8 listed products (8 not discontinued)"
---

# Cyanocobalamin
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

## Cyanocobalamin: vitamin B12 (cobalamin) → biotin metabolic disease
{: .text-alpha }

## One-Sentence Summary

Cyanocobalamin is a synthetic form of vitamin B12, a cobalamin cofactor used to correct B12-related deficiency states.
The TxGNN model predicts it may be relevant to **biotin metabolic disease**, but the evidence is thin: **0 clinical trials** and **1 publication** (a general review on vitamin production, not a study of this disease).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | biotin metabolic disease |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cyanocobalamin: "CLINICAL PHAMRACOLOGY Vitamin B12 is essential to growth, cell reproduction, hematopoiesis, and nucleoprotein and myelin synthesis." ([DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d), label version 2025-12-08; accessed 2026-11-19.) Cyanocobalamin is known to act as a cofactor for two enzymes: methionine synthase and methylmalonyl-CoA mutase.

Biotin metabolic diseases (for example biotinidase deficiency or holocarboxylase synthetase deficiency) involve defects in biotin recycling or in biotin-dependent carboxylases. The only link to cyanocobalamin is a loose shared pathway context: propionyl-CoA carboxylase depends on biotin, while methylmalonyl-CoA mutase depends on cobalamin, and both sit on the propionyl-CoA/methylmalonate route.

This overlap is the more likely source of the high model score than any therapeutic benefit. The score of 0.9960 reflects a model-based prediction only, and no data compiled here supports a direct treatment effect. The prediction should be treated as a hypothesis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1368195](https://pubmed.ncbi.nlm.nih.gov/1368195/) | 1992 | Review | Journal of Chemical Technology and Biotechnology | Overview of biotechnological production of vitamins and coenzymes; does not study biotin metabolic disease or treatment with cyanocobalamin |

<!-- review:begin in-lt-20261225-cyanocobalamin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Cyanocobalamin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01490944](https://clinicaltrials.gov/study/NCT01490944) | Impact of Vitamin B12 Supplementation With Iron and Folic Acid on Adolescent Girls | Phase 2 | Unknown | 360 | Kirti Nagar Slums | 2012-01 – 2013-01 |
| [NCT00606502](https://clinicaltrials.gov/study/NCT00606502) | Study of Pralatrexate vs. Erlotinib for Non-Small Cell Lung Cancer After at Least 1 Prior Platinum-based Treatment | Phase 2 | Completed | 201 | MNJ Radium Hospital and Radium Institute of Oncology and Regional Cancer Centre · Indo American Cancer Institute and Research Center · Kidwai Memorial Institute of Oncology and 5 more | 2008-01 – 2010-06-24 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-cyanocobalamin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26103 | Bvigor Sublingual tablet Cherry | Strip of 10 Sublingual tablet | Valid |
| 26111 | B-VIT 12 Injection | Vial of 30 ml Injection | Valid |
| 94517 | Genoplex-L Syrup | Bottle of 60 ml Syrup | Valid |
| 94709 | Genoplex-L Syrup Sugar Free | Bottle of 200 ml Syrup | Valid |
| 136269 | Macrabin 1000mcg Injection | Vial of 5 ml Injection | Valid |
| 173652 | Polybion Injection 2ml | Ampoule of 5 injections | Valid |
| 224998 | Titoebion Injection | Vial of 2 ml Injection | Valid |
| 233952 | VIB 12 1000mcg Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-cyanocobalamin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 8 licences are single-ingredient products and currently valid; the table lists the first five." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-cyanocobalamin-1 -->

<!-- review:begin in-lf-20261225-cyanocobalamin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cyanocobalamin the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | ampoule of 5 injections | 1 |
| Pack and dosage form | bottle of 60 ml Syrup | 1 |
| Pack and dosage form | strip of 10 Sublingual tablet | 1 |
| Pack and dosage form | vial of 1 ml Injection | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Pack and dosage form | vial of 30 ml Injection | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | bottle of 200 ml Syrup | 1 |
| Strength (first ingredient only, as recorded) | Cyanocobalamin (8mcg) | 2 |
| Strength (first ingredient only, as recorded) | Cyanocobalamin (3mcg) | 2 |
| Strength (first ingredient only, as recorded) | Cyanocobalamin (1000mcg) | 2 |
| Strength (first ingredient only, as recorded) | Vitamin B12 (1500mcg) | 1 |
| Strength (first ingredient only, as recorded) | Cyanocobalamin (500mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cyanocobalamin-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

The drug-interaction screening returned 313 records. The ones listed are mostly minor, including acid-suppressing drugs (famotidine, ranitidine, cimetidine, omeprazole, pantoprazole, esomeprazole, lansoprazole, rabeprazole) and potassium chloride. Several others have an unrated level, including metformin, glimepiride, acarbose, rosiglitazone, doxycycline, mesalazine, morphine and sucralfate.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. No clinical trial or publication directly studies cyanocobalamin in biotin metabolic disease, and the mechanistic link is indirect, so the evidence level is L5.

**To proceed, the following is needed:**
- Mechanism-of-action data for cyanocobalamin, to test the proposed pathway link
- Preclinical or clinical studies directly addressing biotin metabolic disease
- Package insert warnings and contraindications from the licence holders
- Review of the large set of recorded drug interactions for relevance to the intended population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient products and" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: cyanocobalamin prescribing information, SOLA Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e559c6c8-2973-77fb-e053-2995a90af43d) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

