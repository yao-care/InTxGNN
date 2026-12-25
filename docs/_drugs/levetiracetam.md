---
layout: default
title: Levetiracetam
parent: Model Prediction Only (L5)
nav_order: 483
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Levetiracetam"
predicted_indications: ["beta-ketothiolase deficiency"]
description: "Levetiracetam: predicted new indication Beta-ketothiolase deficiency (evidence level L5). In India: at least 20 listed products"
---

# Levetiracetam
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

## Levetiracetam: Beta-ketothiolase deficiency
{: .text-alpha }

## One-Sentence Summary

Levetiracetam is an antiseizure medication originally used to treat partial (focal) epilepsy.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Beta-ketothiolase deficiency |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 (visual epilepsy); L1 for the best-supported alternative, status epilepticus |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold (visual epilepsy); Proceed with Guardrails (status epilepticus) |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for levetiracetam: "The precise mechanism(s) by which levetiracetam exerts its antiepileptic effect is unknown. A saturable and stereoselective neuronal binding site in rat brain tissue has been described for levetiracetam. Experimental data indicate that this binding site is the synaptic vesicle protein SV2A, thought to be involved in the regulation of vesicle exocytosis." ([DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e), label version 2026-11-11; accessed 2026-11-19.) From the literature, levetiracetam is known to bind synaptic vesicle protein 2A (SV2A) and reduce neurotransmitter release, which dampens neuronal hyperexcitability. Its efficacy in focal epilepsy is well established.

Visual (photosensitive) epilepsy is a reflex seizure type. A general antiseizure mechanism could plausibly apply. However, the retrieved literature covers general seizure populations (neonatal seizures, post-stroke seizures, prophylaxis after brain injury) and none of it addresses visual or photosensitive epilepsy. The link is therefore an extrapolation, not demonstrated evidence.

They are all scored in the 0.9990 range. Their evidence differs a lot:

| Predicted Indication | Score | Evidence Level | Evidence Summary |
|------|------|------|------|
| Beta-ketothiolase deficiency | 0.9990 | L5 | No literature; no known mechanistic link |

IV levetiracetam is already used as a second-line agent after benzodiazepines, and the high-quality trial evidence below supports it.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01960075](https://clinicaltrials.gov/study/NCT01960075) | Phase 3 | Completed | 478 | Blinded comparison of fosphenytoin, valproate and levetiracetam in benzodiazepine-refractory status epilepticus (ESETT) |
| [NCT01150331](https://clinicaltrials.gov/study/NCT01150331) | Phase 3 | Completed | 203 | IV levetiracetam plus clonazepam vs clonazepam alone in prehospital generalized tonic-clonic status epilepticus |
| [NCT02920060](https://clinicaltrials.gov/study/NCT02920060) | Phase 2 | Completed | 80 | Open-label levetiracetam vs valproate in children with refractory generalized convulsive status epilepticus |
| [NCT04926844](https://clinicaltrials.gov/study/NCT04926844) | Phase 2 | Completed | 144 | Levetiracetam plus midazolam in pediatric generalized convulsive status epilepticus |
| [NCT00362141](https://clinicaltrials.gov/study/NCT00362141) | Phase 2 | Unknown | 12 | Safety and tolerability of add-on levetiracetam in status epilepticus |
| [NCT06403150](https://clinicaltrials.gov/study/NCT06403150) | Phase 4 | Completed | 62 | Open-label levetiracetam vs fosphenytoin in convulsive status epilepticus |
| [NCT04176887](https://clinicaltrials.gov/study/NCT04176887) | Phase 4 | Unknown | 60 | Levetiracetam vs phenytoin in pediatric status epilepticus |
| [NCT07052136](https://clinicaltrials.gov/study/NCT07052136) | Not applicable | Completed | 138 | Levetiracetam vs valproic acid in pediatric status epilepticus |
| [NCT07163572](https://clinicaltrials.gov/study/NCT07163572) | Not applicable | Completed | 152 | IV brivaracetam vs levetiracetam in pediatric status epilepticus |
| [NCT07046611](https://clinicaltrials.gov/study/NCT07046611) | Phase 2/3 | Recruiting | 124 | Ketamine plus levetiracetam vs levetiracetam alone in pediatric convulsive status epilepticus |

## Literature Evidence

The most relevant are listed below; none is specific to visual or photosensitive epilepsy.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35963261](https://pubmed.ncbi.nlm.nih.gov/35963261/) | 2022 | Phase 3 RCT | Lancet Neurol | PEACH: prophylactic levetiracetam for seizure prevention in acute intracerebral haemorrhage |
| [32385134](https://pubmed.ncbi.nlm.nih.gov/32385134/) | 2020 | RCT | Pediatrics | Levetiracetam vs phenobarbital for neonatal seizures |
| [34286461](https://pubmed.ncbi.nlm.nih.gov/34286461/) | 2022 | Meta-analysis | Neurocrit Care | Levetiracetam seizure prophylaxis in neurocritical care |
| [39808752](https://pubmed.ncbi.nlm.nih.gov/39808752/) | 2025 | Network meta-analysis | Neurology | Antiseizure medications in poststroke seizures |
| [38678766](https://pubmed.ncbi.nlm.nih.gov/38678766/) | 2024 | RCT | Seizure | Phenytoin vs levetiracetam for acute symptomatic seizures in children with acute encephalitis syndrome |

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31774955](https://pubmed.ncbi.nlm.nih.gov/31774955/) | 2019 | RCT | N Engl J Med | Randomized trial of three anticonvulsants for benzodiazepine-refractory status epilepticus |
| [32203691](https://pubmed.ncbi.nlm.nih.gov/32203691/) | 2020 | RCT | Lancet | ESETT by age group: levetiracetam, fosphenytoin and valproate in established status epilepticus |
| [33190679](https://pubmed.ncbi.nlm.nih.gov/33190679/) | 2020 | RCT | Health Technol Assess | EcLiPSE: levetiracetam as an alternative to phenytoin in children |
| [38580318](https://pubmed.ncbi.nlm.nih.gov/38580318/) | 2024 | Review | Semin Neurol | Pharmacological management update; phenytoin, valproate and levetiracetam have similar safety and efficacy |
| [37391637](https://pubmed.ncbi.nlm.nih.gov/37391637/) | 2023 | Review | Pediatr Rev | Pediatric status epilepticus; levetiracetam among effective agents |

**Other predicted indications with direct but limited evidence:**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18486495](https://pubmed.ncbi.nlm.nih.gov/18486495/) | 2008 | Uncontrolled clinical study | Seizure | Add-on levetiracetam in startle epilepsy |
| [26690830](https://pubmed.ncbi.nlm.nih.gov/26690830/) | 2017 | Veterinary RCT (open-label) | J Feline Med Surg | Levetiracetam vs phenobarbital in feline audiogenic reflex seizures |
| [22386591](https://pubmed.ncbi.nlm.nih.gov/22386591/) | 2012 | Case series | Epilepsy Behav | Excellent response to levetiracetam in reading epilepsy |

<!-- review:begin in-lt-20261225-levetiracetam-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Levetiracetam is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07072624](https://clinicaltrials.gov/study/NCT07072624) | Early Post-Traumatic Seizures Prevention Trial (E-PTS Trial) | Phase 4 | Recruiting | 1260 | Postgraduate Institute of Medical Education & Research · AIIMS Jodhpur · Sanjay Gandhi Postgraduate Institute of Medical Sciences | 2025-07-23 – 2028-03-15 |
| [NCT06442748](https://clinicaltrials.gov/study/NCT06442748) | Short Versus Long-term Levetiracetam in Brain Tumors | Phase 3 | Recruiting | 604 | Manipal Academy of Higher Education · Tata Memorial Centre | 2024-07-04 – 2031-06-01 |
| [NCT00537238](https://clinicaltrials.gov/study/NCT00537238) | Pregabalin Versus Levetiracetam In Partial Seizures | Phase 3 | Completed | 509 | Pfizer Investigational Site | 2007-10 – 2012-05 |
| [NCT00152516](https://clinicaltrials.gov/study/NCT00152516) | Long-Term, Follow-Up Study Of the Safety And Efficacy Of Levetiracetam In Children With Partial Onset Seizures | Phase 3 | Completed | 255 | Hyderabad · Lucknow · Mahim Mumbai and 2 more | 2004-10 – 2008-06 |
| [NCT00368069](https://clinicaltrials.gov/study/NCT00368069) | A Study to Look at the Efficacy and Safety of Keppra® Extended Release Formulation - XR | Phase 3 | Completed | 158 | N01235 3008 · N01235 3010 · N01235 3012 and 7 more | 2006-08 – 2007-05 |
| [NCT04172311](https://clinicaltrials.gov/study/NCT04172311) | Modified Atkins Diet Versus Levetiracetam for Refractory Childhood Epilepsy | Phase 2/3 | Unknown | 90 | Lady Hardinge Medical College | 2019-11-14 – 2021-04-20 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 6 trials found, 6 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-levetiracetam-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available in the data compiled for this report.

<!-- review:begin in-lic-20261201p-levetiracetam-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Levetiracetam has 20 valid single-ingredient registrations and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-levetiracetam-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 75501 | Emlevo 750 Tablet | Strip of 10 tablets | Valid |
| 115907 | Keppra 250mg Tablet | Strip of 10 tablets | Valid |
| 119384 | Kuret 1000mg Tablet ER | Strip of 10 tablet er | Valid |
| 124138 | Levroxa 750mg Tablet | Strip of 10 tablets | Valid |
| 124148 | Levipra 500 Tablet | Strip of 10 tablets | Valid |
| 125054 | Levracet 500mg Tablet | Strip of 10 tablets | Valid |
| 126224 | Levicip 500mg Tablet | Strip of 10 tablets | Valid |
| 126582 | Levigal 500mg Tablet | Strip of 10 tablets | Valid |
| 128130 | Leventra 500 Tablet | Strip of 10 tablets | Valid |
| 128842 | Levitex Injection | Vial of 5 ml Injection | Valid |
| 129622 | Litem 250mg Tablet | Strip of 10 tablets | Valid |
| 130181 | Levtam 750mg Tablet | Strip of 10 tablets | Valid |
| 130783 | Levicalm 250 Tablet | Strip of 10 tablets | Valid |
| 187920 | Retam 500mg Tablet | Strip of 10 tablets | Valid |
| 204781 | Seiz-Free 500 Tablet | Strip of 10 tablets | Valid |
| 204990 | Seiz-Free 1000mg Tablet | Strip of 10 tablets | Valid |
| 206144 | Seiznil 500 Tablet | Strip of 10 tablets | Valid |
| 217142 | Torleva 1000 Tablet | Strip of 10 tablets | Valid |
| 234804 | Vetira 500 Tablet | Strip of 10 tablets | Valid |
| 250930 | Zolve 500mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Oral tablets, extended-release tablets and an injectable form are all available. The injectable matters for status epilepticus, which requires IV administration.

<!-- review:begin in-lf-20261225-levetiracetam-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Levetiracetam the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | strip of 10 tablet er | 1 |
| Strength (first ingredient only, as recorded) | Levetiracetam (500mg) | 11 |
| Strength (first ingredient only, as recorded) | Levetiracetam (750mg) | 3 |
| Strength (first ingredient only, as recorded) | Levetiracetam (1000mg) | 3 |
| Strength (first ingredient only, as recorded) | Levetiracetam (250mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-levetiracetam-1 -->

## Safety Considerations

- **Disease-level cautions (from the knowledge graph, not label text):** The knowledge graph flags caution in kidney disease, liver disease, gallbladder disease, anxiety and other mental disorders (including psychotic and schizoaffective disorders), and blood disorders (neutropenia, agranulocytosis, leukopenia, pancytopenia).
- **Drug Interactions:** 155 interactions were recorded. Moderate-level interactions include morphine (including liposomal), dronabinol, nabilone, metoclopramide, opium and sibutramine. Others, such as pantoprazole, omeprazole, metformin and doxycycline, have unclassified severity.
- **Reported adverse effects in the literature:** hyponatremia, gingival hyperplasia and seizure aggravation (case reports and series).

Please refer to the package insert for official warnings and contraindications, as label data were not available for this report.

## Conclusion and Next Steps

**Decision: Hold for visual epilepsy; Proceed with Guardrails for status epilepticus**

**Rationale:**
- Visual epilepsy has no clinical trials and only indirect literature, so it stays at L4. The high TxGNN score alone does not justify advancing it.
- Status epilepticus is supported by two completed Phase 3 RCTs (NCT01960075 and NCT01150331) plus several Phase 2 trials, and meets L1. Startle epilepsy is a smaller signal (L3) and audiogenic seizures remain a research question.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator (currently missing, and blocking formal safety screening)
- Detailed mechanism of action data from DrugBank
- For visual epilepsy: a levetiracetam-specific study in photosensitive epilepsy, such as an intermittent photic stimulation trial
- For status epilepticus: guardrails covering agent choice by age and comorbidity, renal dose adjustment, behavioral adverse effect monitoring, and separate consideration of pediatric vs adult and convulsive vs non-convulsive populations
- For the low-evidence predictions (orgasm-induced seizures, beta-ketothiolase deficiency): deprioritize, as no evidence or mechanistic link was found

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Keppra (levetiracetam) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c6d5784d-abf9-45fe-ac5a-d5c53bd50f7e) |
| 2026-12-01 | "Levetiracetam has 20 valid single-ingredient registrations and none cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 6 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

