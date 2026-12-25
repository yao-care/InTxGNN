---
layout: default
title: Rivastigmine
parent: Model Prediction Only (L5)
nav_order: 748
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Rivastigmine"
predicted_indications: ["glaucoma"]
description: "Rivastigmine: predicted new indication Glaucoma (evidence level L5). In India: at least 20 listed products"
---

# Rivastigmine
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

## Rivastigmine: Glaucoma
{: .text-alpha }

## One-Sentence Summary

Rivastigmine is a cholinesterase inhibitor originally used to treat Alzheimer's disease and related neurodegenerative conditions.
The TxGNN model predicts it may be effective for **glaucoma**, but there are currently **no registered clinical trials** and only **3 publications** (one rabbit study, two reviews) supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Glaucoma |
| TxGNN Prediction Score | 0.9927 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rivastigmine: "Although the precise mechanism of action of rivastigmine is unknown, it is thought to exert its therapeutic effect by enhancing cholinergic function. This is accomplished by increasing the concentration of acetylcholine through reversible inhibition of its hydrolysis by cholinesterase." ([DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d), label version 2025-11-11; accessed 2026-11-19.) Based on known class pharmacology, rivastigmine inhibits both acetylcholinesterase and butyrylcholinesterase, which raises acetylcholine levels. Its efficacy in Alzheimer's disease rests on this cholinergic enhancement.

In the eye, higher acetylcholine levels can promote ciliary muscle contraction and increase outflow through the trabecular meshwork, which lowers intraocular pressure (IOP). This is analogous to cholinergic agents such as pilocarpine and physostigmine, which have been used in glaucoma. A rabbit study reported that topical rivastigmine lowered IOP in normotensive animals, and a 2024 systems genetics and molecular modelling review supports the involvement of cholinergic pathways in IOP regulation.

The very high TxGNN score is a computational prediction only and does not count as clinical evidence. The link to glaucoma currently rests on class pharmacology and animal data.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10673128](https://pubmed.ncbi.nlm.nih.gov/10673128/) | 2000 | Preclinical (rabbit) | J Ocul Pharmacol Ther | Topical rivastigmine, a selective acetylcholinesterase inhibitor, lowered intraocular pressure in normotensive rabbits |
| [39130374](https://pubmed.ncbi.nlm.nih.gov/39130374/) | 2024 | Review / computational | Front Mol Biosci | Examines cholinergic agents for IOP reduction, noting that approved M3 agonists have systemic cholinergic side effects that limit use |
| [27967267](https://pubmed.ncbi.nlm.nih.gov/27967267/) | 2017 | Review | Expert Opin Ther Pat | Patent review of acetylcholinesterase inhibitors; notes mild AChE inhibition has therapeutic relevance in Alzheimer's disease, myasthenia gravis and glaucoma |

<!-- review:begin in-lt-20261225-rivastigmine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Rivastigmine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02989402](https://clinicaltrials.gov/study/NCT02989402) | A Phase IV Study to Evaluate Safety, Tolerability and Effectiveness of Rivastigmine Patch 15cm2 in Patients With Severe Dementia of the Alzheimer's Ty… | Phase 4 | Completed | 100 | Novartis Investigative Site | 2018-12-31 – 2022-12-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-rivastigmine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 74113 | Exelon Transdermal Patch 5 | Packet of 5 transdermal patches | Valid |
| 74369 | Exelon 1.5mg Capsule | Strip of 14 capsules | Valid |
| 74516 | Exelon 3mg Capsule | Strip of 14 capsules | Valid |
| 75142 | Exelon 4.5mg Capsule | Box of 60 capsules | Valid |
| 75384 | Exelon Patch 15 | Packet of 30 transdermal patches | Valid |
| 76146 | Exelon 6mg Capsule | Strip of 14 capsules | Valid |
| 184369 | Rivamer 1.5 Capsule | Strip of 10 capsules | Valid |
| 184654 | Rivamer 3 Capsule | Strip of 10 capsules | Valid |
| 186899 | Rivera 1.5mg Capsule | Strip of 10 capsules | Valid |
| 187526 | Rivadem 3mg Capsule | Strip of 10 capsules | Valid |
| 189024 | Rivaplast 9mg Transdermal Patch | Packet of 3 transdermal patches | Valid |
| 191157 | Rivaspar 9mg Patch | Box of 30 patches | Valid |
| 191608 | Rivasun 3mg Capsule | Strip of 10 capsules | Valid |
| 193743 | Rivaalarm 1.5mg Tablet | Strip of 10 tablets | Valid |
| 194351 | Rivasun 1.5mg Capsule | Strip of 10 capsules | Valid |
| 195408 | Rivaalarm 3mg Tablet | Strip of 10 tablets | Valid |
| 197054 | Rivasun 4.5mg Capsule | Strip of 10 capsules | Valid |
| 238218 | Veloxan 1.5mg Capsule | Strip of 10 capsules | Valid |
| 251337 | Zeemine 3mg Tablet | Strip of 10 tablets | Valid |
| 252084 | Zeemine 1.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The recorded products are oral capsules and tablets and transdermal patches. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-rivastigmine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient products, available as oral capsules and tablets and as transdermal patches." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-rivastigmine-1 -->

<!-- review:begin in-lf-20261225-rivastigmine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Rivastigmine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 8 |
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | strip of 14 capsules | 3 |
| Pack and dosage form | packet of 30 transdermal patches | 1 |
| Pack and dosage form | packet of 3 transdermal patches | 1 |
| Pack and dosage form | box of 30 patches | 1 |
| Pack and dosage form | packet of 5 transdermal patches | 1 |
| Pack and dosage form | box of 60 capsules | 1 |
| Strength (first ingredient only, as recorded) | Rivastigmine (1.5mg) | 7 |
| Strength (first ingredient only, as recorded) | Rivastigmine (3mg) | 6 |
| Strength (first ingredient only, as recorded) | Rivastigmine (9mg) | 2 |
| Strength (first ingredient only, as recorded) | Rivastigmine (4.5mg) | 2 |
| Strength (first ingredient only, as recorded) | Rivastigmine (27mg) | 1 |
| Strength (first ingredient only, as recorded) | Rivastigmine (4.6mg) | 1 |
| Strength (first ingredient only, as recorded) | Other items: 1 | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-rivastigmine-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (these are graph-derived associations, not label text): epilepsy, basal ganglia disease, focal hand dystonia, blepharospasm, chronic obstructive pulmonary disease, asthma (including intrinsic and allergic), diarrhoeal disease, sudden cardiac arrest, heart conduction disease, atrioventricular block, sick sinus syndrome, anorexia nervosa, active peptic ulcer disease, urinary tract obstruction, and parkinsonian disorders including Parkinson disease.
- **Drug Interactions**: 170 interactions were identified. The one rated Major is **bupropion**. Many Moderate ones involve anticholinergic or antispasmodic agents (atropine, hyoscyamine, glycopyrronium, dicyclomine, trospium, clidinium, mepenzolate), which can oppose rivastigmine's effect. Others include H2 blockers (famotidine, ranitidine, cimetidine), clarithromycin, levofloxacin, metronidazole, loperamide, dolasetron and palonosetron.

Please also refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The glaucoma prediction is supported by a plausible cholinergic mechanism and a single rabbit study, but no human trials exist and the evidence level is L4. The knowledge-graph contraindication signals (e.g. asthma, COPD, cardiac conduction disorders) also warrant attention, since cholinergic agents carry systemic risk.

**To proceed, the following is needed:**
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India regulator
- Confirmation of the approved indication text for the India licences
- Further preclinical work, including ocular pharmacokinetics, tolerability and replication of the IOP-lowering effect in additional models
- Assessment of whether a topical ocular formulation is feasible, since existing India products are oral or transdermal
- A systemic safety assessment for the cardiac, respiratory and gastrointestinal signals

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: rivastigmine tartrate prescribing information, American Health Packaging](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=52781229-ee82-43f9-a113-4419a611978d) |
| 2026-12-01 | "All 20 registrations are valid single-ingredient products, available as oral capsules and " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

