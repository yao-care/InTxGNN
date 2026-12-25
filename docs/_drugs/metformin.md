---
layout: default
title: Metformin
parent: Model Prediction Only (L5)
nav_order: 532
evidence_level: L5
indication_count: 5
monitor_inn: "Metformin"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy"]
last_modified_at: 2026-11-24
description: "Metformin: predicted new indication Classic stiff person syndrome (evidence level L5). Approved use: Type 2 diabetes mellitus"
---

# Metformin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Metformin: From Type 2 Diabetes Mellitus to Classic Stiff Person Syndrome
{: .text-alpha }

## One-Sentence Summary

Metformin is a widely used oral glucose-lowering medicine. According to the knowledge graph, its recorded indications are type 2 diabetes mellitus and diabetes mellitus.
The TxGNN model predicts it may be effective for **classic stiff person syndrome**, but **no clinical trials and no publications** were found to support this prediction. It is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus (relation recorded in the knowledge graph; the licence records contain no approved indication text) |
| Predicted New Indication | Classic stiff person syndrome |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for metformin: "Metformin is an antihyperglycemic agent which improves glucose tolerance in patients with type 2 diabetes mellitus, lowering both basal and postprandial plasma glucose. Metformin decreases hepatic glucose production, decreases intestinal absorption of glucose, and improves insulin sensitivity by increasing peripheral glucose uptake and utilization." ([DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574), label version 2026-09-21; accessed 2026-11-19.) Metformin is known to act mainly by activating AMPK and reducing hepatic glucose production, with mild immunomodulatory effects. These actions are not established to be linked to the pathology of stiff person syndrome.

Stiff person syndrome is an autoimmune disorder of GABAergic neurotransmission, usually with anti-GAD65 antibodies. The only plausible connection is that anti-GAD antibodies are also seen alongside autoimmune diabetes. That link is indirect and is not a therapeutic rationale for the neurological disease.

The second-ranked prediction, focal stiff limb syndrome, has an identical score (0.9945). The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The prediction should be treated as a hypothesis for screening only.

Other lower-ranked predictions have the same limitation, with no supporting studies:

| Rank | Predicted Disease | Score | Comment |
|---|---|---|---|
| 2 | Focal stiff limb syndrome | 0.9945 | Variant of the stiff person spectrum; same mechanistic gap |
| 3 | Opsismodysplasia | 0.9940 | Speculative PI3K/AKT pathway link (INPPL1/SHIP2); paediatric skeletal disorder |
| 4 | Thiamine-responsive dysfunction syndrome | 0.9940 | Link is to diabetes as a symptom, not the underlying defect |
| 5 | Drug-induced localized lipodystrophy | 0.9906 | Plausible insulin-sensitisation link, but the condition is a local tissue reaction |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-metformin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Metformin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01528254](https://clinicaltrials.gov/study/NCT01528254) | VERIFY:A Study to Compare Combination Regimen With Vildagliptin & Metformin Versus Metformin in Treatment-naïve Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 2004 | Novartis Investigative Site | 2012-03-30 – 2019-04-04 |
| [NCT01438814](https://clinicaltrials.gov/study/NCT01438814) | Linagliptin in Combination With Metformin in Treatment Naive Patients With Type 2 Diabetes Mellitus and Insufficient Glycaemic Control | Phase 4 | Completed | 689 | 1218.60.91010 Boehringer Ingelheim Investigational Site · 1218.60.91004 Boehringer Ingelheim Investigational Site · 1218.60.91005 Boehringer Ingelheim Investigational Site and 5 more | 2011-11 – 2013-03 |
| [NCT01519674](https://clinicaltrials.gov/study/NCT01519674) | Treatment Intensification With Biphasic Insulin Aspart 30 in Subjects With Type 2 Diabetes Inadequately Controlled on Sitagliptin and Metformin | Phase 4 | Completed | 582 | Novo Nordisk Investigational Site | 2012-06 – 2013-10 |
| [NCT00751114](https://clinicaltrials.gov/study/NCT00751114) | Evaluation of Insulin Glargine Versus Sitagliptin in Insulin-naive Patients | Phase 4 | Completed | 515 | Sanofi-Aventis Administrative Office | 2008-11 – 2011-07 |
| [NCT00469092](https://clinicaltrials.gov/study/NCT00469092) | Comparison of Biphasic Insulin Aspart 30 Versus Insulin Glargine Both in Combination With Metformin and Glimepiride in Subjects With Type 2 Diabetes | Phase 4 | Completed | 480 | Novo Nordisk Investigational Site | 2007-05 – 2008-04 |
| [NCT01341717](https://clinicaltrials.gov/study/NCT01341717) | Effects of Sitagliptin on Type 2 Diabetes Mellitus Patients on Treatment With Metformin and Insulin | Phase 4 | Completed | 440 | Jothydev's Diabetes and Research Center | 2012-02 – 2014-05 |
| [NCT01917656](https://clinicaltrials.gov/study/NCT01917656) | Efficacy and Safety of Liraglutide Versus Sulphonylurea Both in Combination With Metformin During Ramadan in Subjects With Type 2 Diabetes | Phase 4 | Completed | 343 | Novo Nordisk Investigational Site | 2014-01-09 – 2014-09-04 |
| [NCT00191464](https://clinicaltrials.gov/study/NCT00191464) | Long-Term Effects of Insulin Plus Metformin Regimens on the Overall and Postprandial Glycemic Control of Patients With Type 2 Diabetes | Phase 4 | Completed | 320 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon-Fri from 9AM to 5PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2003-12 – 2005-09 |
| [NCT01512979](https://clinicaltrials.gov/study/NCT01512979) | Linagliptin and Metformin Versus Linagliptin in Newly Diagnosed, Untreated Type 2 Diabetes | Phase 4 | Completed | 316 | 1218.83.91003 Boehringer Ingelheim Investigational Site · 1218.83.91005 Boehringer Ingelheim Investigational Site · 1218.83.91001 Boehringer Ingelheim Investigational Site | 2012-01 – 2013-04 |
| [NCT04288778](https://clinicaltrials.gov/study/NCT04288778) | A Study to Assess Safety of Canagliflozin and Metformin Hydrochloride Combination Given as a Supplement to Diet and Exercise to Improve Blood Sugar Le… | Phase 4 | Completed | 276 | Lifecare Hospital and Research Centre · Post Graduate Institute of Medical Education And Research PGIMER · Kovai Diabetes Specialty Centre & Hospital and 7 more | 2020-11-25 – 2022-07-26 |
| [NCT02060383](https://clinicaltrials.gov/study/NCT02060383) | Study of Management of Pasireotide-induced Hyperglycemia in Adult Patients With Cushing's Disease or Acromegaly | Phase 4 | Completed | 249 | Novartis Investigative Site | 2014-05-23 – 2018-03-26 |
| [NCT02853630](https://clinicaltrials.gov/study/NCT02853630) | A Clinical Trial to Study the Effects of Two Drugs, Vildagliptin and Metformin in Patients With Type 2 Diabetes Mellitus | Phase 4 | Completed | 203 | Jnana Sanjeevini Medical Centre · Vikas Pai Research Foundation · Singhvi Health Centre and 3 more | 2013-12 – 2018-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 99 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-metformin-1 -->

## India Market Information

At least 20 valid licences are recorded for metformin-containing products, and the list may be partial. None of the licence records includes approved indication text.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 33584 | Bigovas 1000mg Tablet SR | Strip of 10 tablet sr | Valid |
| 75709 | Endoformin 1000mg Tablet SR | Strip of 10 tablet sr | Valid |
| 79356 | Evog-M 500mg/0.3mg Tablet | Strip of 10 tablets | Valid |
| 81184 | Efiglin-M 1000 Tablet SR | Strip of 15 tablet sr | Valid |
| 94183 | Galvus Met 50mg/500mg Tablet | Strip of 15 tablets | Valid |
| 100079 | Glucomate 1000mg Tablet XR | Strip of 10 tablet xr | Valid |
| 148204 | Metforise 1000mg Tablet | Strip of 10 tablets | Valid |
| 148444 | Mendformin 1000 SR Tablet | Strip of 10 tablet sr | Valid |
| 195976 | Ramyglyn M 500mg/20mg Tablet | Strip of 10 tablets | Valid |
| 197393 | Roftem 1000mg Tablet SR | Strip of 10 tablet sr | Valid |
| 206950 | Susmet 1000mg Tablet SR | Strip of 10 tablet sr | Valid |
| 208046 | Stenglip M 500mg/20mg Tablet | Strip of 10 tablets | Valid |
| 210077 | StayHappi Metformin 500mg Tablet | Strip of 10 tablets | Valid |
| 215983 | Torglip M SR 500 Tablet | Strip of 10 tablet sr | Valid |
| 218703 | Tendium-M Tablet PR | Strip of 10 Tablet pr | Valid |
| 226264 | Tenlivas M 1000mg/20mg Tablet ER | Strip of 10 tablet er | Valid |
| 226928 | Tegnem M 500mg/20mg Tablet SR | Strip of 10 tablet sr | Valid |
| 238167 | Volimet 500mg/0.2mg Tablet | Strip of 10 tablets | Valid |
| 238479 | Vilcon-M 500 Tablet SR | Strip of 10 tablet sr | Valid |
| 238529 | Vildasung M 850mg/50mg Tablet | Strip of 15 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All listed forms are oral.

<!-- review:begin in-lf-20261225-metformin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Metformin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablet sr | 8 |
| Pack and dosage form | strip of 10 tablets | 6 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Pack and dosage form | strip of 10 tablet er | 1 |
| Pack and dosage form | strip of 15 tablet sr | 1 |
| Pack and dosage form | strip of 10 tablet xr | 1 |
| Pack and dosage form | strip of 10 Tablet pr | 1 |
| Strength (first ingredient only, as recorded) | Metformin (500mg) | 10 |
| Strength (first ingredient only, as recorded) | Metformin (1000mg) | 9 |
| Strength (first ingredient only, as recorded) | Metformin (850mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-metformin-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** Contraindication relations are recorded for liver failure, liver disease, kidney disease, pancreatitis, gallbladder disease, congestive heart failure, adrenocortical insufficiency, thymus gland disease, pyoureter, and a range of pituitary hormone deficiency and hypogonadotropic hypogonadism conditions (including Kallmann syndrome and Sheehan syndrome). These come from the graph, not from the package insert, and should be confirmed against the label.
- **Drug interactions:** 642 interactions are recorded. Major-level examples include **acetazolamide** and **ethanol**. Moderate-level examples include dolutegravir, abemaciclib, phenylephrine, ranitidine, formoterol, pseudoephedrine, ketorolac, nifedipine, epinephrine, ibuprofen, ethinylestradiol, hydrocortisone, salbutamol, hydrochlorothiazide and acetohexamide.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a TxGNN model (deep learning) score alone. No trial or publication addresses classic stiff person syndrome, and no established mechanistic link exists between metformin and its autoimmune GABAergic pathology. The evidence level is therefore L5.

**To proceed, the following is needed:**
- Preclinical or mechanistic evidence connecting metformin to the stiff person syndrome pathway
- A literature and trial search specific to stiff person syndrome and metformin
- Mechanism of action data for metformin from DrugBank
- Package insert warnings and contraindications from the India regulatory source, to allow safety screening
- Review of the identical scores (0.9945) for classic stiff person syndrome and focal stiff limb syndrome, since the TxGNN model (deep learning) may reflect similarities it learned between related diseases, not biological evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Metformin Hydrochloride Er (metformin hydrochloride) prescribing information, Leading Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3dca884d-ec44-496f-9eeb-31fd8fa3f574) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

