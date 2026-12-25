---
layout: default
title: Memantine
parent: Model Prediction Only (L5)
nav_order: 523
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Memantine: predicted new indication Pulmonary hypertension (evidence level L5). Approved use: Not stated in the India registration data compiled for this report"
monitor_inn: "Memantine"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "kyphoscoliotic heart disease", "migraine with brainstem aura"]
---

# Memantine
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

## Memantine: From Dementia to Pulmonary Hypertension
{: .text-alpha }

## One-Sentence Summary

Memantine is an NMDA receptor antagonist marketed in India as oral tablets. The registration text compiled for this report does not state its approved indication.
The TxGNN model's top-ranked prediction is **pulmonary hypertension** (score 0.9954), but this rests on model prediction alone, with **0 clinical trials** and **2 publications**, neither of which supports the indication.
The data compiled for this report show that the better-supported direction is **migraine disorder**, with **1 Phase 3 trial** and **19 publications** (see the notes below).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India registration data compiled for this report |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 (model prediction only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

**Other predicted indications in the data:**

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|---|---|---|---|---|
| 2 | Migraine disorder | 0.9952 | L1 (nominal) | Research question, worth pursuing |
| 3 | Kyphoscoliotic heart disease | 0.9943 | L5 | Hold |
| 4 | Migraine with brainstem aura | 0.9941 | L5 | Research question |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for memantine: "Persistent activation of central nervous system N-methyl-D-aspartate (NMDA) receptors by the excitatory amino acid glutamate has been hypothesized to contribute to the symptomatology of Alzheimer’s disease. Memantine is postulated to exert its therapeutic effect through its action as a low to moderate affinity uncompetitive (open-channel) NMDA receptor antagonist which binds preferentially to the NMDA receptor-operated cation channels." ([DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e), label version 2026-11-11; accessed 2026-11-19.) Memantine is generally known as a non-competitive NMDA receptor antagonist, which is the basis for the discussion below. This is general pharmacological knowledge, not drawn from the compiled data.

**Pulmonary hypertension (rank 1).** The mechanistic link is weak. One retrieved paper (PMID 33500723) is a preclinical study of NMDA receptor activation in insulin sensitivity and lipid metabolism. It mentions the glutamate/NMDAR axis in pulmonary arterial hypertension only in passing. The other paper (PMID 41739394) is a Phase 1 study of MN-08, a nitrate derivative of memantine, which is a different compound. Neither shows that memantine itself is effective. The high score should be treated as a model signal that needs independent validation.

**Migraine disorder (rank 2).** This link is more plausible. Glutamate/NMDA signalling is implicated in cortical spreading depression, central sensitisation and trigeminovascular activation. Reviews (PMID 36869904, 29508147) support this mechanism. However, an editorial titled "Memantine for migraine: big promise but little evidence" (PMID 34510445) cautions that the evidence base is thin.

**Migraine with brainstem aura (rank 4).** The link is indirect. It is extrapolated from general migraine and aura biology. The only RCT-type paper studied migraine without aura.

**Kyphoscoliotic heart disease (rank 3).** No mechanistic rationale, trials or literature were found.

## Clinical Trial Evidence

No clinical trials were registered for the top-ranked indication, pulmonary hypertension. The only trial in the compiled data is for migraine disorder (rank 2):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04698525](https://clinicaltrials.gov/study/NCT04698525) | Phase 3 | Completed | 33 | Memantine vs sodium valproate for prophylaxis of episodic migraine. Active-comparator design, not placebo-controlled. The small sample limits statistical power, and no results were available in the data. |

## Literature Evidence

**Pulmonary hypertension (rank 1)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33500723](https://pubmed.ncbi.nlm.nih.gov/33500723/) | 2021 | Preclinical/Mechanistic | Theranostics | NMDA receptor activation regulates insulin sensitivity and lipid metabolism. Pulmonary hypertension is mentioned only as background. |
| [41739394](https://pubmed.ncbi.nlm.nih.gov/41739394/) | 2026 | Phase 1 PK/Safety | Clin Drug Investig | Safety and pharmacokinetics of MN-08, a nitrate derivative of memantine, in healthy volunteers. Not memantine itself. |

**Migraine disorder (rank 2), selected publications**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33961371](https://pubmed.ncbi.nlm.nih.gov/33961371/) | 2021 | Meta-analysis of RCTs | Clin Neuropharmacol | Memantine vs placebo in migraine. The abstract notes that efficacy remains controversial. |
| [34352118](https://pubmed.ncbi.nlm.nih.gov/34352118/) | 2021 | Systematic review | Headache | Efficacy and safety of memantine for prophylaxis of episodic migraine. |
| [40978493](https://pubmed.ncbi.nlm.nih.gov/40978493/) | 2025 | Network meta-analysis | Front Pharmacol | Comparative efficacy and safety of oral preventive medications for migraine in adults. |
| [39467289](https://pubmed.ncbi.nlm.nih.gov/39467289/) | 2024 | Clinical practice guideline | Ann Intern Med | 2023 VA/DoD guideline on the treatment and prevention of migraine and tension-type headache. |
| [36869904](https://pubmed.ncbi.nlm.nih.gov/36869904/) | 2023 | Review | Naunyn Schmiedebergs Arch Pharmacol | Memantine and ketamine as potential anti-migraine agents. |
| [25159002](https://pubmed.ncbi.nlm.nih.gov/25159002/) | 2014 | Review | Ann Pharmacother | Efficacy and safety of memantine for prevention of primary headache disorders. |
| [29508147](https://pubmed.ncbi.nlm.nih.gov/29508147/) | 2018 | Review | Neurotherapeutics | Glutamate and its receptors as therapeutic targets in migraine. |
| [34510445](https://pubmed.ncbi.nlm.nih.gov/34510445/) | 2021 | Editorial | Headache | "Big promise but little evidence" for memantine in migraine. |
| [17901918](https://pubmed.ncbi.nlm.nih.gov/17901918/) | 2007 | Retrospective study | J Headache Pain | Retrospective study of 60 patients who received memantine as migraine prevention. |

**Migraine with brainstem aura (rank 4)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26638119](https://pubmed.ncbi.nlm.nih.gov/26638119/) | 2016 | RCT (indirect) | Headache | Randomised, double-blind, placebo-controlled study of memantine for prophylaxis of migraine without aura. Indirect evidence for this subtype. |
| [36983158](https://pubmed.ncbi.nlm.nih.gov/36983158/) | 2023 | Review/Mechanistic | J Clin Med | Targeting peripheral NMDA receptors as a novel migraine strategy. |

<!-- review:begin in-lt-20261225-memantine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Memantine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06275035](https://clinicaltrials.gov/study/NCT06275035) | Evaluation of Memantine in the Preservation of Memory and Neurocognition Following CSI | Phase 3 | Recruiting | 101 | Tata Memorial Hospital | 2024-02-22 – 2031-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-memantine-1 -->

## India Market Information

The recorded memantine products are oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not stated in the registration data.

<!-- review:begin in-lic-20261201p-memantine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Memantine has 20 valid single-ingredient registrations in India, all oral tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-memantine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 116 | Admenta 5 Tablet | Strip of 10 tablets | Valid |
| 234 | Admenta 10 Tablet | Strip of 10 tablets | Valid |
| 4122 | Almantin 5mg Tablet | Strip of 10 tablets | Valid |
| 13141 | Atmen 10mg Tablet | Strip of 10 tablets | Valid |
| 47541 | Cormatin 5mg Tablet | Strip of 10 tablets | Valid |
| 62758 | DavaIndia Memantine 10mg Tablet | Strip of 10 tablets | Valid |
| 63272 | Demenzil 10mg Tablet | Strip of 10 tablets | Valid |
| 63553 | DavaIndia Memantine 5mg Tablet | Strip of 10 tablets | Valid |
| 66929 | Dmentin 5mg Tablet MD | Strip of 10 tablet md | Valid |
| 121855 | Larentine 5 Tablet | Strip of 10 tablets | Valid |
| 122291 | Larentine 10 Tablet | Strip of 10 tablets | Valid |
| 135602 | Mentra 10mg Tablet | Strip of 10 tablets | Valid |
| 136309 | Meman 10mg Tablet | Strip of 10 tablets | Valid |
| 138971 | Memantal 5mg Tablet | Strip of 10 tablets | Valid |
| 139166 | Mentagen 5mg Tablet | Strip of 10 tablets | Valid |
| 139230 | Mentadem 10mg Tablet | Strip of 10 tablets | Valid |
| 140383 | Mentagen 10mg Tablet | Strip of 10 tablets | Valid |
| 141959 | Menata 10 Tablet | Strip of 10 tablets | Valid |
| 142296 | Menata 5 Tablet | Strip of 10 tablets | Valid |
| 201020 | Senex 5 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-memantine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Memantine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 19 |
| Pack and dosage form | strip of 10 tablet md | 1 |
| Strength (first ingredient only, as recorded) | Memantine (5mg) | 10 |
| Strength (first ingredient only, as recorded) | Memantine (10mg) | 10 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-memantine-1 -->

## Safety Considerations

- **Disease contraindications from the knowledge graph:** Liver disease, gallbladder disease and impaired renal function. These come from drug-disease contraindication edges in the TxGNN knowledge graph, not from label text.
- **Drug interactions:** 100 interactions were found in total. The notable ones are:
  - **Moderate:** anticholinergic and antispasmodic agents, including hyoscyamine, atropine, glycopyrronium, clidinium, dicyclomine, methscopolamine, propantheline, scopolamine, trospium and mepenzolate.
  - **Minor:** ranitidine, metformin, cimetidine and potassium citrate.
  - **Unknown severity:** glimepiride, doxycycline, lansoprazole, loperamide, famotidine and acetylsalicylic acid.

Please also refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold** for the top-ranked indication, pulmonary hypertension.

**Rationale:**
- The TxGNN score is very high (0.9954), but there are no clinical trials and the two retrieved papers do not support memantine in this condition. One concerns a different compound, MN-08.
- Migraine disorder (rank 2) is the more promising direction and is best treated as a research question. Its L1 label comes from a single small Phase 3 trial (n=33) with no available results, and the literature describes the evidence as limited.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indication text for the India registrations
- Detailed mechanism of action data
- For migraine: the results of NCT04698525 and replication in larger placebo-controlled trials
- For pulmonary hypertension: preclinical or clinical data on memantine itself, not on the derivative MN-08
- For kyphoscoliotic heart disease and migraine with brainstem aura: any supporting evidence for these subtypes before further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: memantine hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0e6977ef-6a0a-4bd9-b500-6ceb15abbd5e) |
| 2026-12-01 | "Memantine has 20 valid single-ingredient registrations in India, all oral tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

