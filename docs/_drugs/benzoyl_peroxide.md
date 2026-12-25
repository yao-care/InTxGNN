---
layout: default
title: Benzoyl Peroxide
parent: Model Prediction Only (L5)
nav_order: 100
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Benzoyl Peroxide: predicted new indication Vulvar inverted follicular keratosis (evidence level L5). Approved use: Acne, atopic eczema, contact dermatitis, seborrheic dermatitis…"
monitor_inn: "Benzoyl peroxide"
predicted_indications: ["vulvar inverted follicular keratosis", "2-hydroxyethyl methacrylate sensitization", "acrodermatitis chronica atrophicans", "acne keloid"]
---

# Benzoyl Peroxide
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

## Benzoyl Peroxide: From Acne and Dermatitis to Vulvar Inverted Follicular Keratosis
{: .text-alpha }

## One-Sentence Summary

Benzoyl peroxide is a topical agent originally used for skin conditions such as acne, seborrheic dermatitis, contact dermatitis and atopic eczema.
The TxGNN model predicts it may be effective for **vulvar inverted follicular keratosis**,
but **no clinical trials and no publications** currently support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acne, atopic eczema, contact dermatitis, seborrheic dermatitis, seborrheic keratosis and related skin conditions (the licence records compiled for this report contain no approved indication text) |
| Predicted New Indication | Vulvar inverted follicular keratosis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for benzoyl peroxide: "Benzoyl peroxide is an oxidizing agent with bactericidal and keratolytic effects but the precise mechanism of action in the treatment of rosacea is unknown." ([DailyMed: Epsolay (benzoyl peroxide) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=641981e6-460b-44dd-8146-306c47e5367c), label version 2025-08-11; accessed 2026-11-19.) Based on known information, benzoyl peroxide is a topical agent already used for acne and several inflammatory and keratinocytic skin conditions, including seborrheic keratosis. Mechanistically it may be applicable to vulvar inverted follicular keratosis.

Seborrheic keratosis and inverted follicular keratosis are both benign keratinocytic lesions. Benzoyl peroxide's keratolytic and anti-inflammatory actions could plausibly extend to the new condition. This link is speculative, because no mechanism data, trials or literature support it.

Other predictions for this drug are weaker or raise concerns:
- **2-hydroxyethyl methacrylate sensitization** (score 0.9943): The model may be learning from the contact dermatitis association. Benzoyl peroxide is itself a recognised contact sensitiser and a radical initiator in acrylic and methacrylate polymerisation, so using it here could be counterproductive.
- **Acrodermatitis chronica atrophicans** (score 0.9917): This is a late Borrelia skin infection treated with systemic antibiotics. Topical benzoyl peroxide is unlikely to reach the deep dermal infection.
- **Acne keloid** (score 0.9906): This is the only prediction with any retrieved literature, and that evidence is indirect (see below). It is a plausible research question, since benzoyl peroxide is an established acne treatment.

## Literature Evidence

The only literature retrieved relates to the fourth-ranked prediction (acne keloid), not the lead prediction. It is indirect evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39090034](https://pubmed.ncbi.nlm.nih.gov/39090034/) | 2024 | Review (retrospective chart review) | Dermatology Online Journal | Treatment patterns in 77 Black paediatric patients with acne vulgaris, a population prone to scarring and keloid formation. It does not address acne keloidalis nuchae specifically. |

For the lead prediction (vulvar inverted follicular keratosis), currently no related clinical trials are registered and no related literature is available.

<!-- review:begin in-lt-20261225-benzoyl_peroxide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Benzoyl Peroxide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02005666](https://clinicaltrials.gov/study/NCT02005666) | To Compare the Efficacy and Safety of Clindamycin Phosphate 1.2% / Benzoyl Peroxide 5% Gel of CHL Versus DUAC® Gel | Phase 3 | Completed | 850 | Osmania General Hospital · Gandhi Hospital, · King George Hospital and 21 more | 2013-11 – 2016-09-28 |
| [NCT01501799](https://clinicaltrials.gov/study/NCT01501799) | A Bioequivalence Study With Clinical Endpoints Comparing Adapalene and Benzoyl Peroxide Topical Gel 0.1%/2.5% (Actavis Mid-Atlantic LLC) To Epiduo™ (A… | N/A | Completed | 885 | Raga's Skin Care · MS Clinical Research Pvt. Ltd. · Chamarajpet Skin and Laser Centre and 13 more | 2011-07 – 2011-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-benzoyl_peroxide-1 -->

## India Market Information

The recorded products are topical or wash-off products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. No approved indication text is available for any of them.

<!-- review:begin in-lic-20261124c-benzoyl_peroxide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations, all topical or wash-off products." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-benzoyl_peroxide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 3191 | Acnerus Bpo Cream | Tube of 20 gm Cream | Valid |
| 4582 | Acnox 2.5 Gel | Tube of 20 gm Gel | Valid |
| 25884 | Benxop Face Wash | Tube of 50 gm Face Wash | Valid |
| 27461 | Benzotop 2.5% Gel | Tube of 15 gm Gel | Valid |
| 29004 | Benzovib 2.5% Gel | Tube of 20 gm Gel | Valid |
| 29529 | Bezal AC 5% Gel | Tube of 20 gm Gel | Valid |
| 29725 | Benzoskin Gel | Tube of 30 gm Gel | Valid |
| 30400 | Benzispot 2.5% Gel | Tube of 20 gm Gel | Valid |
| 35307 | Clinroz-BP Gel | Tube of 20 gm Gel | Valid |
| 35810 | Clinroz-BP 2.5% Gel | Tube of 20 gm Gel | Valid |
| 37451 | Clindez Soap | Box of 75 gm Soap | Valid |
| 37520 | Clizo Soap | Packet of 75 gm Soap | Valid |
| 41246 | Cuzoyl 2.5% Gel | Tube of 10 gm Gel | Valid |
| 46660 | Cuzoyl 5% Gel | Tube of 10 gm Gel | Valid |
| 60376 | Duoclin-B Gel | Tube of 15 gm Gel | Valid |
| 123259 | Lyrasol AC 5% Gel | Tube of 20 gm Gel | Valid |
| 168226 | Oxiben 2.5% Gel | Tube of 20 gm Gel | Valid |
| 179578 | Perozil 2.5% Gel | Tube of 20 gm Gel | Valid |
| 191108 | Rosaklen Aqua Gel | Tube of 15 gm Gel | Valid |
| 224659 | Teen AC 5% Gel | Tube of 20 gm Gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-benzoyl_peroxide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Benzoyl Peroxide the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 20 gm Gel | 10 |
| Pack and dosage form | tube of 15 gm Gel | 3 |
| Pack and dosage form | tube of 10 gm Gel | 2 |
| Pack and dosage form | box of 75 gm Soap | 1 |
| Pack and dosage form | packet of 75 gm Soap | 1 |
| Pack and dosage form | tube of 30 gm Gel | 1 |
| Pack and dosage form | tube of 20 gm Cream | 1 |
| Pack and dosage form | tube of 50 gm Face Wash | 1 |
| Strength (first ingredient only, as recorded) | Benzoyl Peroxide (2.5% w/w) | 10 |
| Strength (first ingredient only, as recorded) | Benzoyl Peroxide (5% w/w) | 6 |
| Strength (first ingredient only, as recorded) | Benzoyl Peroxide (NA) | 2 |
| Strength (first ingredient only, as recorded) | Benzoyl Peroxide (1.25%) | 1 |
| Strength (first ingredient only, as recorded) | Benzoyl Peroxide (4% w/w) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-benzoyl_peroxide-1 -->

## Safety Considerations

The knowledge graph links benzoyl peroxide to a number of disease contraindications. These come from graph edges, not from label text, and should be verified against the product label. Conditions most relevant to a topical skin product include:
- **Skin and photosensitivity conditions**: photosensitivity disease, exfoliative dermatitis, dermatitis, skin atrophy
- **Vascular skin conditions**: telangiectasis, capillary disease, hereditary hemorrhagic telangiectasia
- **Viral skin lesions**: common wart, anogenital human papillomavirus infection
- **Other graph-listed conditions**: kidney disease, diabetes mellitus, diabetic ketoacidosis, adrenocortical insufficiency, Addison disease, inflammatory bowel disease (including Crohn disease and ulcerative colitis), Clostridium difficile colitis, peripheral vascular disease

Some of these look systemic and may reflect combination products (for example, with clindamycin) rather than benzoyl peroxide alone. Please also refer to the package insert for key warnings and contraindications, as these were not available for this report.

Benzoyl peroxide is a recognised contact sensitiser. This is especially relevant for application on delicate vulvar skin and for the HEMA sensitisation prediction.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication of vulvar inverted follicular keratosis is supported by a high model score only. There are no clinical trials or publications, the mechanism data is missing, and the package insert safety information has not been obtained. The sensitisation potential is also a concern for use on vulvar skin.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (a blocking gap for safety screening)
- Detailed mechanism of action data
- A literature search targeted at inverted follicular keratosis and benzoyl peroxide, including case reports
- A tolerability and sensitisation assessment for vulvar application
- Dermatology expert review of whether the diagnosis is amenable to topical keratolytic therapy
- Acne keloid (acne keloidalis nuchae) could be explored separately as a research question, since it has indirect supporting literature

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Epsolay (benzoyl peroxide) prescribing information, Mayne Pharma Commercial LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=641981e6-460b-44dd-8146-306c47e5367c) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

