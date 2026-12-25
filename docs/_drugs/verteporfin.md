---
layout: default
title: Verteporfin
parent: Model Prediction Only (L5)
nav_order: 887
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Verteporfin: predicted new indication Mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies (evidence level L5). Approved use: Macular degeneration"
monitor_inn: "Verteporfin"
predicted_indications: ["mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies"]
---

# Verteporfin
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

## Verteporfin: From Macular Degeneration to Mitochondrial Oxidative Phosphorylation Disorder Due to Nuclear DNA Anomalies
{: .text-alpha }

## One-Sentence Summary

Verteporfin is a photosensitizer originally used in photodynamic therapy for macular degeneration.
The TxGNN model predicts it may be effective for **mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies**,
but currently **no clinical trials and no publications** support this direction. The prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Macular degeneration |
| Predicted New Indication | Mitochondrial oxidative phosphorylation disorder due to nuclear DNA anomalies |
| TxGNN Prediction Score | 0.9949 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of verteporfin as: DNA inhibitor ([ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, verteporfin is a benzoporphyrin-derivative photosensitizer used in photodynamic therapy for neovascular macular degeneration. Its efficacy in that eye disease is established, but a mechanistic link to the new indication has not been shown.

Preclinical reports suggest verteporfin can inhibit YAP-TEAD signaling. However, the data compiled for this report contain nothing connecting this activity to mitochondrial disorders caused by nuclear DNA abnormalities. Any connection, for example through mitochondrial stress, reactive oxygen species (ROS) or autophagy modulation, is speculative and unverified.

There is also a safety concern. When activated by light, verteporfin generates ROS, which could plausibly worsen rather than improve mitochondrial dysfunction. This must be resolved before any repurposing hypothesis is pursued. The high model score (0.9949) should therefore be treated as a hypothesis-generating signal only.

<!-- review:begin in-lt-20261225-verteporfin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Verteporfin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01922102](https://clinicaltrials.gov/study/NCT01922102) | Efficacy and Safety of Ranibizumab 0.5 vs Verteporfin PDT in Patients With Visual Impairment Due to Choroidal Neovascularization Secondary to Patholog… | Phase 3 | Completed | 457 | Novartis Investigative Site | 2013-09-11 – 2016-09-14 |
| [NCT01217944](https://clinicaltrials.gov/study/NCT01217944) | Efficacy and Safety of Ranibizumab in Patients With Visual Impairment Due to Choroidal Neovascularization Secondary to Pathologic Myopia | Phase 3 | Completed | 277 | Novartis Investigative Site | 2010-10 – 2012-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-verteporfin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 234341 | Visudyne Injection | Vial of 1 Powder for Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-verteporfin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Verteporfin the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Powder for Injection | 1 |
| Strength (first ingredient only, as recorded) | Verteporfin (15mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-verteporfin-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (derived from the TxGNN knowledge graph, not from package insert text): inherited porphyria, porphyrin metabolism disease, porphyria, liver disease, gallbladder disease.
- **Drug Interactions**: 117 interactions were recorded, mostly of Moderate severity. Examples include:
  - Tetracycline-class antibiotics (doxycycline, tetracycline, minocycline), including topical forms
  - Sulfonylurea antidiabetics (glimepiride, glipizide, glyburide, tolbutamide, chlorpropamide, tolazamide, acetohexamide)
  - Acetylsalicylic acid
  - Levofloxacin
  - Sulfasalazine
  - Mannitol
  - Beta carotene
  - Papaverine

  Many of these are likely photosensitivity-related. Polymyxin B is listed as Minor.

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for complete safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials or literature behind it (Evidence Level L5). No mechanistic link to the proposed indication is established, and verteporfin's ROS-generating photosensitizing action could be harmful in mitochondrial disease. Investment in this direction is not justified at present.

**To proceed, the following is needed:**
- Mechanism of action data (e.g., from DrugBank) to support a mechanistic-link analysis
- Package insert warnings and contraindications from the India Pharma source, which currently block safety screening
- Preclinical studies testing verteporfin in models of nuclear-DNA-driven OXPHOS deficiency, with attention to ROS-related toxicity
- A literature and trial search to confirm whether any supporting evidence exists
- Assessment of route compatibility, since the current product is an injectable used with light activation in the eye

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL5314346 (verteporfin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL5314346) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

