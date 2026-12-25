---
layout: default
title: Ketamine
parent: High Evidence (L1-L2)
nav_order: 461
evidence_level: L2
indication_count: 1
last_modified_at: 2026-11-24
description: "Ketamine: predicted new indication Headache disorder (evidence level L2). Approved use: Not stated in the data compiled for this report"
monitor_inn: "Ketamine"
predicted_indications: ["headache disorder"]
---

# Ketamine
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **1** 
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

## Ketamine: From Anaesthesia to Headache Disorder
{: .text-alpha }

## One-Sentence Summary

Ketamine is an injectable anaesthetic and analgesic agent that is widely marketed in India as a single-ingredient product.
The TxGNN model predicts it may be effective for **headache disorder**,
with **9 clinical trials** and **20 publications** currently supporting this direction. Several of the trials are small, and one Phase 3 trial is still recruiting.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the data compiled for this report (the licence records contain no approved indication text) |
| Predicted New Indication | Headache disorder |
| TxGNN Prediction Score | 0.9933 |
| Evidence Level | L2 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

Ketamine is an NMDA receptor antagonist. According to the Mechanism of Action section of the US FDA-approved prescribing information for ketamine: "KETALAR, a racemic mixture of ketamine, is a non-selective, non-competitive antagonist of the N-methyl-D-aspartate (NMDA) receptor, an ionotropic glutamate receptor. The major circulating metabolite of ketamine (norketamine) demonstrated activity at the same receptor with less affinity." ([DailyMed: Ketalar (ketamine hydrochloride) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14e8f864-8b8a-4e7e-8439-e510d3107063), label version 2026-03-27; accessed 2026-11-19.) The following explanation rests on general pharmacology rather than the supplied record.

Glutamatergic signalling and central sensitisation contribute to migraine, cluster headache and other chronic headache disorders. Blocking NMDA receptors may dampen cortical spreading depression and trigeminovascular pain transmission. At sub-dissociative doses, ketamine also produces analgesia by modulating descending pain pathways.

This mechanism is plausible and fits the clinical signals seen in the emergency department and chronic headache trials. The high TxGNN score supports the prediction but is not clinical evidence in itself.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03081416](https://clinicaltrials.gov/study/NCT03081416) | Phase 3 | Completed | 80 | THINK trial: intranasal ketamine vs standard therapy for primary headache in the emergency department; outcome not shown in the registry record |
| [NCT05306899](https://clinicaltrials.gov/study/NCT05306899) | Phase 3 | Recruiting | 56 | KetHead: placebo-controlled trial of high-dose IV ketamine infusion for chronic daily headache; no results yet |
| [NCT02657031](https://clinicaltrials.gov/study/NCT02657031) | Phase 4 | Completed | 54 | Low-dose ketamine vs prochlorperazine for headache in the emergency department |
| [NCT04814381](https://clinicaltrials.gov/study/NCT04814381) | Phase 4 | Completed | 93 | Single ketamine infusion combined with magnesium sulfate for refractory chronic cluster headache |
| [NCT03221569](https://clinicaltrials.gov/study/NCT03221569) | Phase 4 | Unknown | 60 | Sub-dissociative ketamine vs ketorolac for tension-type headache |
| [NCT02697071](https://clinicaltrials.gov/study/NCT02697071) | Not applicable | Completed | 34 | Randomised placebo-controlled trial of sub-dissociative ketamine for acute migraine-type headache |
| [NCT04179266](https://clinicaltrials.gov/study/NCT04179266) | Phase 1/2 | Completed | 23 | Proof-of-concept study of intranasal ketamine spray in chronic cluster headache |
| [NCT04860713](https://clinicaltrials.gov/study/NCT04860713) | Phase 4 | Completed | 5 | Oral ketamine plus aspirin vs rimegepant in emergency headache; too small to be informative |
| [NCT02403687](https://clinicaltrials.gov/study/NCT02403687) | Not applicable | Completed | 300 | General analgesic compound study; only indirectly relevant to headache |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Guideline | Headache | American Headache Society 2025 update on parenteral drugs for acute migraine in the emergency department |
| [34703891](https://pubmed.ncbi.nlm.nih.gov/34703891/) | 2021 | Systematic review | J Dent Anesth Pain Med | Efficacy of ketamine in migraine and other primary headache disorders vs placebo and active comparators |
| [36310189](https://pubmed.ncbi.nlm.nih.gov/36310189/) | 2023 | Systematic review and meta-analysis | J Neurol | Preventive treatments for refractory chronic cluster headache |
| [35356451](https://pubmed.ncbi.nlm.nih.gov/35356451/) | 2022 | Retrospective cohort | Front Neurol | Efficacy, duration and safety of IV lidocaine and ketamine infusions for inpatient headache treatment |
| [34919214](https://pubmed.ncbi.nlm.nih.gov/34919214/) | 2022 | Review | Drugs | Drug treatment of cluster headache, including acute and preventive options |
| [32189074](https://pubmed.ncbi.nlm.nih.gov/32189074/) | 2020 | Review | Curr Neurol Neurosci Rep | Emergency department and inpatient headache management in adults |
| [32410204](https://pubmed.ncbi.nlm.nih.gov/32410204/) | 2020 | Review | Curr Neurol Neurosci Rep | Emergency department and inpatient headache management in children and adolescents |
| [38870050](https://pubmed.ncbi.nlm.nih.gov/38870050/) | 2024 | Review | Expert Rev Neurother | Pharmacotherapy for trigeminal neuralgia; ketamine mentioned as a possible adjuvant |

Many other retrieved publications concern ketamine in depression and are not directly relevant to headache.

---

<!-- review:begin in-lt-20261225-ketamine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ketamine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03052673](https://clinicaltrials.gov/study/NCT03052673) | Ketamine for Pain Relief in Bariatric Surgery | Phase 4 | Completed | 76 | Sir Ganga Ram Hospital | 2017-02-20 – 2018-07-30 |
| [NCT02867930](https://clinicaltrials.gov/study/NCT02867930) | Comparative Effects of Dexmedetomidine and Ketofol for Sedation in Patients Undergoing Trans-esophageal Echocardiography | Phase 4 | Completed | 50 | Postgraduate Institute of Medical Education and Research | 2016-06 – 2016-12-30 |
| [NCT07839338](https://clinicaltrials.gov/study/NCT07839338) | A Study Comparing Oral Ketamine With Oral Midazolam for the Treatment of Major Depressive Episodes | Phase 3 | Not Yet Recruiting | 220 | NIMHANS · Kasturba Medical College · MGM Medical College, Mumbai and 2 more | 2026-10 – 2029-10 |
| [NCT00476151](https://clinicaltrials.gov/study/NCT00476151) | A Study of the Efficacy and Safety of Amitriptyline/Ketamine Topical Cream in Patients With Diabetic Peripheral Neuropathy | Phase 2 | Completed | 226 | Multiple Centers | 2007-07 – 2008-04 |
| [NCT06986109](https://clinicaltrials.gov/study/NCT06986109) | Effect of Subanaesthetic Dose of Ketamine on Depth of Anaesthesia Consistency | N/A | Completed | 106 | Sir Ganga Ram Hospital | 2025-05-26 – 2026-04-21 |
| [NCT03120234](https://clinicaltrials.gov/study/NCT03120234) | Comparison of Opioid Based and Opioid Free Anaesthesia in Transsphenoidal Surgery | N/A | Completed | 60 | Post graduation institute of medical education and research | 2017-01 – 2017-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 6 trials found, 6 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ketamine-1 -->

## India Market Information

The recorded products are injectables. The Quick Overview and the product table under India Market Information show the current number and status of the product records. None of the licence records contains approved indication text.

<!-- review:begin in-lic-20261201p-ketamine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-ketamine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1715 | Aneket 10mg Injection | Vial of 10 ml Injection | Valid |
| 2606 | Aneket 50mg Injection | Vial of 5 ml Injection | Valid |
| 99451 | GB-Ket 50mg Injection | Vial of 2 ml Injection | Valid |
| 115695 | Ketamine Hydrochloride 50mg Injection | Vial of 10 ml Injection | Valid |
| 116024 | Ketamax 50mg Injection | Vial of 10 ml Injection | Valid |
| 116610 | Ketajet 50mg Injection | Vial of 10 ml Injection | Valid |
| 116674 | Ketmin 100mg Injection | Vial of 2 ml Injection | Valid |
| 116940 | Ketamax 10mg Injection | Vial of 10 ml Injection | Valid |
| 117090 | Ketam 50mg Injection | Vial of 2 ml Injection | Valid |
| 117461 | Kmin 50mg Injection | Vial of 2 ml Injection | Valid |
| 117564 | Ketolide 50mg Injection | Vial of 2 ml Injection | Valid |
| 118423 | Ketanik 50mg Injection | Vial of 2 ml Injection | Valid |
| 118514 | Ketalar 10mg Injection | Vial of 20 ml Injection | Valid |
| 118553 | Ketalin 500mg Injection | Vial of 10 ml Injection | Valid |
| 118571 | Keta V 50mg Injection | Vial of 2 ml Injection | Valid |
| 118747 | Kmine 50mg Injection | Vial of 2 ml Injection | Valid |
| 118835 | Kety 50mg Injection | Vial of 10 ml Injection | Valid |
| 119062 | Keta V 50mg Injection | Bottle of 10 ml Solution for Injection | Valid |
| 119150 | Ketanik Injection | Vial of 10 ml Injection | Valid |
| 170405 | Oblar 500mg Injection | Vial of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-ketamine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ketamine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 10 ml Injection | 9 |
| Pack and dosage form | vial of 2 ml Injection | 8 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | bottle of 10 ml Solution for Injection | 1 |
| Pack and dosage form | vial of 20 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Ketamine (50mg) | 14 |
| Strength (first ingredient only, as recorded) | Ketamine (10mg) | 3 |
| Strength (first ingredient only, as recorded) | Ketamine (500mg) | 2 |
| Strength (first ingredient only, as recorded) | Ketamine (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ketamine-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph** (these come from the TxGNN knowledge graph, not from label text): hypertension and hypertensive disorder, stroke and cerebrovascular disorder, cerebral infarction, myocardial infarction, myocardial ischaemia and coronary artery disease, intracranial hypertension, ocular hypertension, hyperthyroidism and Graves disease, respiratory failure, delirium, substance abuse or dependence, and hemoglobinopathy.
- **Drug interactions**: 111 interactions were identified. Moderate-level examples include morphine, diphenoxylate, dronabinol, metoclopramide, nabilone, opium, sibutramine, phentermine, ephedrine, fenfluramine, isometheptene and topical epinephrine. Several other pairings, such as atropine, famotidine, omeprazole and ondansetron, have an unclassified severity.

Please refer to the package insert for key warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Ketamine is already widely marketed in India, and several completed randomised and comparator trials in emergency and chronic headache point in a consistent direction. These trials are small, their outcomes were not available in the data compiled for this report, and the large Phase 3 trial is still recruiting. The cardiovascular and intracranial-pressure flags also call for careful patient selection.

**To proceed, the following is needed:**
- Package insert warnings and contraindications, which are currently missing and block the safety screening
- Confirmed outcome results from the completed Phase 3 THINK trial, and results from the KetHead trial once available
- Detailed mechanism of action data from an authoritative source
- Approved indication text for the Indian licences
- A patient-selection and monitoring plan for people with hypertension, cardiovascular or cerebrovascular disease, raised intracranial pressure, or substance-use history
- An assessment of dose, route and setting (emergency department vs infusion centre), since no route compatibility analysis has been completed

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report, so t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ketalar (ketamine hydrochloride) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=14e8f864-8b8a-4e7e-8439-e510d3107063) |
| 2026-12-01 | "All 20 registrations are valid single-ingredient injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 6 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

