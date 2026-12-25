---
layout: default
title: Glimepiride
parent: Model Prediction Only (L5)
nav_order: 394
evidence_level: L5
indication_count: 9
monitor_inn: "Glimepiride"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
last_modified_at: 2026-11-24
description: "Glimepiride: predicted new indication Classic stiff person syndrome (evidence level L5). Approved use: Type 2 diabetes mellitus"
---

# Glimepiride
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

## Glimepiride: From Type 2 Diabetes Mellitus to Classic Stiff Person Syndrome
{: .text-alpha }

## One-Sentence Summary

Glimepiride is a sulfonylurea medicine, originally used to treat type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **classic stiff person syndrome**, but there are **0 clinical trials** and **0 publications** supporting this prediction. It is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus (relation recorded in the knowledge graph; no approved indication text is available in the licence records) |
| Predicted New Indication | Classic stiff person syndrome |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for glimepiride: "Glimepiride primarily lowers blood glucose by stimulating the release of insulin from pancreatic beta cells. Sulfonylureas bind to the sulfonylurea receptor in the pancreatic beta-cell plasma membrane, leading to closure of the ATP-sensitive potassium channel, thereby stimulating the release of insulin." ([DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa), label version 2024-08-20; accessed 2026-11-19.) Glimepiride is generally known as a sulfonylurea that closes K-ATP channels in pancreatic beta cells and stimulates insulin release. This is background knowledge, not something confirmed by the compiled data.

Classic stiff person syndrome is an autoimmune neurological disorder usually associated with anti-GAD65 antibodies and impaired GABAergic signalling. It often co-occurs with type 1 diabetes. The high TxGNN score most likely reflects network proximity through diabetes and GAD-related associations, not a therapeutic effect. No mechanistic link between glimepiride and the neurological symptoms of this disease is established.

The same score was given to focal stiff limb syndrome (0.9975). This suggests the prediction is propagated from a shared parent or related disease node, not from independent evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for classic stiff person syndrome.

---

<!-- review:begin in-lt-20261225-glimepiride-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Glimepiride is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00469092](https://clinicaltrials.gov/study/NCT00469092) | Comparison of Biphasic Insulin Aspart 30 Versus Insulin Glargine Both in Combination With Metformin and Glimepiride in Subjects With Type 2 Diabetes | Phase 4 | Completed | 480 | Novo Nordisk Investigational Site | 2007-05 – 2008-04 |
| [NCT01341717](https://clinicaltrials.gov/study/NCT01341717) | Effects of Sitagliptin on Type 2 Diabetes Mellitus Patients on Treatment With Metformin and Insulin | Phase 4 | Completed | 440 | Jothydev's Diabetes and Research Center | 2012-02 – 2014-05 |
| [NCT01243424](https://clinicaltrials.gov/study/NCT01243424) | CAROLINA: Cardiovascular Outcome Study of Linagliptin Versus Glimepiride in Patients With Type 2 Diabetes | Phase 3 | Completed | 6103 | Shree Krishna Hospital and Heart Care Centre, Ahmedabad · Diabetes care and research centre · Manipal Hospital and 21 more | 2010-11-11 – 2018-08-21 |
| [NCT00622284](https://clinicaltrials.gov/study/NCT00622284) | Efficacy and Safety of BI 1356 in Combination With Metformin in Patients With Type 2 Diabetes | Phase 3 | Completed | 1560 | 1218.20.91022 Boehringer Ingelheim Investigational Site · 1218.20.91024 Boehringer Ingelheim Investigational Site · 1218.20.91025 Boehringer Ingelheim Investigational Site and 5 more | 2008-02 |
| [NCT01167881](https://clinicaltrials.gov/study/NCT01167881) | Efficacy and Safety of Empagliflozin (BI 10773) With Metformin in Patients With Type 2 Diabetes | Phase 3 | Completed | 1549 | 1245.28.91206 Boehringer Ingelheim Investigational Site · 1245.28.91202 Boehringer Ingelheim Investigational Site · 1245.28.91204 Boehringer Ingelheim Investigational Site and 10 more | 2010-08 – 2015-08 |
| [NCT00968812](https://clinicaltrials.gov/study/NCT00968812) | CANagliflozin Treatment And Trial Analysis-Sulfonylurea (CANTATA-SU) SGLT2 Add-on to Metformin Versus Glimepiride | Phase 3 | Completed | 1452 | Bangalore · Chennai · Coimbatore and 4 more | 2009-09 – 2013-01 |
| [NCT00318461](https://clinicaltrials.gov/study/NCT00318461) | To Compare the Effect of Liraglutide When Given Together With Metformin With the Effect of Metformin Given Alone and With the Effect of Glimepiride an… | Phase 3 | Completed | 1091 | Novo Nordisk Investigational Site | 2006-05 – 2008-11 |
| [NCT00318422](https://clinicaltrials.gov/study/NCT00318422) | Effect of Liraglutide on Blood Glucose Control in Subjects With Type 2 Diabetes | Phase 3 | Completed | 1041 | Novo Nordisk Investigational Site | 2006-05 – 2007-05 |
| [NCT00614120](https://clinicaltrials.gov/study/NCT00614120) | Effect of Liraglutide or Glimepiride Added to Metformin on Blood Glucose Control in Subjects With Type 2 Diabetes | Phase 3 | Completed | 929 | Novo Nordisk Investigational Site | 2008-01 – 2009-02 |
| [NCT01075282](https://clinicaltrials.gov/study/NCT01075282) | A Study in Participants With Type 2 Diabetes Mellitus (AWARD-2) | Phase 3 | Completed | 810 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-02 – 2012-11 |
| [NCT00839527](https://clinicaltrials.gov/study/NCT00839527) | A Study to Determine the Safety and Efficacy of Albiglutide in Subjects With Type 2 Diabetes | Phase 3 | Completed | 685 | GSK Investigational Site | 2009-02 – 2013-04 |
| [NCT00331851](https://clinicaltrials.gov/study/NCT00331851) | Effect of Liraglutide on Blood Glucose Control in Subjects With Type 2 Diabetes | Phase 3 | Completed | 584 | Novo Nordisk Investigational Site | 2006-05 – 2007-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 17 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-glimepiride-1 -->

## India Market Information

At least 20 licences were found, and the list may be partial. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved indication text.

<!-- review:begin in-lic-20261201p-glimepiride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All listed products are valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-glimepiride-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 15505 | Adride 4mg Tablet | Strip of 10 tablets | Valid |
| 16440 | Asoride 1mg Tablet | Strip of 10 tablets | Valid |
| 18287 | Ameto G Forte 3mg/1000mg Tablet | Strip of 15 tablets | Valid |
| 81192 | Ecoglim MV 2mg/500mg/0.2mg Tablet SR | Strip of 10 tablet sr | Valid |
| 97092 | Glim MP 2mg/500mg/15mg Tablet | Strip of 15 tablets | Valid |
| 98054 | GM 2mg/500mg Tablet | Strip of 10 tablets | Valid |
| 98481 | GM 1mg/500mg Tablet | Strip of 10 tablets | Valid |
| 99220 | Glenavon 2mg Tablet | Strip of 10 tablets | Valid |
| 100010 | Glimicord M 2 Forte Tablet | Strip of 10 tablets | Valid |
| 101960 | Glimipill M 1mg/500mg Tablet | Strip of 10 tablets | Valid |
| 102727 | Glimtec 2mg Tablet | Strip of 10 tablets | Valid |
| 117403 | Kyrambol M1 Tablet | Strip of 10 tablets | Valid |
| 134735 | Metsmall GV 2 Tablet SR | Strip of 10 tablet sr | Valid |
| 137046 | Metasens VG 2mg Tablet | Strip of 10 tablets | Valid |
| 161445 | Nuglim M Forte 4mg/1000mg Tablet | Strip of 10 tablets | Valid |
| 205817 | StayHappi Glimepiride+Metformin 1mg/500mg Tablet | Strip of 10 tablets | Valid |
| 208521 | Supride 2mg Tablet | Strip of 10 tablets | Valid |
| 234378 | Voglimac GM 1 HD Tablet | Strip of 10 tablets | Valid |
| 237045 | Voglow GM 1 Forte 1mg/1000mg/0.2mg Tablet SR | Strip of 10 tablet sr | Valid |
| 246540 | Zoryl M 1 Forte Tablet PR | Strip of 15 Tablet pr | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-glimepiride-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Glimepiride the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 14 |
| Pack and dosage form | strip of 10 tablet sr | 3 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Pack and dosage form | strip of 15 Tablet pr | 1 |
| Strength (first ingredient only, as recorded) | Glimepiride (2mg) | 9 |
| Strength (first ingredient only, as recorded) | Glimepiride (1mg) | 8 |
| Strength (first ingredient only, as recorded) | Glimepiride (4mg) | 2 |
| Strength (first ingredient only, as recorded) | Glimepiride (3mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-glimepiride-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** Contraindication links exist for kidney disease, liver disease, gallbladder disease, congestive heart failure, hypopituitarism and other pituitary hormone deficiencies, hypogonadotropic hypogonadism (including Kallmann syndrome), thymus gland disease, osteoporosis, postmenopausal osteoporosis and infectious disease.
- **Drug Interactions:** 599 interactions were recorded. Examples at moderate level include phenylephrine, acebutolol, acetazolamide, famotidine, ranitidine, ibuprofen, ketorolac, ethinylestradiol, hydrocortisone, hydrochlorothiazide, salbutamol, epinephrine, ethanol and albiglutide. Topical hydrocortisone and topical alclometasone are rated minor.

Please refer to the package insert for label warnings and contraindications, which were not available for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. No trials or publications study glimepiride in stiff person syndrome, and no plausible mechanism is established. Evidence level is L5. The other predicted diseases (focal stiff limb syndrome, opsismodysplasia, thiamine-responsive dysfunction syndrome, localized lipodystrophies and pancreatic agenesis) are also supported by no direct clinical evidence. For pancreatic agenesis, a secretagogue is biologically unlikely to work.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for safety screening
- Mechanism of action data
- A rationale linking glimepiride to GABAergic or autoimmune mechanisms, or preclinical data supporting one
- Any clinical or observational data in stiff person syndrome patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Glimepiride 3 Mg (glimepiride) prescribing information, Lifsa Drugs LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=51157849-7990-4a8b-ae50-eda1baf93cfa) |
| 2026-12-01 | "All listed products are valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

