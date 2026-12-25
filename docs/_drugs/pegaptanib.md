---
layout: default
title: Pegaptanib
parent: Model Prediction Only (L5)
nav_order: 651
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Pegaptanib: predicted new indication Esophageal varices with bleeding (a second prediction… (evidence level L5). Approved use: Macular degeneration"
monitor_inn: "Pegaptanib"
predicted_indications: ["esophageal varices with bleeding", "esophageal varices without bleeding"]
---

# Pegaptanib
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

## Pegaptanib: From Macular Degeneration to Esophageal Varices with Bleeding
{: .text-alpha }

## One-Sentence Summary

Pegaptanib was originally used to treat macular degeneration.
The TxGNN model predicts it may be effective for **esophageal varices with bleeding** (and also esophageal varices without bleeding),
but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Macular degeneration |
| Predicted New Indication | Esophageal varices with bleeding (a second prediction, esophageal varices without bleeding, has the same score) |
| TxGNN Prediction Score | 0.9919 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not available in the data compiled for this report. From general knowledge, pegaptanib is a pegylated RNA aptamer that selectively binds VEGF-165, and it is used for macular degeneration, where VEGF-driven angiogenesis plays a central role.

A theoretical link to esophageal varices exists. VEGF-driven angiogenesis and the hyperdynamic splanchnic circulation contribute to portal hypertension and the formation of portosystemic collaterals, including varices. Blocking VEGF could in principle reduce this process.

However, the link is speculative. Pegaptanib is given by intravitreal injection with minimal systemic exposure, so it is unlikely to reach the portal or splanchnic circulation at relevant levels. The score for the bleeding and non-bleeding forms is identical (0.9919), which suggests it reflects a shared disease-node feature rather than evidence specific to each indication. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Systemic anti-VEGF agents can also impair hemostasis and wound healing and carry bleeding risk, which is a particular concern in active variceal hemorrhage. Standard care (non-selective beta-blockers, endoscopic band ligation) is well established, so any repurposing would need preclinical support first.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-pegaptanib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pegaptanib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00605280](https://clinicaltrials.gov/study/NCT00605280) | A Multi-Center Trial To Evaluate The Safety And Efficacy Of Pegaptanib Sodium(Macugen) Injected Into The Eye Every 6 Weeks For Up To 2 Years For Macul… | Phase 2/3 | Completed | 317 | Pfizer Investigational Site | 2005-09 – 2011-07 |
| [NCT01218230](https://clinicaltrials.gov/study/NCT01218230) | Intravitreal Pegaptanib in Treatment of Choroidal Neovascularisation Secondary to Pathologic Myopia | N/A | Withdrawn | 0 | LV Prasad Eye Institute | 2010-12 – 2012-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-pegaptanib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 142632 | Macugen 0.3mg Infusion | Bottle of 90 ml Infusion | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-pegaptanib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pegaptanib the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 90 ml Infusion | 1 |
| Strength (first ingredient only, as recorded) | Pegaptanib (0.3mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pegaptanib-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

No drug interaction records were found for this drug. Note that systemic anti-VEGF agents carry bleeding and impaired wound-healing risks, which would be a particular concern in active variceal hemorrhage.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN model score (evidence level L5), with no clinical trials or literature. The intravitreal route gives minimal systemic exposure, and there is a bleeding-risk concern in variceal bleeding.

**To proceed, the following is needed:**
- Preclinical evidence that VEGF inhibition affects portal hypertension or varices
- A feasibility assessment of route and exposure, since the current product is intravitreal only
- Detailed mechanism of action data (MOA)
- Package insert warnings and contraindications from the India label
- A bleeding-risk assessment specific to variceal hemorrhage

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

