---
layout: default
title: Phenytoin
parent: Model Prediction Only (L5)
nav_order: 667
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Phenytoin: predicted new indication Trigeminal nerve neoplasm (evidence level L5). Approved use: Epilepsy (including generalized tonic-clonic seizures…"
monitor_inn: "Phenytoin"
predicted_indications: ["trigeminal nerve neoplasm", "trigeminal neuralgia", "beta-ketothiolase deficiency"]
---

# Phenytoin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Phenytoin: From Epilepsy to Trigeminal Nerve Neoplasm
{: .text-alpha }

## One-Sentence Summary

Phenytoin is a sodium channel-blocking antiseizure drug, originally used for epilepsy, including generalized tonic-clonic seizures, partial epilepsy and status epilepticus.
The TxGNN model's top-ranked prediction is **trigeminal nerve neoplasm**, but there are **no clinical trials** and **only 2 loosely related publications**, neither of which concerns a neoplasm.
The more credible signal in the list is the related condition **trigeminal neuralgia** (rank 9), which has a body of observational and review literature.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Epilepsy (including generalized tonic-clonic seizures, partial epilepsy, status epilepticus) |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for phenytoin: "The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353), label version 2026-06-25; accessed 2026-11-19.) Based on general pharmacology, phenytoin blocks voltage-gated sodium channels in a use-dependent manner, which limits repetitive neuronal firing and seizure spread. Its efficacy in epilepsy is well established.

For trigeminal nerve neoplasm, the prediction is **not mechanistically convincing**. The high score comes from the TxGNN model (deep learning) and most likely reflects similarities the model learned between related diseases such as trigeminal neuralgia and seizure-related conditions, not biological evidence of anti-tumour activity. Sodium channel blockade may relieve nerve-related pain, but there is no plausible route by which it would treat a neoplasm itself. The two retrieved papers concern trigeminal neuralgia treatment and Sturge-Weber syndrome, not neoplasms.

The data compiled for this report show a more meaningful picture among the other predictions:
- **Trigeminal neuralgia (rank 9, evidence level L3):** Ectopic, hyperexcitable firing of trigeminal afferents is the same sodium channel mechanism targeted by carbamazepine and phenytoin. Phenytoin appears to be a second-line or rescue option, with carbamazepine and oxcarbazepine as first-line.
- **Beta-ketothiolase deficiency (rank 10):** No known mechanistic link and no evidence. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked prediction, trigeminal nerve neoplasm. No registered trials were retrieved for any of the other nine predicted indications either.

## Literature Evidence

**Top-ranked prediction (trigeminal nerve neoplasm)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17997704](https://pubmed.ncbi.nlm.nih.gov/17997704/) | 2007 | Review | Expert Rev Neurother | Overview of medical and surgical treatments for trigeminal neuralgia; concerns neuralgia, not neoplasm |
| [9157801](https://pubmed.ncbi.nlm.nih.gov/9157801/) | 1997 | Case series | An Esp Pediatr | 14 Sturge-Weber syndrome cases, reviewing clinical characteristics and therapeutic response |

**Most relevant related prediction (trigeminal neuralgia)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30860637](https://pubmed.ncbi.nlm.nih.gov/30860637/) | 2019 | Guideline | Eur J Neurol | European Academy of Neurology recommendations for trigeminal neuralgia management |
| [28761370](https://pubmed.ncbi.nlm.nih.gov/28761370/) | 2017 | Review | J Pain Res | Appraises phenytoin and carbamazepine in trigeminal neuralgia: marketing-based versus evidence-based treatment |
| [35469475](https://pubmed.ncbi.nlm.nih.gov/35469475/) | 2022 | Clinical study | Cephalalgia | Retrospective analysis of 144 cases of IV lacosamide and phenytoin for acute trigeminal neuralgia exacerbations |
| [32981076](https://pubmed.ncbi.nlm.nih.gov/32981076/) | 2020 | Retrospective cohort | Headache | Responses to IV phenytoin as rescue treatment in trigeminal neuralgia crisis |
| [22592741](https://pubmed.ncbi.nlm.nih.gov/22592741/) | 2012 | Cochrane review | Cochrane Database Syst Rev | Phenytoin for neuropathic pain and fibromyalgia in adults; notes occasional use in intractable trigeminal neuralgia |
| [31908187](https://pubmed.ncbi.nlm.nih.gov/31908187/) | 2020 | Review | Mol Pain | Overview of trigeminal neuralgia from pathophysiology to pharmacological treatment |
| [11803299](https://pubmed.ncbi.nlm.nih.gov/11803299/) | 2002 | Review | Clin J Pain | Carbamazepine is supported by controlled trials; other agents have only small trials or uncontrolled observations |

<!-- review:begin in-lt-20261225-phenytoin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Phenytoin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07072624](https://clinicaltrials.gov/study/NCT07072624) | Early Post-Traumatic Seizures Prevention Trial (E-PTS Trial) | Phase 4 | Recruiting | 1260 | Postgraduate Institute of Medical Education & Research · AIIMS Jodhpur · Sanjay Gandhi Postgraduate Institute of Medical Sciences | 2025-07-23 – 2028-03-15 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-phenytoin-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available in the compiled data.

<!-- review:begin in-lic-20261201p-phenytoin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "A total of 20 valid single-ingredient registrations were found, with no cancelled licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-phenytoin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 17897 | Atoin 50mg Tablet | Bottle of 90 tablets | Valid |
| 53660 | Cutoin 50mg Injection | Ampoule of 1 Injection | Valid |
| 72821 | Epsolin ER 300 Tablet | Bottle of 30 tablet er | Valid |
| 73053 | Epsolin 300 Tablet | Bottle of 30 tablets | Valid |
| 74300 | Epsotal Tablet | Bottle of 100 tablets | Valid |
| 75001 | Epilep 300mg Tablet ER | Strip of 10 tablet er | Valid |
| 75853 | Eptozen 100mg Tablet | Bottle of 100 tablets | Valid |
| 76019 | Episol 100mg Tablet | Strip of 10 tablets | Valid |
| 79526 | Eripin 100mg Tablet | Strip of 10 tablets | Valid |
| 79626 | Epsod Injection | Vial of 2 ml Injection | Valid |
| 79756 | Epsod 50mg Tablet | Bottle of 60 tablets | Valid |
| 81882 | Epilog 100mg Tablet | Strip of 10 tablets | Valid |
| 176958 | Phenyto S 100mg Tablet | Bottle of 100 tablets | Valid |
| 178235 | Protoin 100mg Tablet | Strip of 10 tablets | Valid |
| 182325 | Phalin 300mg Tablet | Strip of 10 tablets | Valid |
| 202957 | Seztin 100mg Tablet | Bottle of 100 tablets | Valid |
| 209668 | Stoin 50mg Tablet | Strip of 10 tablets | Valid |
| 212388 | Stoin 50mg Suspension | Bottle of 200 ml Suspension | Valid |
| 212793 | Stoin 150mg Tablet | Strip of 10 tablets | Valid |
| 251084 | Zotoin 100mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available forms include oral tablets, extended-release tablets, an oral suspension and injectables.

<!-- review:begin in-lf-20261225-phenytoin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Phenytoin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | bottle of 100 tablets | 4 |
| Pack and dosage form | bottle of 30 tablet er | 1 |
| Pack and dosage form | bottle of 200 ml Suspension | 1 |
| Pack and dosage form | bottle of 90 tablets | 1 |
| Pack and dosage form | bottle of 60 tablets | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Pack and dosage form | strip of 10 tablet er | 1 |
| Pack and dosage form | Other items: 2 | 2 |
| Strength (first ingredient only, as recorded) | Phenytoin (100mg) | 9 |
| Strength (first ingredient only, as recorded) | Phenytoin (50mg) | 6 |
| Strength (first ingredient only, as recorded) | Phenytoin (300mg) | 4 |
| Strength (first ingredient only, as recorded) | Phenytoin (150mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-phenytoin-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for safety information.

Additional information that was available:

- **Conditions flagged as contraindicated in the knowledge graph (not label text):** long QT syndrome and torsades de pointes, liver failure and liver disease, kidney disease, porphyria, thrombocytopenia, neutropenia and agranulocytosis, hyperglycaemia, diabetes mellitus and diabetic ketoacidosis, systemic lupus erythematosus, hypotensive disorder, hepatic coma and encephalopathy, sleep apnoea syndromes, anxiety and neurotic disorders, and substance abuse or dependence.
- **Drug interactions:** 390 interactions were recorded. Examples at Moderate level include acarbose, famotidine, ranitidine, doxycycline, hydrocortisone, dexamethasone, betamethasone, triamcinolone, metformin, pioglitazone, bupropion, aprepitant, morphine, omeprazole, metronidazole, cholecalciferol and calcifediol. Acetylsalicylic acid is Minor.
- **Adverse events seen in the retrieved literature (case-level):** thrombocytopenia, hyperglycaemia and diabetic ketoacidosis, ophthalmoplegia at high serum levels, peripheral neuropathy, gingival hyperplasia, and EMPACT syndrome (erythema multiforme with cranial radiation).

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction (trigeminal nerve neoplasm) has no trials, no relevant literature and no plausible anti-tumour mechanism, so it is a model score without support (L5). The nearest credible signal is trigeminal neuralgia, where phenytoin is a second-line or rescue option supported by limited observational evidence (L3). Even there, it is best treated as a research question rather than a Go.

**To proceed, the following is needed:**
- Do not pursue trigeminal nerve neoplasm unless independent biological evidence emerges. Consider redirecting the programme to trigeminal neuralgia.
- For trigeminal neuralgia, confirm the study design of PMID 35469475 and the guideline position on phenytoin, and compare against first-line carbamazepine and oxcarbazepine.
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening).
- Mechanism of action data from DrugBank.
- Approved indication text for the Indian registrations.
- Route compatibility assessment, since oral and injectable forms are marketed but required routes for any new indication are not yet defined.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Extended Phenytoin Sodium (phenytoin sodium) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=363cd347-d25e-42b9-9ce7-30642f3cb353) |
| 2026-12-01 | "A total of 20 valid single-ingredient registrations were found, with no cancelled licences" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

