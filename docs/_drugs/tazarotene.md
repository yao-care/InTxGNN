---
layout: default
title: Tazarotene
parent: Model Prediction Only (L5)
nav_order: 808
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Tazarotene"
predicted_indications: ["seborrheic dermatitis", "seborrheic keratosis", "vulvar inverted follicular keratosis"]
description: "Tazarotene: predicted new indication Seborrheic dermatitis (evidence level L5). In India: 12 listed products (12 not discontinued)"
---

# Tazarotene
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

## Tazarotene: Seborrheic dermatitis
{: .text-alpha }

## One-Sentence Summary

Tazarotene is a topical retinoid originally used to treat psoriasis, parapsoriasis and acne.
The TxGNN model predicts it may be effective for **Seborrheic Dermatitis**,
but **no clinical trials or publications** currently support this specific prediction, so it rests on computational prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Seborrheic dermatitis |
| TxGNN Prediction Score | 0.9979 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (12 of 12) – CDSCO approval status is not included in this data |
| Number of Listed Products | 12 (valid: 12) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tazarotene: "Tazarotene is a retinoid prodrug which is converted to its active form, the carboxylic acid of tazarotene, by deesterification. Tazarotenic acid binds to all three members of the retinoic acid receptor (RAR) family: RARα, RARβ, and RARγ, but shows relative selectivity for RARβ, and RARγ and may modify gene expression." ([DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057), label version 2026-11-04; accessed 2026-11-19.) Based on known information, tazarotene is a topical retinoid (a RAR-beta/gamma agonist), its use in psoriasis and acne is established, and mechanistically it may be applicable to seborrheic dermatitis. This link is inferred from general knowledge of the drug class and is not confirmed by the data compiled for this report.

Retinoids normalise keratinocyte differentiation and reduce hyperproliferation. These processes overlap with the skin pathology of psoriasis and acne, and could plausibly extend to seborrheic dermatitis, which is also an inflammatory, scaling skin condition.

One caution is tolerability. Retinoid-related skin irritation could be a problem on already inflamed seborrheic skin.

Two other predictions were also generated, and both are weaker than the lead one:
- **Seborrheic keratosis** (score 0.9951, evidence level L4): two publications exist, a 2023 systematic review of topical treatments and a 2004 comparative study of cryosurgery against topical calcipotriene, tazarotene and imiquimod. Only titles and brief abstracts were available, so whether tazarotene showed efficacy is unclear. It is best treated as a research question.
- **Vulvar inverted follicular keratosis** (score 0.9938, evidence level L5): no evidence. It is a rare benign lesion usually treated by excision, and the vulvar site raises mucosal irritation concerns.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for seborrheic dermatitis.

For reference, the literature found for the second-ranked prediction (seborrheic keratosis) is listed below:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36215682](https://pubmed.ncbi.nlm.nih.gov/36215682/) | 2023 | Systematic review | J Dermatol Treat | Reviewed 26 reports on the efficacy and safety of topical treatments for seborrheic keratoses; the available summary does not state tazarotene-specific results |
| [15090020](https://pubmed.ncbi.nlm.nih.gov/15090020/) | 2004 | Cohort | Int J Dermatol | Compared standard cryosurgery with topical calcipotriene, tazarotene and imiquimod for seborrheic keratoses; outcome not stated in the available summary |

<!-- review:begin in-lt-20261225-tazarotene-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tazarotene is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02721173](https://clinicaltrials.gov/study/NCT02721173) | Tazarotene Plus Clindamycin vs. Adapalene Plus Clindamycin in the Treatment of Facial Acne Vulgaris | Phase 4 | Completed | 60 | AIIMS, Bhubaneswar | 2016-04 – 2017-01 |
| [NCT03170596](https://clinicaltrials.gov/study/NCT03170596) | Comparison Between Microneedling Daycare Procedure and Tazarotene 0.1% Gel Local Application in Acne Scarring | N/A | Completed | 36 | Dermatology OPD, New OPD Building, Level 5C, Postgraduate Institute of Medical Education and Research | 2017-06-02 – 2018-03-29 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tazarotene-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 12212 | A Ret TZ Gel | Tube of 15 gm Gel | Valid |
| 123853 | La Tez 0.1% Cream | Tube of 15 gm Cream | Valid |
| 125163 | La Tez 0.05% Gel | Tube of 15 gm Gel | Valid |
| 134406 | Momate T Cream | Tube of 15 gm Cream | Valid |
| 215085 | Tazret Gel | Tube of 20 gm Gel | Valid |
| 215396 | Tazret Forte Cream | Tube of 20 gm Cream | Valid |
| 217368 | Texara Gel | Tube of 15 gm Gel | Valid |
| 217875 | Texara Forte Cream | Tube of 15 gm Cream | Valid |
| 220266 | Tazotop Forte Cream | Tube of 15 gm Cream | Valid |
| 222490 | Tazotop Cream | Tube of 15 gm Cream | Valid |
| 249219 | Zorotene Forte Gel | Tube of 15 gm Gel | Valid |
| 250582 | Zorotene 0.05% Cream | Tube of 15 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, tazarotene is recorded as topical creams and gels. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-tazarotene-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 12 valid single-ingredient registrations in total, all topical creams or gels." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-tazarotene-1 -->

<!-- review:begin in-lf-20261225-tazarotene-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tazarotene the data hold 12 product entries; entries not marked as discontinued: 12; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 15 gm Cream | 6 |
| Pack and dosage form | tube of 15 gm Gel | 4 |
| Pack and dosage form | tube of 20 gm Cream | 1 |
| Pack and dosage form | tube of 20 gm Gel | 1 |
| Strength (first ingredient only, as recorded) | Tazarotene (0.1% w/w) | 7 |
| Strength (first ingredient only, as recorded) | Tazarotene (0.05% w/w) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 12 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tazarotene-1 -->

## Safety Considerations

- **Knowledge-graph contraindications** (not taken from label text): photoparoxysmal response, photosensitivity disease, sunburn.
- **Drug Interactions**: 25 interactions were recorded, all with an unknown severity level. Examples include doxycycline, minocycline, tretinoin, adapalene, clobetasol, tacrolimus, diclofenac, citalopram and duloxetine. The combination with other retinoids (tretinoin, adapalene) and with tetracyclines deserves particular attention.

Please also refer to the package insert for full safety information, as warnings and contraindications from the label were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score for seborrheic dermatitis is very high, but there are no clinical trials or publications behind it (L5, model prediction only). Mechanistic plausibility is inferred from the drug class, and irritation on inflamed skin is a real tolerability concern.

**To proceed, the following is needed:**
- Mechanism of action data from DrugBank to support the mechanistic link
- Package insert warnings and contraindications from the India registrations
- A targeted literature search for tazarotene in seborrheic dermatitis, and a review of the full text of the 2023 and 2004 seborrheic keratosis papers to check whether tazarotene was effective
- Confirmation of the approved indications on the India registrations
- Early-phase tolerability and dose-finding data on seborrheic skin, given the irritation risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057) |
| 2026-12-25 | Registration facts for India (counted over 12 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

