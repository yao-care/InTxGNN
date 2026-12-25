---
layout: default
title: Perindopril
parent: Model Prediction Only (L5)
nav_order: 658
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-01
description: "Perindopril: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "perindopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome"]
---

# Perindopril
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

## Perindopril: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Perindopril is an ACE inhibitor originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**, but **no clinical trials** and only **1 loosely related publication** currently support this direction, so the prediction rests mainly on computational proximity to the approved indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for perindopril: "Perindopril erbumine is a pro-drug for perindoprilat, which inhibits ACE in human subjects and animals. The mechanism through which perindoprilat lowers blood pressure is believed to be primarily inhibition of ACE activity." ([DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef), label version 2024-03-13; accessed 2026-12-01.) Based on known pharmacology, perindopril is an ACE inhibitor, and its efficacy in hypertension is established. Activation of the renin-angiotensin-aldosterone system (RAAS) is central to malignant hypertension with renal injury, so mechanistically it may be applicable to malignant hypertensive renal disease.

The predicted indication is closely related to the approved one: it is a severe, kidney-damaging form of hypertension. The high TxGNN score most likely reflects this proximity to the hypertension indication rather than independent evidence. The only literature item retrieved concerns a solitary kidney after nephrectomy for renal cancer. It does not address perindopril or malignant hypertensive nephropathy.

Other predictions in the list are weaker:
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (score 0.9975, L4): only indirect rat studies exist (e.g., PMID 10602319 and 11282121). Most other retrieved items are off-topic.
- **Pulmonary hypertension with unclear multifactorial mechanism** (0.9975, L5) and **Braddock syndrome** (0.9966, L5): no supporting evidence. The scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36382821](https://pubmed.ncbi.nlm.nih.gov/36382821/) | 2022 | Cohort/observational | Urologiia | Functional state of a solitary kidney after nephrectomy for renal cancer. Not about perindopril or malignant hypertensive nephropathy, so it provides only indirect context on renal function loss. |

<!-- review:begin in-lt-20261225-perindopril-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Perindopril is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05683301](https://clinicaltrials.gov/study/NCT05683301) | Treatment Optimisation for Blood Pressure With Single-Pill Combinations in India | Phase 4 | Completed | 1981 | Lalitha Super Specialities Hospital · Apollo Hospitals · Assam Medical College and 28 more | 2022-08-30 – 2024-09-22 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-perindopril-1 -->

## India Market Information

The data compiled for this report contain no approved indication text for these licences.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 5706 | Adpace 2 mg/50 mg Tablet | Strip of 10 tablets | Valid |
| 9042 | Adpace 4 mg/50 mg Tablet | Strip of 10 tablets | Valid |
| 17602 | Adpep R Tablet | Strip of 10 tablets | Valid |
| 34139 | Coversyl 4mg Tablet | Strip of 10 tablets | Valid |
| 34610 | Coversyl 2mg Tablet | Strip of 10 tablets | Valid |
| 41228 | Coveril-Plus Tablet | Strip of 10 tablets | Valid |
| 42129 | Conape 4mg Tablet | Strip of 10 tablets | Valid |
| 42293 | Conape Plus 4mg/1.25mg Tablet | Strip of 10 tablets | Valid |
| 42798 | Coveril 4 Tablet | Strip of 10 tablets | Valid |
| 44505 | Conape 2mg Tablet | Strip of 10 tablets | Valid |
| 75283 | Eviper 4mg Tablet | Strip of 10 tablets | Valid |
| 75377 | Eviper D 4 mg/1.25 mg Tablet | Strip of 10 tablets | Valid |
| 75685 | Eviper 2mg Tablet | Strip of 10 tablets | Valid |
| 176981 | Periace 4mg Tablet | Strip of 10 tablets | Valid |
| 177960 | Perindosyl 4mg Tablet | Strip of 10 tablets | Valid |
| 179907 | Perihart 2mg Tablet | Strip of 10 tablets | Valid |
| 187007 | Rindopril-D Tablet | Strip of 10 tablets | Valid |
| 189706 | Rindopril 4mg Tablet | Strip of 10 tablets | Valid |
| 215133 | Triplixam 4mg/1.25mg/5mg Tablet | Strip of 10 tablets | Valid |
| 248613 | Zimpril 8mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-perindopril-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Perindopril the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Perindopril erbumine (4mg) | 13 |
| Strength (first ingredient only, as recorded) | Perindopril erbumine (2mg) | 5 |
| Strength (first ingredient only, as recorded) | Perindopril erbumine (8mg) | 1 |
| Strength (first ingredient only, as recorded) | Perindopril erbumine (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-perindopril-1 -->

## Safety Considerations

- **Contraindications (from knowledge-graph disease associations, not label text):** kidney disease, liver disease, gallbladder disease, angioedema (including acquired, hereditary, and RAAS-blocker-induced forms), neutropenia, agranulocytosis, hypotensive disorder, connective tissue disease, bone disease, cartilage disease, pyoureter, and renal artery obstruction.
- **Drug Interactions:** 213 interactions were identified. Major-level examples are **potassium citrate** and **potassium bicarbonate** (hyperkalaemia risk). Moderate-level examples include metformin, alogliptin, dapagliflozin, empagliflozin, canagliflozin, corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), acetylsalicylic acid, morphine, and bupropion.
- **Relevance to the predicted indications:** renal artery obstruction and kidney disease appear among the associated contraindications. This is a significant concern for renal and renovascular hypertension indications. A retrieved case report also documents life-threatening ACE-inhibitor angioedema (PMID 37678466).

Package insert warnings and contraindications were not available, so please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible and close to the approved hypertension indication, but there are no clinical trials and no directly relevant literature. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Renal-related safety concerns also need clarification.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator, which is a blocking gap for safety screening
- Detailed mechanism of action data (e.g., from DrugBank)
- Targeted literature and trial searches specific to perindopril in malignant hypertension with renal involvement
- A renal safety assessment, especially for renal artery stenosis and solitary kidney
- Approved indication text for the Indian licences, to confirm the original indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: perindopril erbumine prescribing information, Aurobindo Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=87768fbf-7c63-47da-8925-0316f343d6ef) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

