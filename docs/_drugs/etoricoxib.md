---
layout: default
title: Etoricoxib
parent: Model Prediction Only (L5)
nav_order: 332
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Etoricoxib: predicted new indication Migraine disorder (evidence level L5). Approved use: Not stated in the India licence records"
monitor_inn: "Etoricoxib"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "atrophoderma vermiculata", "ulerythema ophryogenesis", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease", "headache disorder", "trigeminal autonomic cephalalgia"]
---

# Etoricoxib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Etoricoxib: From Inflammatory and Pain Conditions to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Etoricoxib is a selective COX-2 inhibitor used for pain and inflammatory conditions such as osteoarthritis, rheumatoid arthritis, ankylosing spondylitis, acute pain and gout.
The TxGNN model predicts it may be effective for **migraine disorder**, but there are **no registered clinical trials** and only **1 loosely related publication** (a scoping review that contains no etoricoxib-specific data).
The prediction is therefore supported mainly by the model score and a plausible mechanism, not by direct clinical evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India licence records; pharmacology references list rheumatoid arthritis, osteoarthritis, chronic lower back pain, ankylosing spondylitis, acute pain and gout |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of etoricoxib as: Cyclooxygenase-2 inhibitor ([ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146), CC BY-SA 3.0; accessed 2026-11-19.) Etoricoxib is known as a selective COX-2 inhibitor (target: PTGS2), and its efficacy in pain and inflammatory conditions is established.

COX-2-derived prostaglandins such as PGE2 are thought to contribute to neurogenic inflammation and trigeminovascular sensitization in migraine. Other NSAIDs are established in acute migraine treatment, so a mechanistic link is plausible.

However, the only publication linked to this prediction is a scoping review of fasting-induced headache during Ramadan, which provides no etoricoxib efficacy data. The high TxGNN score is a model prediction only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42841395](https://pubmed.ncbi.nlm.nih.gov/42841395/) | 2026 | Review | Pain management | Scoping review of fasting-induced headache in Ramadan; no etoricoxib-specific efficacy data |

**Related evidence for neighbouring predictions (not direct support for migraine disorder):**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29209105](https://pubmed.ncbi.nlm.nih.gov/29209105/) | 2017 | Preclinical (rat) | Mediators of inflammation | Oral nimesulide, etoricoxib and ketoprofen affected CGRP and PGE2 release from rat trigeminal ganglia (predicted indication: migraine susceptibility) |
| [35277974](https://pubmed.ncbi.nlm.nih.gov/35277974/) | 2022 | Case series | Headache | Etoricoxib- and celecoxib-sensitive indomethacin-responsive headache disorders, including trigeminal autonomic cephalalgias |
| [36893522](https://pubmed.ncbi.nlm.nih.gov/36893522/) | 2023 | Case report | Clin Neurol Neurosurg | Two patients with secondary cough headache responded to etoricoxib |
| [17883876](https://pubmed.ncbi.nlm.nih.gov/17883876/) | 2007 | Case report | J Med Case Rep | Etoricoxib used to treat idiopathic stabbing headache |
| [18171381](https://pubmed.ncbi.nlm.nih.gov/18171381/) | 2008 | Case report/small series | Eur J Neurol | Primary stabbing headache can respond to etoricoxib |

<!-- review:begin in-lt-20261225-etoricoxib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Etoricoxib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02149758](https://clinicaltrials.gov/study/NCT02149758) | EFFECT OF SELECTIVE COX-2 INHIBITOR (ETORICOXIB) ALONG WITH SCALING AND ROOT PLANING (SRP) ON CLINICAL PARAMETERS AND SALIVARY LEVEL OF SUPEROXIDE DIS… | Phase 4 | Completed | 40 | Tatyasaheb kore Dental College And Research Centre | 2013-01 – 2013-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-etoricoxib-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records do not include approved indication text.

<!-- review:begin in-lic-20261124c-etoricoxib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Etoricoxib has 20 valid single-ingredient registrations." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-etoricoxib-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 5195 | Adetor 90mg Tablet | Strip of 10 tablets | Valid |
| 50916 | Coxnuro 120mg Tablet | Strip of 10 tablets | Valid |
| 51422 | Coxstar 120mg Tablet | Strip of 10 tablets | Valid |
| 54181 | Coxient P 60mg/325mg Tablet | Strip of 10 tablets | Valid |
| 62055 | Dezogesic 120 Tablet | Strip of 10 tablets | Valid |
| 76076 | Etonext 120mg Tablet | Strip of 10 tablets | Valid |
| 76105 | Etoclar MR 60mg/4mg Tablet | Strip of 10 tablets | Valid |
| 76117 | Et-Mr Tablet | Strip of 10 tablets | Valid |
| 77410 | Etrozor-P Tablet | Strip of 10 tablets | Valid |
| 77942 | Eroxia 90 Tablet | Strip of 10 tablets | Valid |
| 78259 | Etobert 120mg Tablet | Strip of 10 tablets | Valid |
| 78688 | Etorinex 120mg Tablet | Strip of 10 tablets | Valid |
| 79154 | Etoridas 90 Tablet | Strip of 10 tablets | Valid |
| 80717 | Etix 90mg Tablet | Strip of 10 tablets | Valid |
| 82504 | Echoslide-P Tablet | Strip of 10 tablets | Valid |
| 154197 | Nipacox-TH Tablet | Strip of 10 tablets | Valid |
| 224464 | Torcoxia 60mg Tablet | Strip of 10 tablets | Valid |
| 227324 | Truenac 90mg Tablet | Strip of 10 tablets | Valid |
| 232362 | Ufigesic T 60mg/4mg Tablet | Strip of 10 tablets | Valid |
| 248039 | Zoxib TC 60mg/4mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral tablets. Several are fixed-dose combinations, for example with thiocolchicoside, paracetamol or tizanidine.

<!-- review:begin in-lf-20261225-etoricoxib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Etoricoxib the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Etoricoxib (60mg) | 9 |
| Strength (first ingredient only, as recorded) | Etoricoxib (120mg) | 6 |
| Strength (first ingredient only, as recorded) | Etoricoxib (90mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-etoricoxib-1 -->

## Safety Considerations

- **Hyperkalemia and kidney injury:** A case report describes life-threatening hyperkalemia and acute kidney dysfunction with etoricoxib in a patient taking telmisartan on a potassium-rich, low-sodium diet.
- **Cerebrovascular risk:** A case report describes reversible cerebral vasoconstriction syndrome possibly induced by etoricoxib. This is relevant to any headache indication.
- **Cardiovascular risk:** COX-2 inhibitors have been linked to increased risk of myocardial infarction, fluid retention and raised blood pressure.
- **Drug interactions:** Pharmacology data identify COX-2 (PTGS2) as the target. No specific drug-drug interaction entries were available.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Evidence is at the model-prediction level (L5): there are no clinical trials and no etoricoxib-specific migraine data. The mechanism is plausible, but the safety signals, including cardiovascular, renal and cerebrovascular events, need to be weighed.

Of the other predictions, headache disorder and trigeminal autonomic cephalalgia have more direct supporting reports (all case-level, L4) and are better candidates for further research than migraine itself.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator
- Detailed mechanism of action data
- Etoricoxib-specific controlled studies in migraine, or a systematic search of the migraine literature on COX-2 inhibitors
- A cardiovascular, renal and cerebrovascular risk assessment for the target population
- Consideration of headache disorders responsive to COX-2 inhibitors as a more evidence-supported starting point

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL416146 (etoricoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416146) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

