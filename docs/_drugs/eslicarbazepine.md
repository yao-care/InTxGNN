---
layout: default
title: Eslicarbazepine
parent: High Evidence (L1-L2)
nav_order: 322
evidence_level: L2
indication_count: 5
last_modified_at: 2026-11-24
description: "Eslicarbazepine: predicted new indication Migraine disorder (evidence level L2). Approved use: Not stated in the Indian licence data compiled for this report (eslic…"
monitor_inn: "Eslicarbazepine"
drugbank_id: DB14575
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "insomnia (disease)", "atrophoderma vermiculata", "ulerythema ophryogenesis"]
---

# Eslicarbazepine
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **5** 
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

## Eslicarbazepine: From Epilepsy (Antiseizure Therapy) to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Eslicarbazepine is an antiseizure medicine that blocks voltage-gated sodium channels and is marketed in India as a tablet.
The TxGNN model predicts it may be effective for **migraine disorder**,
with **1 completed Phase 2 clinical trial (452 participants)** and a small body of literature, mostly general antiseizure drug reviews rather than migraine studies.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Indian licence data compiled for this report (eslicarbazepine is known as an antiseizure drug) |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L2 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eslicarbazepine: "APTIOM is extensively converted to eslicarbazepine, which is considered to be responsible for therapeutic effects in humans. The precise mechanism(s) by which eslicarbazepine exerts anticonvulsant activity is unknown but is thought to involve inhibition of voltage-gated sodium channels." ([DailyMed: Aptiom (eslicarbazepine acetate) prescribing information, Sumitomo Pharma America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3d0c9554-eaeb-4694-8089-00133fcadce3), label version 2023-11-10; accessed 2026-11-19.) Based on known pharmacology, eslicarbazepine (via its active metabolite S-licarbazepine) is a voltage-gated sodium channel blocker. Its efficacy in epilepsy is established, and mechanistically it may be applicable to migraine.

Other antiseizure drugs that modulate neuronal excitability, such as topiramate and valproate, are used for migraine prevention. Reducing neuronal hyperexcitability and cortical spreading depression is therefore a plausible way for eslicarbazepine to work in migraine.

A Phase 2 trial of eslicarbazepine acetate in migraine prevention has been completed. However, the efficacy results are not included in the data compiled for this report, so the strength of the clinical signal cannot be confirmed.

Other predicted indications are weaker. The migraine subtypes (brainstem aura, susceptibility entries) likely reflect closeness to migraine in the disease ontology rather than independent evidence. The insomnia prediction is not supported, and the available literature points to sleep-related adverse signals. The two rare skin conditions (atrophoderma vermiculata, ulerythema ophryogenesis) have no plausible mechanistic link and appear to be model artifacts.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01820559](https://clinicaltrials.gov/study/NCT01820559) | Phase 2 | Completed | 452 | Multinational, randomised, double-blind, placebo-controlled study of eslicarbazepine acetate 800 mg/day and 1200 mg/day once daily vs placebo as migraine prophylaxis (2009–2010). Efficacy results are not provided. |

## Literature Evidence

None of the publications below tests eslicarbazepine for migraine outcomes. The first three are the most relevant and the rest are general background.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [32217376](https://pubmed.ncbi.nlm.nih.gov/32217376/) | 2020 | Review | J Neurol Sci | Tolerability and safety profile of eslicarbazepine acetate in neurological disorders |
| [32025776](https://pubmed.ncbi.nlm.nih.gov/32025776/) | 2020 | Preclinical study | Psychopharmacology | Eslicarbazepine acetate combined with standard and alternative analgesics reduced trigeminal nociception |
| [38870050](https://pubmed.ncbi.nlm.nih.gov/38870050/) | 2024 | Review | Expert Rev Neurother | Pharmacotherapy update for trigeminal neuralgia; third-generation anticonvulsants and migraine-targeted agents mentioned as possible options |
| [35363878](https://pubmed.ncbi.nlm.nih.gov/35363878/) | 2022 | Network meta-analysis | Cochrane Database Syst Rev | Antiepileptic drug monotherapy for epilepsy (not migraine) |
| [25114785](https://pubmed.ncbi.nlm.nih.gov/25114785/) | 2013 | Review | Ther Adv Drug Saf | Risk of cutaneous adverse reactions in HLA-A*31:01 carriers given carbamazepine, oxcarbazepine or eslicarbazepine |
| [25196459](https://pubmed.ncbi.nlm.nih.gov/25196459/) | 2014 | Review | Expert Opin Drug Metab Toxicol | Pharmacokinetic and pharmacodynamic interactions between antiepileptics and antidepressants |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72741 | Eslizen 400mg Tablet | Strip of 10 tablets | Valid |
| 73185 | Eslizen 600mg Tablet | Strip of 10 tablets | Valid |
| 73750 | Eslizen 800mg Tablet | Strip of 10 tablets | Valid |
| 80243 | Eslistar 800mg Tablet | Strip of 10 tablets | Valid |
| 80251 | Eslify 800 Tablet | Strip of 10 tablets | Valid |
| 81203 | Eslify 200mg Tablet | Strip of 10 tablets | Valid |
| 87442 | Flugesic 800mg Tablet | Strip of 10 tablets | Valid |
| 246993 | Zefretol 400 Tablet | Strip of 10 tablets | Valid |
| 247744 | Zefretol 800 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, eslicarbazepine is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-eslicarbazepine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 9 valid single-ingredient registrations in total, all oral tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-eslicarbazepine-1 -->

<!-- review:begin in-lf-20261225-eslicarbazepine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Eslicarbazepine the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 9 |
| Strength (first ingredient only, as recorded) | Eslicarbazepine (800mg) | 5 |
| Strength (first ingredient only, as recorded) | Eslicarbazepine (400mg) | 2 |
| Strength (first ingredient only, as recorded) | Eslicarbazepine (200mg) | 1 |
| Strength (first ingredient only, as recorded) | Eslicarbazepine (600mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-eslicarbazepine-1 -->

## Safety Considerations

- **Drug Interactions**: 125 interactions are recorded. The 20 listed in the data compiled for this report are all of moderate severity. Examples include:
  - Opioids and related agents: morphine (including liposomal), opium, difenoxin, diphenoxylate
  - Cannabinoids: dronabinol, nabilone
  - Other CNS-active agents: ethanol, sibutramine
  - Antiemetics and NK1 antagonists: aprepitant, rolapitant, metoclopramide
  - Statins: rosuvastatin, simvastatin
  - Others: eliglustat, naloxegol, mannitol, nitisinone, folic acid, cobicistat
- **Related literature**: A review notes a risk of cutaneous adverse reactions in HLA-A*31:01 carriers given related drugs (carbamazepine, oxcarbazepine, eslicarbazepine). A pharmacovigilance analysis reports sleep-disturbance signals with antiseizure medications.

Please refer to the package insert for warnings and contraindications, which were not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only direct evidence for migraine is one completed Phase 2 trial (n=452) whose results are not available, so it is unclear whether it was positive. The package insert safety information is also missing, which blocks safety screening. Other predicted indications have no supporting evidence.

**To proceed, the following is needed:**
- Retrieve the published or registry results of NCT01820559 (primary endpoint, dose response, tolerability) to see whether the Phase 2 trial showed a benefit
- Obtain the Indian package insert (warnings, contraindications, approved indications)
- Obtain mechanism of action data from DrugBank to support the mechanistic-link analysis
- If the Phase 2 result is positive, plan confirmatory Phase 3 evidence and a review of the drug interaction profile (particularly CNS depressants and opioids)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aptiom (eslicarbazepine acetate) prescribing information, Sumitomo Pharma America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3d0c9554-eaeb-4694-8089-00133fcadce3) |
| 2026-12-01 | "There are 9 valid single-ingredient registrations in total, all oral tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

