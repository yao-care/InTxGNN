---
layout: default
title: Colchicine
parent: Model Prediction Only (L5)
nav_order: 208
evidence_level: L5
indication_count: 2
monitor_inn: "Colchicine"
predicted_indications: ["Plasmodium falciparum malaria", "dermatofibrosarcoma protuberans"]
last_modified_at: 2026-11-24
description: "Colchicine: predicted new indication Plasmodium falciparum malaria (evidence level L5). In India: 7 listed products (7 not discontinued)"
---

# Colchicine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Colchicine: Microtubule-polymerization inhibitor → Plasmodium falciparum malaria
{: .text-alpha }

## One-Sentence Summary

Colchicine is a microtubule-polymerization inhibitor that is marketed in India as single-ingredient tablets.
The TxGNN model predicts it may be effective for **Plasmodium falciparum malaria**,
but there are currently **no clinical trials** and only **2 indirect publications** (preclinical, neither testing colchicine against malaria), so the evidence is model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Plasmodium falciparum malaria |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not formally available in the data compiled for this report. Colchicine is generally known as a microtubule-polymerization inhibitor. Plasmodium parasites depend on microtubules for cell division and for the structure of their parasite stages, so a mechanistic rationale for antimalarial activity exists.

The two supplied papers are only indirect. One studies how curcumin (not colchicine) disrupts microtubules in *P. falciparum*. The other examines expression of the parasite's *pfmdr1* gene in mammalian cells and its link to chloroquine susceptibility, which is a multidrug-resistance transporter context. Neither shows that colchicine works against malaria in cells, animals or patients.

The high score of 0.9960 is a computational ranking only. Colchicine's narrow therapeutic index and its 127 recorded drug interactions would complicate any use, particularly alongside antimalarials.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23505424](https://pubmed.ncbi.nlm.nih.gov/23505424/) | 2013 | In vitro / preclinical | PloS one | Curcumin (not colchicine) disrupts microtubules in *P. falciparum*; supports microtubules as a parasite target |
| [7511206](https://pubmed.ncbi.nlm.nih.gov/7511206/) | 1994 | In vitro / preclinical | Molecular and cellular biology | Expressing the parasite *pfmdr1* gene in mammalian cells increased chloroquine susceptibility; relates to drug-resistance transporters, not colchicine efficacy |

<!-- review:begin in-lt-20261225-colchicine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Colchicine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Indian Council of Medical Research, Division of Epidemiology and Communicable Diseases | 2020-03-19 – 2038-09-30 |
| [NCT04324463](https://clinicaltrials.gov/study/NCT04324463) | Anti-Coronavirus Therapies to Prevent Progression of Coronavirus Disease 2019 (COVID-19) Trial | Phase 3 | Completed | 6667 | St. John's Medical College and Hospital · Bharathi Hospital and Research Center · Sanjeevan Hospital and 4 more | 2020-04-21 – 2022-12-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-colchicine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 34349 | Colochicine 0.5mg Tablet | Strip of 10 tablets | Valid |
| 37532 | Coljoy 0.5mg Tablet | Strip of 10 tablets | Valid |
| 37782 | Colchicindon 0.5mg Tablet | Strip of 10 tablets | Valid |
| 43416 | Colchiget Tablet | Strip of 10 tablets | Valid |
| 94225 | Goutnil 0.5mg Tablet | Strip of 10 tablets | Valid |
| 97772 | Gountnil 0.5mg Tablet | Strip of 10 tablets | Valid |
| 246411 | Zycolchin Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-colchicine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Colchicine the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 7 |
| Strength (first ingredient only, as recorded) | Colchicine (0.5mg) | 7 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-colchicine-1 -->

## Safety Considerations

- **Drug Interactions**: 127 interactions are recorded. Major-level examples include aprepitant, clarithromycin, eliglustat, rolapitant, rosuvastatin, simvastatin, cobicistat and deferiprone. Moderate-level examples include chloroquine, metronidazole, cimetidine, ticagrelor and deferasirox. The chloroquine interaction is directly relevant to any antimalarial setting.
- Colchicine has a narrow therapeutic index, so dose-related toxicity is a concern.

Please also refer to the package insert for label warnings and contraindications, which are not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score and a plausible microtubule-based rationale. No study directly tests colchicine against *P. falciparum* malaria, so the evidence level is L5. Safety margins and interactions with antimalarials add further concern.

**To proceed, the following is needed:**
- In vitro activity data for colchicine against *P. falciparum* (including chloroquine-resistant strains)
- A comparison of antiparasitic concentrations with tolerable human exposure, given the narrow therapeutic index
- Package insert warnings and contraindications from the India label
- Detailed mechanism of action data
- An interaction assessment against standard antimalarial regimens

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

