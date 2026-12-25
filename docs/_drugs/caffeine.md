---
layout: default
title: Caffeine
parent: Model Prediction Only (L5)
nav_order: 130
evidence_level: L5
indication_count: 8
monitor_inn: "Caffeine"
predicted_indications: ["nasal cavity disease", "thrombotic disease", "papillary conjunctivitis", "neuralgia", "glossodynia", "coccygodynia", "trigeminal autonomic cephalalgia", "vein disease"]
last_modified_at: 2026-11-24
description: "Caffeine: predicted new indication nasal cavity disease (evidence level L5). In India: at least 20 listed products"
---

# Caffeine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Caffeine: adenosine receptor antagonist and phosphodiesterase inhibitor → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Caffeine is a methylxanthine stimulant that blocks adenosine receptors and inhibits phosphodiesterase, and it is marketed in India in oral tablet products.
The TxGNN model predicts it may be relevant for **nasal cavity disease**, but the data compiled for this report contain **no clinical trials** and only **3 publications**, none of which studies a nasal disease directly.
This is a computational prediction with very limited supporting evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Caffeine antagonizes adenosine receptors and inhibits phosphodiesterase. This description comes from general pharmacology and from the rationale compiled for this prediction. According to the Mechanism of Action section of the US FDA-approved prescribing information for caffeine: "Caffeine is structurally related to other methylxanthines, theophylline, and theobromine. It is a bronchial smooth muscle relaxant, a CNS stimulant, a cardiac muscle stimulant, and a diuretic. Although the mechanism of action of caffeine in apnea of prematurity is not known, several mechanisms have been hypothesized." ([DailyMed: caffeine citrate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f38c395-0093-4afd-89ec-f96e5dc0934a), label version 2026-07-29; accessed 2026-11-19.)

One review describes bitter taste receptors in human airway tissue, including the nasal cavity, where they may modulate innate defense. This gives caffeine a plausible, though indirect, mechanistic link to nasal tissue.

The link remains speculative. The only nasal-specific paper concerns an intranasal caffeine gel designed to improve cognition after sleep deprivation. That is a drug-delivery study in a non-disease setting, not a treatment study for a nasal disease. Because no study directly addresses a nasal cavity disease, the evidence level is L5 (model prediction only).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26272040](https://pubmed.ncbi.nlm.nih.gov/26272040/) | 2015 | Review | Pharmacology & Therapeutics | Bitter taste receptors are found in airway tissues including the nasal cavity and may contribute to airway defense |
| [35579146](https://pubmed.ncbi.nlm.nih.gov/35579146/) | 2022 | Preclinical/formulation study | Current Drug Delivery | Thermo-sensitive intranasal caffeine gel developed to enhance cognition after sleep deprivation; not a nasal disease study |
| [9751618](https://pubmed.ncbi.nlm.nih.gov/9751618/) | 1998 | Animal study | Cancer Research | Black tea and caffeine reduced NNK-induced lung tumours in rats; not relevant to nasal disease |

---

<!-- review:begin in-lt-20261225-caffeine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Caffeine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06855108](https://clinicaltrials.gov/study/NCT06855108) | Caffeine for Hypoxic Ischemic Encephalopathy | Phase 3 | Recruiting | 830 | KLE University's J N Medical College · Lata Medical Research Foundation | 2026-04-08 – 2030-07 |
| [NCT06560008](https://clinicaltrials.gov/study/NCT06560008) | A Study to Evaluate the Effect of EnXtra® and EnXtra® + Caffeine on Mental Alertness and Fatigue in Healthy Individuals | N/A | Completed | 128 | New Manak Healcare Hospital · Gurukrupa Hospital · Kalpana Hospital | 2024-10-10 – 2025-03-21 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-caffeine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 8901 | Albicold Tablet | Strip of 10 tablets | Valid |
| 41224 | Colep Tablet | Strip of 10 tablets | Valid |
| 41633 | Cold XL Plus Tablet | Strip of 10 tablets | Valid |
| 110307 | Icego Tablet | Strip of 10 tablets | Valid |
| 119007 | Kabiflu Tablet | Strip of 10 tablets | Valid |
| 125246 | Limosan Cold Tablet | Strip of 10 tablets | Valid |
| 144331 | Makzine P Tablet | Strip of 10 tablets | Valid |
| 150830 | NT Grain Tablet | Strip of 10 tablets | Valid |
| 151848 | Nimsin Cold Tablet | Strip of 10 tablets | Valid |
| 152582 | Nochu Tablet | Strip of 10 tablets | Valid |
| 155243 | Nazofed Tablet | Strip of 10 tablets | Valid |
| 155695 | Nuks Cold Tablet | Strip of 10 tablets | Valid |
| 157295 | Nazodox Tablet | Strip of 10 tablets | Valid |
| 157609 | Nazorick Plus Tablet | Strip of 10 tablets | Valid |
| 189015 | Relax Cold Tablet | Strip of 10 tablets | Valid |
| 192636 | Rinocet AC Tablet | Strip of 10 tablets | Valid |
| 202438 | Signcold Tablet | Strip of 10 tablets | Valid |
| 206201 | Swakam Cold Plus Tablet | Strip of 10 tablets | Valid |
| 209998 | Snokey Cold Plus Tablet | Strip of 10 tablets | Valid |
| 235665 | Vinoryl Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

At least 20 valid registrations are on record, and this list may be partial.

---

<!-- review:begin in-lf-20261225-caffeine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Caffeine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Caffeine (30mg) | 11 |
| Strength (first ingredient only, as recorded) | Caffeine (25mg) | 6 |
| Strength (first ingredient only, as recorded) | Caffeine (100mg) | 1 |
| Strength (first ingredient only, as recorded) | Caffeine (NA) | 1 |
| Strength (first ingredient only, as recorded) | Caffeine (15mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-caffeine-1 -->

## Safety Considerations

- **Drug Interactions**: 75 interactions were found in total. Notable examples:
  - **Major**: cocaine (nasal) and cocaine (topical)
  - **Moderate**: alosetron, obeticholic acid, adenosine, anagrelide, bendamustine, capmatinib, ciprofloxacin, cycloserine, dipyridamole, duloxetine

Package insert warnings and contraindications were not available. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high (0.9991), but there are no clinical trials and no published study of caffeine in a nasal disease. The available literature is a general review, a formulation study for a different purpose, and an unrelated animal study. Evidence is therefore limited to the model prediction.

**To proceed, the following is needed:**
- Clarification of which specific nasal disease is meant by "nasal cavity disease"
- Preclinical or clinical studies of caffeine in that specific condition
- Detailed mechanism of action data
- Package insert warnings and contraindications for a full safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the compiled data, so this description comes from general pharmacology and from the rationale compiled for this prediction" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: caffeine citrate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f38c395-0093-4afd-89ec-f96e5dc0934a) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

