---
layout: default
title: Finasteride
parent: Model Prediction Only (L5)
nav_order: 354
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Finasteride"
predicted_indications: ["Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "familial isolated trichomegaly"]
description: "Finasteride: predicted new indication Ambras type hypertrichosis universalis congenita (evidence level L5). In India: at least 20 listed products"
---

# Finasteride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Finasteride: Ambras type hypertrichosis universalis congenita
{: .text-alpha }

## One-Sentence Summary

Finasteride is a 5-alpha-reductase inhibitor originally used to treat benign prostatic hyperplasia (BPH).
The TxGNN model predicts it may be effective for **hypertrichosis**, but there are currently **0 registered clinical trials** and only **4 publications**, all of which are narrative reviews or a methods paper rather than direct efficacy evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Ambras type hypertrichosis universalis congenita |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

*Note: The top-ranked prediction by TxGNN score is Ambras type hypertrichosis universalis congenita (0.9999), but it has no trials or literature (L5). Hypertrichosis is presented here because it is the highest-ranked prediction with any supporting literature.*

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for finasteride: "The development and enlargement of the prostate gland is dependent on the potent androgen, 5α-dihydrotestosterone (DHT). Type II 5α-reductase metabolizes testosterone to DHT in the prostate gland, liver and skin. […] Finasteride is a competitive and specific inhibitor of Type II 5α-reductase with which it slowly forms a stable enzyme complex." ([DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b), label version 2026-03-18; accessed 2026-11-19.) Based on general knowledge, finasteride inhibits type II (and III) 5-alpha-reductase, which blocks the conversion of testosterone to dihydrotestosterone (DHT). This is the basis for its use in BPH, and it is also widely used for male pattern hair loss.

The mechanistic fit with hypertrichosis is only partial. Hypertrichosis is, by definition, excess hair growth in non-androgen-dependent areas, whereas finasteride acts on androgen-dependent tissue. Any prediction signal may partly reflect overlap with hirsutism (androgen-dependent excess hair growth), which is a different condition. The relationship between the original and new indication is therefore thematic (hair biology and androgen signalling) rather than directly mechanistic.

Other predictions are even weaker. For Ambras syndrome (a congenital condition linked to TRPS1 regulation), dental/periodontal malformation syndromes, Dandy-Walker-related syndromes, isolated hair shaft abnormalities and familial trichomegaly, no plausible DHT-mediated mechanism was identified. For Dandy-Walker-related syndromes, finasteride's concern for male fetal development also makes use unattractive.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12223963](https://pubmed.ncbi.nlm.nih.gov/12223963/) | 2002 | Review | Annales de dermatologie et de venereologie | Hypertrichosis occurs in non-androgen-dependent areas, unlike hirsutism; adult causes are mostly drug-induced, metabolic, nutritional or paraneoplastic |
| [10330884](https://pubmed.ncbi.nlm.nih.gov/10330884/) | 1999 | Review | Therapeutische Umschau | Overview of new treatments for androgenetic alopecia and hirsutism, including oral therapy for male pattern hair loss |
| [12942187](https://pubmed.ncbi.nlm.nih.gov/12942187/) | 2003 | Review | Der Hautarzt | Finasteride for male pattern hair loss and laser-assisted hair removal for hypertrichosis and hirsutism |
| [12444520](https://pubmed.ncbi.nlm.nih.gov/12444520/) | 2002 | Methods/Instrument | Der Hautarzt | TrichoScan digital hair analysis tool for measuring hair density, diameter and growth |

None of these publications directly demonstrates finasteride efficacy in hypertrichosis.

<!-- review:begin in-lt-20261225-finasteride-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Finasteride is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01643629](https://clinicaltrials.gov/study/NCT01643629) | A Study to Determine the Safety and Efficacy of Autologous Human Platelet Lysate for Treatment of Androgenetic Alopecia | Phase 1/2 | Unknown | 20 | Kasiak Research Pvt Ltd | 2012-01 – 2012-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-finasteride-1 -->

## India Market Information

The recorded finasteride products are oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available for these registrations.

<!-- review:begin in-lic-20261201p-finasteride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Finasteride has 20 valid single-ingredient registrations in India, all oral tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-finasteride-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 2488 | AGA Tablet | Strip of 10 tablets | Valid |
| 84119 | Finast Tablet | Strip of 30 tablets | Valid |
| 84994 | Finap Tablet | Strip of 10 tablets | Valid |
| 85350 | Finrest 1 Tablet | Strip of 10 tablets | Valid |
| 85730 | Finabald 5mg Tablet | Strip of 10 tablets | Valid |
| 85802 | Finsure 1mg Tablet | Strip of 10 tablets | Valid |
| 86672 | Feelal 1mg Tablet | Strip of 10 tablets | Valid |
| 86849 | Finahist 1mg Tablet | Strip of 10 tablets | Valid |
| 87493 | Fistide 5mg Tablet | Strip of 10 tablets | Valid |
| 87699 | Finstar 1mg Tablet | Strip of 10 tablets | Valid |
| 88910 | Findil 1mg Tablet | Strip of 10 tablets | Valid |
| 95103 | Growvita 1 Tablet | Strip of 10 tablets | Valid |
| 98929 | Gzlfine 1mg Tablet | Strip of 10 tablets | Valid |
| 104221 | Healpecia 1mg Tablet | Strip of 10 tablets | Valid |
| 136647 | Mpb 1 Tablet | Strip of 10 tablets | Valid |
| 175202 | Prohair Tablet | Strip of 10 tablets | Valid |
| 200502 | Science Of Him Finasteride 1mg Tablet | Strip of 10 tablets | Valid |
| 201530 | StayHappi Finasteride 1mg Tablet | Strip of 10 tablets | Valid |
| 218700 | Trifin 1mg Tablet | Strip of 10 tablets | Valid |
| 220698 | Tricofin Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-finasteride-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Finasteride the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 19 |
| Pack and dosage form | strip of 30 tablets | 1 |
| Strength (first ingredient only, as recorded) | Finasteride (1mg) | 17 |
| Strength (first ingredient only, as recorded) | Finasteride (5mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-finasteride-1 -->

## Safety Considerations

- **Contraindications (knowledge-graph based, not label text)**: Liver disease and gallbladder disease.
- **Drug Interactions**: 321 potential interactions were identified, but the severity level is unclassified for all of those retrieved. Examples include calcitriol, doxycycline, clotrimazole, famotidine, acetylsalicylic acid, bupropion, omeprazole, metformin and morphine.
- **Other considerations**: Finasteride raises a teratogenicity concern for male fetal development.

Please refer to the package insert for full warnings, as label text was not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but there are no clinical trials, and the only literature consists of narrative reviews and a methods paper. Hypertrichosis is by definition androgen-independent, so the mechanistic fit is weak. Evidence is indirect (L4 at best, L5 for all other predictions).

**To proceed, the following is needed:**
- Mechanism of action data confirmed from DrugBank
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Direct clinical evidence of finasteride in hypertrichosis, separate from hirsutism, such as case series or controlled studies
- Severity classification for the drug interactions
- Evaluation of whether hirsutism would be a more suitable target indication than hypertrichosis

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Proscar (finasteride) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6f988153-fc74-4ca4-b29a-111f750c4a4b) |
| 2026-12-01 | "Finasteride has 20 valid single-ingredient registrations in India, all oral tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

