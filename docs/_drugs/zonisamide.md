---
layout: default
title: Zonisamide
parent: Model Prediction Only (L5)
nav_order: 912
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Zonisamide: predicted new indication Tourette syndrome (evidence level L5). Approved use: Not stated in the Indian license records compiled for this report (zo…"
monitor_inn: "Zonisamide"
predicted_indications: ["Tourette syndrome", "trichotillomania", "methemoglobinemia, alpha type", "methemoglobinemia", "Prinzmetal angina", "methemoglobin reductase deficiency", "manic bipolar affective disorder", "fibromyalgia", "conjunctivitis"]
---

# Zonisamide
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

## Zonisamide: From Epilepsy to Tourette Syndrome
{: .text-alpha }

## One-Sentence Summary

Zonisamide is an anticonvulsant (antiseizure) drug that is marketed in India in capsule and tablet forms.
The TxGNN model predicts it may be effective for **Tourette syndrome**, but this is a model prediction only, with **no clinical trials** and **no publications** currently supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Indian license records compiled for this report (zonisamide is a known antiseizure medication) |
| Predicted New Indication | Tourette syndrome |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (13 of 13) – CDSCO approval status is not included in this data |
| Number of Listed Products | 13 (valid: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zonisamide: "The precise mechanism(s) by which zonisamide exerts its antiseizure effect is unknown. Zonisamide demonstrated anticonvulsant activity in several experimental models. In animals, zonisamide was effective against tonic extension seizures induced by maximal electroshock but ineffective against clonic seizures induced by subcutaneous pentylenetetrazol." ([DailyMed: Zonegran (zonisamide) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d12de43e-3ac3-4335-bc85-70d7366a91eb), label version 2026-09-23; accessed 2026-11-19.) Based on general pharmacological knowledge, zonisamide is an antiseizure drug that is thought to block voltage-gated sodium channels and T-type calcium channels and to modulate dopaminergic and serotonergic transmission. Its efficacy in epilepsy is established, and these effects could plausibly relate to the circuits involved in tics.

The prediction should be read with caution. A pragmatic review (PMID 36005856) reports that antiseizure medications can induce obsessive-compulsive and tic disorders, which points to a possible safety concern rather than support for benefit in Tourette syndrome. The TxGNN score is high, but no trial or publication directly supports this indication.

Other predictions in the top 10 differ in strength:
- **Manic bipolar affective disorder (score 0.9935, Evidence Level L4):** The evidence is mixed. An open-label-type report exists in bipolar depression, but there is also a report of zonisamide-induced mania.
- **Trichotillomania, Prinzmetal angina, conjunctivitis:** Prediction only, with speculative or implausible mechanistic links.
- **Methemoglobinemia (including alpha type) and methemoglobin reductase deficiency:** No plausible mechanism. These scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Sulfonamides are more often linked to hematologic risk than benefit.

<!-- review:begin in-lic-20261031-zonisamide-1 -->

> **Review correction (2026-11-24)**: Originally stated: "An open-label-type report exists in bipolar depression, but there is also a report of zonisamide-induced mania. / **Fibromyalgia (score 0.9920, Evidence Level L5):** The only trial was withdrawn with zero enrollment." Removed: it said the product records were cancelled, discontinued, or not current, which did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-10-31). The Quick Overview and the product table under India Market Information show the current number of product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261031-zonisamide-1 -->

## Clinical Trial Evidence

Currently no related clinical trials are registered for Tourette syndrome.

For reference, the only trial found among the top 10 predictions concerns fibromyalgia:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00259636](https://clinicaltrials.gov/study/NCT00259636) | Phase 4 | Withdrawn | 0 | Zonisamide vs placebo in patients with fibromyalgia and migraine; withdrawn with no participants, so no efficacy or safety data |

## Literature Evidence

Currently no related literature is available for Tourette syndrome.

The most relevant publications found for related predictions are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36005856](https://pubmed.ncbi.nlm.nih.gov/36005856/) | 2022 | Review | Expert Rev Neurother | Antiseizure medication-induced obsessive-compulsive and tic disorders; a possible safety concern for the Tourette prediction |
| [35363878](https://pubmed.ncbi.nlm.nih.gov/35363878/) | 2022 | Network meta-analysis | Cochrane Database Syst Rev | Antiepileptic drug monotherapy for epilepsy (general, not zonisamide-specific) |
| [23350722](https://pubmed.ncbi.nlm.nih.gov/23350722/) | 2013 | Evidence review (ILAE) | Epilepsia | Efficacy of antiepileptic drugs as initial monotherapy for epileptic seizures and syndromes |
| [29898971](https://pubmed.ncbi.nlm.nih.gov/29898971/) | 2018 | Practice guideline | Neurology | AAN/AES guideline update on new antiepileptic drugs in new-onset epilepsy |
| [15847848](https://pubmed.ncbi.nlm.nih.gov/15847848/) | 2005 | Chart review | Epilepsy Res | In 45 patients aged 18 or under with absence seizures, 51.1% became seizure-free on zonisamide |
| [24907183](https://pubmed.ncbi.nlm.nih.gov/24907183/) | 2014 | Case series | Epilepsy Res | Zonisamide in drug-resistant juvenile absence epilepsy |
| [15634623](https://pubmed.ncbi.nlm.nih.gov/15634623/) | 2004 | Retrospective study | Epileptic Disord | Efficacy and tolerability of zonisamide in 15 patients with juvenile myoclonic epilepsy |
| [17163811](https://pubmed.ncbi.nlm.nih.gov/17163811/) | 2007 | Clinical study (open-label pilot) | Expert Opin Pharmacother | Zonisamide for bipolar depression, evaluating effectiveness, tolerability and switch to mania |
| [2109869](https://pubmed.ncbi.nlm.nih.gov/2109869/) | 1990 | Case report | Psychosomatics | Zonisamide-induced mania |
| [22575611](https://pubmed.ncbi.nlm.nih.gov/22575611/) | 2013 | Systematic review | Int J Neuropsychopharmacol | Anticonvulsants in acute bipolar depression (RCT-based review) |

<!-- review:begin in-lt-20261225-zonisamide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Zonisamide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00477295](https://clinicaltrials.gov/study/NCT00477295) | A Double-blind Study to Compare the Efficacy and Safety of Zonisamide and Carbamazepine as Monotherapy, in Newly Diagnosed Partial Epilepsy | Phase 3 | Completed | 583 | Bangalore · Hyderabad · Koturpuram and 3 more | 2007-05 – 2011-01 |
| [NCT00848549](https://clinicaltrials.gov/study/NCT00848549) | Assessing The Long-Term Safety And To Explore The Long-Term Efficacy Of Zonisamide As Monotherapy In Newly Diagnosed Partial Seizures | Phase 3 | Completed | 295 | Bangalore · Hyderabad · Koturpuram, Chennai and 4 more | 2008-10 – 2011-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-zonisamide-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 10380 | Asmide 100mg Capsule | Strip of 10 capsules | Valid |
| 45765 | Caesar 100mg Capsule | Strip of 10 capsules | Valid |
| 77115 | Epigran 100mg Capsule | Strip of 10 capsules | Valid |
| 246646 | Zonegran Tablet | Strip of 10 tablets | Valid |
| 246678 | Zonisep 100 Capsule | Strip of 10 capsules | Valid |
| 246856 | Zonisep 50 Capsule | Strip of 10 capsules | Valid |
| 246935 | Zonisep 25 Capsule | Strip of 10 capsules | Valid |
| 247095 | Zonimid 100 Capsule | Strip of 10 capsules | Valid |
| 247729 | Zonimid 50 Capsule | Strip of 10 capsules | Valid |
| 248467 | Zonit 100mg Capsule | Strip of 10 capsules | Valid |
| 248569 | Zonimid 25 Capsule | Strip of 10 capsules | Valid |
| 251113 | Zonit 50mg Tablet | Strip of 10 tablets | Valid |
| 251686 | Zonit 25mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, zonisamide is recorded as oral capsules and tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-zonisamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 13 valid single-ingredient registrations in total, in oral capsule and tablet forms." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-zonisamide-1 -->

<!-- review:begin in-lf-20261225-zonisamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Zonisamide the data hold 13 product entries; entries not marked as discontinued: 13; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 11 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Strength (first ingredient only, as recorded) | Zonisamide (100mg) | 7 |
| Strength (first ingredient only, as recorded) | Zonisamide (25mg) | 3 |
| Strength (first ingredient only, as recorded) | Zonisamide (50mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 13 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-zonisamide-1 -->

## Safety Considerations

- **Contraindications flagged in the drug-disease knowledge graph (not label text):** The graph links zonisamide to a number of conditions, including:
  - Psychiatric: anxiety disorder, psychotic disorder, schizoaffective disorder, dysthymic disorder
  - Kidney and liver: kidney disease, nephrolithiasis, liver disease, gallbladder disease
  - Metabolic: metabolic acidosis
  - Hematologic: agranulocytosis and neutropenia (including several congenital forms)
- **Psychiatric and neurological signals in the literature:** A report of zonisamide-induced mania (PMID 2109869) and a review of antiseizure medication-induced obsessive-compulsive and tic disorders (PMID 36005856).
- **Sulfonamide class:** Zonisamide is a sulfonamide, which is generally associated with hematologic and oxidative risk. This is relevant to the methemoglobinemia predictions.
- **Drug Interactions:** 154 interactions were recorded. Major-level interactions include:
  - Anticholinergics: atropine, scopolamine, hyoscyamine, methscopolamine, glycopyrronium, dicyclomine, clidinium, trospium, mepenzolate, propantheline
  - Metformin
  
  Moderate-level interactions include aprepitant, morphine, dexamethasone, cimetidine, clarithromycin, dronabinol, nabilone, metoclopramide and miconazole.

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for the full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Tourette syndrome prediction rests on the model score alone, with no trials or publications, and the only related literature raises a possible tic-inducing concern. Zonisamide's safety profile also includes psychiatric and hematologic signals that need careful assessment before any new use is pursued.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator or manufacturers
- Detailed mechanism of action data (for example, from DrugBank)
- Approved indication text for the Indian licenses, to confirm the original indication
- Preclinical or clinical evidence specific to Tourette syndrome, with a focus on tic-related safety
- If a more evidence-supported direction is wanted, a separate assessment of **absence epilepsy** (Evidence Level L3), recognizing that it is largely an extension of the existing epilepsy use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-24 | Removed: "**Fibromyalgia (score 0.9920, Evidence Level L5):** The only trial was withdrawn with zero enrollment" | Corrected (revised 2026-11-24; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zonegran (zonisamide) prescribing information, Advanz Pharma (US) Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d12de43e-3ac3-4335-bc85-70d7366a91eb) |
| 2026-12-01 | "There are 13 valid single-ingredient registrations in total, in oral capsule and tablet fo" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 13 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

