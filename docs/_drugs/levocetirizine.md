---
layout: default
title: Levocetirizine
parent: Model Prediction Only (L5)
nav_order: 485
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Levocetirizine: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Allergic rhinitis, vasomotor rhinitis, idiopathic urticaria"
monitor_inn: "Levocetirizine"
predicted_indications: ["rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome"]
---

# Levocetirizine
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

## Levocetirizine: From Allergic Rhinitis to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Levocetirizine is an H1 antihistamine originally used to treat allergic rhinitis, vasomotor rhinitis and idiopathic urticaria.
The TxGNN model predicts it may be effective for **Rheumatoid Arthritis**, but **no clinical trials and no publications** currently support this direction. It is a computational prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis, vasomotor rhinitis, idiopathic urticaria |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for levocetirizine: "Levocetirizine, the active enantiomer of cetirizine, is an antihistamine; its principal effects are mediated via selective inhibition of H 1 receptors. The antihistaminic activity of levocetirizine has been documented in a variety of animal and human models." ([DailyMed: Xyzal (levocetirizine dihydrochloride) prescribing information, Chattem, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1673f7ff-0c7c-4403-86cf-c05eb1475222), label version 2025-07-22; accessed 2026-11-19.) Based on known information, levocetirizine is a selective histamine H1 receptor antagonist. Its efficacy in allergic rhinitis and urticaria is established, and it may mechanistically be applicable to rheumatoid arthritis.

A possible, unvalidated link is that histamine signalling may contribute to synovial inflammation, mast cell activity and vascular permeability in rheumatoid arthritis. This link cannot be verified from the data compiled for this report. Any anti-inflammatory effect would likely be modest compared with established disease-modifying therapies.

The score is high (0.9973, rank 5273), but it reflects a model prediction rather than observed clinical benefit.

Two other predictions, colobomatous microphthalmia-rhizomelic dysplasia syndrome (0.9959) and brachydactyly-syndactyly syndrome (0.9952), have no identifiable mechanistic link. They are developmental or genetic disorders that H1 receptor blockade is not expected to correct. Their high scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Both are also L5 with a Hold recommendation.

<!-- review:begin in-lt-20261225-levocetirizine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Levocetirizine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01506063](https://clinicaltrials.gov/study/NCT01506063) | Bioequivalence Study of Levocetirizine DiHCl Tablets 5mg of Dr. Reddy's Under Fed Conditions | Phase 1 | Completed | 31 | Vimta Labs Ltd., | 2008-01 – 2008-01 |
| [NCT01506076](https://clinicaltrials.gov/study/NCT01506076) | Bioequivalence Study of Levocetirizine DiHCl Tablets 5mg of Dr. Reddy's Under Fasting Conditions | Phase 1 | Completed | 29 | Vimta Labs Ltd., | 2007-12 – 2008-01 |
| [NCT01557439](https://clinicaltrials.gov/study/NCT01557439) | Bioequivalence Study of Levocetirizine Dihydrochloride Tablets 5 mg Under Fasting Condition | Phase 1 | Completed | 28 | Accutest Research Lab (I) Pvt. Ltd. | 2012-02 – 2012-03 |
| [NCT01567501](https://clinicaltrials.gov/study/NCT01567501) | Bioequivalence Study of Levocetirizine Dihydrochloride Tablets 5 mg Under Fed Condition | Phase 1 | Completed | 28 | Accutest Research Lab (I) Pvt. Ltd. | 2012-02 – 2012-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-levocetirizine-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for any of them.

<!-- review:begin in-lic-20261124-levocetirizine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The 20 registrations are all valid single-ingredient licences, with no cancellations." Removed: it described the products as single-ingredient (or as having no combination products), which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124-levocetirizine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 79762 | Erozine M 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 85631 | Fencet-M Tablet | Strip of 10 tablets | Valid |
| 98943 | Gryset-M Tablet | Strip of 10 tablets | Valid |
| 122840 | Lev M 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 123907 | Lah 10mg Tablet | Strip of 10 tablets | Valid |
| 129038 | Levuxia 5mg Tablet | Strip of 10 tablets | Valid |
| 131052 | Lycit A 5mg/50mg Tablet | Strip of 10 tablets | Valid |
| 131332 | Levrow 5 Tablet | Strip of 10 tablets | Valid |
| 131557 | Lowip-M KID 2.5mg/4mg Tablet | Strip of 10 tablets | Valid |
| 136087 | Montlife Tablet | Strip of 10 tablets | Valid |
| 138754 | Mokust L 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 148719 | Monolens-LC Oral Suspension | Bottle of 60 ml Oral Suspension | Valid |
| 160270 | Neohist M 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 164350 | Ocelv-M Tablet | Strip of 10 tablets | Valid |
| 165939 | Oviday 5mg Tablet | Strip of 10 tablets | Valid |
| 218358 | Topal M 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 222946 | Telamon LC 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 232383 | Ucetri 5mg Tablet | Strip of 10 tablets | Valid |
| 247737 | Zycet M 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 250436 | Zirlon L 5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral (tablets and one oral suspension).

<!-- review:begin in-lf-20261225-levocetirizine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Levocetirizine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 19 |
| Pack and dosage form | bottle of 60 ml Oral Suspension | 1 |
| Strength (first ingredient only, as recorded) | Levocetirizine (5mg) | 17 |
| Strength (first ingredient only, as recorded) | Levocetirizine (2.5mg) | 2 |
| Strength (first ingredient only, as recorded) | Levocetirizine (10mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-levocetirizine-1 -->

## Safety Considerations

- **Disease associations (knowledge graph, not label text)**: Contraindication links were found for kidney disease, chronic kidney disease, chronic renal failure syndrome, end-stage renal failure and pyoureter. Renal function should be considered carefully.
- **Drug Interactions**: 241 interactions were recorded. The 20 listed are mostly Moderate, with one Minor (hyaluronidase). Main ones:
  - Central nervous system depressants and opioids: morphine, fentanyl, dihydrocodeine, opium, loperamide, difenoxin, diphenoxylate
  - Cannabinoids: dronabinol, nabilone
  - Other sedating antihistamines: promethazine, chlorpheniramine
  - Other: ethanol, bupropion, metoclopramide, sibutramine, histamine, radioactive iodide (I-123, I-131)

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high TxGNN score. There are no clinical trials or publications, and no mechanism data. The proposed histamine link to rheumatoid arthritis is unverified, and any effect would likely be modest compared with established therapies.

**To proceed, the following is needed:**
- Mechanism of action data and a validated mechanistic link between H1 blockade and rheumatoid arthritis
- Preclinical or early clinical evidence in rheumatoid arthritis
- Package insert warnings and contraindications for the India-marketed products (currently missing and blocking safety screening)
- Approved indication text for the India registrations
- Renal safety assessment, given the kidney-related associations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xyzal (levocetirizine dihydrochloride) prescribing information, Chattem, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1673f7ff-0c7c-4403-86cf-c05eb1475222) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

