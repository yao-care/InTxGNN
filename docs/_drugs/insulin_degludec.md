---
layout: default
title: Insulin Degludec
parent: Model Prediction Only (L5)
nav_order: 435
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Insulin degludec"
predicted_indications: ["autoimmune oophoritis", "opsismodysplasia", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome"]
description: "Insulin Degludec: predicted new indication Autoimmune oophoritis (evidence level L5). In India: 4 listed products (4 not discontinued)"
---

# Insulin Degludec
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

## Insulin Degludec: Autoimmune oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin degludec is an ultra-long-acting basal insulin analogue, originally used to treat diabetes mellitus and diabetic ketoacidosis.
This is effectively an on-label use rather than true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin degludec: "The primary activity of insulin, including TRESIBA, is regulation of glucose metabolism. Insulin and its analogs lower blood glucose by stimulating peripheral glucose uptake, especially by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17), label version 2024-02-22; accessed 2026-11-19.) Based on known information, insulin degludec is a long-acting basal insulin analogue that replaces deficient endogenous insulin by activating the insulin receptor. Its half-life is about 25 hours and its duration of action exceeds 42 hours, giving a flat, stable glucose-lowering profile.

Type 1 diabetes is the core indication for insulin therapy, because people with this condition cannot produce enough insulin. The original indication (diabetes mellitus) already covers it, so the high TxGNN score is consistent with the established mechanism. Degludec has also been studied directly in type 1 diabetes in switching studies, pregnancy, exercise and paediatric populations.

Other predicted indications (autoimmune oophoritis, opsismodysplasia, thiamine-responsive dysfunction syndrome, focal stiff limb syndrome, classic stiff person syndrome) have no clinical trials or literature.

## Clinical Trial Evidence

The data include 40 trials. The most relevant are listed below, with completed Phase 3 trials and trials that use degludec directly prioritised.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02034513](https://clinicaltrials.gov/study/NCT02034513) | Phase 3 | Completed | 501 | SWITCH 1: degludec vs insulin glargine, both with insulin aspart, double-blind crossover in type 1 diabetes |
| [NCT05463744](https://clinicaltrials.gov/study/NCT05463744) | Phase 3 | Completed | 692 | Weekly insulin efsitora alfa vs degludec in type 1 diabetes on multiple daily injections |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Phase 3 | Completed | 1108 | Faster-acting insulin aspart vs NovoRapid, both with degludec, in adults with type 1 diabetes |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Phase 3 | Completed | 834 | Faster-acting insulin aspart vs NovoRapid, both with degludec, in children and adolescents |
| [NCT01835431](https://clinicaltrials.gov/study/NCT01835431) | Phase 3 | Completed | 362 | Degludec/aspart once daily vs insulin detemir in children and adolescents with type 1 diabetes |
| [NCT00978627](https://clinicaltrials.gov/study/NCT00978627) | Phase 3 | Completed | 548 | Degludec/aspart plus aspart vs detemir plus aspart in type 1 diabetes (BOOST T1) |
| [NCT03952130](https://clinicaltrials.gov/study/NCT03952130) | Phase 3 | Completed | 354 | LY900014 vs insulin lispro with glargine or degludec as basal insulin (indirect evidence for degludec) |
| [NCT01569841](https://clinicaltrials.gov/study/NCT01569841) | Phase 3 | Completed | 24 | Degludec vs glargine on glycaemic control using continuous glucose monitoring |
| [NCT04075513](https://clinicaltrials.gov/study/NCT04075513) | Phase 4 | Completed | 343 | Glargine 300 U/ml vs degludec 100 U/ml on glycaemic control and variability with continuous glucose monitoring |
| [NCT00612040](https://clinicaltrials.gov/study/NCT00612040) | Phase 2 | Completed | 178 | Two degludec formulations vs glargine in a basal/bolus regimen in type 1 diabetes |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36623517](https://pubmed.ncbi.nlm.nih.gov/36623517/) | 2023 | RCT | Lancet Diabetes Endocrinol | EXPECT: degludec vs detemir, both with aspart, in pregnant women with type 1 diabetes (non-inferiority) |
| [37863084](https://pubmed.ncbi.nlm.nih.gov/37863084/) | 2023 | RCT | Lancet | ONWARDS 6: once-weekly icodec vs once-daily degludec in adults with type 1 diabetes |
| [39270686](https://pubmed.ncbi.nlm.nih.gov/39270686/) | 2024 | RCT | Lancet | QWINT-5: once-weekly efsitora alfa vs degludec in adults with type 1 diabetes (non-inferiority) |
| [40903851](https://pubmed.ncbi.nlm.nih.gov/40903851/) | 2025 | RCT | Diabetes Obes Metab | Early degludec added to intravenous insulin infusion in diabetic ketoacidosis management |
| [36763996](https://pubmed.ncbi.nlm.nih.gov/36763996/) | 2022 | Systematic review / meta-analysis | Clin Ther | Efficacy and tolerability of degludec vs other long-acting basal analogues in type 1 and type 2 diabetes |
| [33662147](https://pubmed.ncbi.nlm.nih.gov/33662147/) | 2021 | Systematic review | Cochrane Database Syst Rev | (Ultra-)long-acting insulin analogues for type 1 diabetes |
| [35476308](https://pubmed.ncbi.nlm.nih.gov/35476308/) | 2022 | Systematic review | Int J Clin Pharm | Indirect comparison of degludec U100 vs glargine U300 in type 1 diabetes: safety, efficacy and cost-effectiveness |
| [29477399](https://pubmed.ncbi.nlm.nih.gov/29477399/) | 2018 | Systematic review / network meta-analysis | Value Health | Relative efficacy and safety of basal insulin regimens in adults with type 1 diabetes |
| [35147781](https://pubmed.ncbi.nlm.nih.gov/35147781/) | 2022 | Real-world study | Acta Diabetol | Pregnancy outcomes in women with type 1 diabetes using degludec vs other long-acting analogues |
| [23620200](https://pubmed.ncbi.nlm.nih.gov/23620200/) | 2013 | Review | Drugs | Review of degludec and degludec/aspart: flat, stable profile with lower day-to-day variability than glargine |

<!-- review:begin in-lt-20261225-insulin_degludec-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Insulin Degludec is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07599891](https://clinicaltrials.gov/study/NCT07599891) | Comparing the Safety and Efficacy of Insulin GLARGINE and DEGLUDEC in Glucocorticoid Induced HYPERGLYCEMIA in Hospitalized Patients". | Phase 4 | Completed | 79 | Max Institute of Medical Education | 2023-09-01 – 2025-03-31 |
| [NCT01959529](https://clinicaltrials.gov/study/NCT01959529) | A Trial Comparing Cardiovascular Safety of Insulin Degludec Versus Insulin Glargine in Subjects With Type 2 Diabetes at High Risk of Cardiovascular Ev… | Phase 3 | Completed | 7637 | Novo Nordisk Investigational Site | 2013-10-29 – 2016-10-16 |
| [NCT01336023](https://clinicaltrials.gov/study/NCT01336023) | Dual Action of Liraglutide and Insulin Degludec in Type 2 Diabetes: A Trial Comparing the Efficacy and Safety of Insulin Degludec/Liraglutide, Insulin… | Phase 3 | Completed | 1663 | Novo Nordisk Investigational Site | 2011-05-23 – 2012-11-22 |
| [NCT03214367](https://clinicaltrials.gov/study/NCT03214367) | A Study of LY900014 in Participants With Type 1 Diabetes | Phase 3 | Completed | 1392 | For additional information regarding investigative sites for this trial, contact 1-888-545-5972 Mon - Fri, 9 AM to 4 PM or 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri, 9 AM to 5 PM Eastern Time or speak with your personal physician. · For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2017-07-17 – 2019-08-22 |
| [NCT02500706](https://clinicaltrials.gov/study/NCT02500706) | Efficacy and Safety of Faster-acting Insulin Aspart Compared to NovoRapid® Both in Combination With Insulin Degludec in Adults With Type 1 Diabetes | Phase 3 | Completed | 1108 | Novo Nordisk Investigational Site | 2016-05-04 – 2017-08-16 |
| [NCT02501161](https://clinicaltrials.gov/study/NCT02501161) | A 104 Week Clinical Trial Comparing Long Term Glycaemic Control of Insulin Degludec/Liraglutide (IDegLira) Versus Insulin Glargine Therapy in Subjects… | Phase 3 | Completed | 1012 | Novo Nordisk Investigational Site | 2016-01-31 – 2018-10-03 |
| [NCT03214380](https://clinicaltrials.gov/study/NCT03214380) | A Study of LY900014 Compared to Insulin Lispro in Participants With Type 2 Diabetes | Phase 3 | Completed | 933 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. · For additional information regarding investigative sites for this trial, contact 1-888-545-5972 Mon - Fri, 9 AM to 4 PM or 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri, 9 AM to 5 PM Eastern Time or speak with your personal physician. | 2017-07-14 – 2019-03-13 |
| [NCT02670915](https://clinicaltrials.gov/study/NCT02670915) | Efficacy and Safety of Faster-acting Insulin Aspart Compared to NovoRapid® Both in Combination With Insulin Degludec in Children and Adolescents With… | Phase 3 | Completed | 834 | Novo Nordisk Investigational Site | 2016-05-04 – 2018-03-03 |
| [NCT01006291](https://clinicaltrials.gov/study/NCT01006291) | Comparison of NN1250 With Insulin Glargine in Type 2 Diabetes | Phase 3 | Completed | 687 | Novo Nordisk Investigational Site | 2009-11 – 2010-09 |
| [NCT04848480](https://clinicaltrials.gov/study/NCT04848480) | A Research Study to Compare a New Weekly Insulin, Insulin Icodec, and an Available Daily Insulin, Insulin Degludec, Both in Combination With Mealtime… | Phase 3 | Completed | 582 | Diacare diabetes Hormonal Clinic · Calicut Medical College · All India Institute of Medical Sciences and 5 more | 2021-04-30 – 2022-12-02 |
| [NCT02906917](https://clinicaltrials.gov/study/NCT02906917) | A 38 Week Trial Comparing Effect and Safety of Insulin Degludec/Insulin Aspart vs. Insulin Glargine Plus Insulin Aspart in Subjects With Type 2 Diabet… | Phase 3 | Completed | 532 | Novo Nordisk Investigational Site | 2016-09-20 – 2017-12-24 |
| [NCT01045707](https://clinicaltrials.gov/study/NCT01045707) | Comparison of NN5401 Versus Insulin Glargine, Both Combined With Metformin Treatment, in Subjects With Type 2 Diabetes | Phase 3 | Completed | 530 | Novo Nordisk Investigational Site | 2010-01 – 2010-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 23 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-insulin_degludec-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 184148 | Ryzodeg 100IU/ml Penfill | Penfill of 3 ml Solution for Injection | Valid |
| 184174 | Ryzodeg 100IU/ml Flextouch | Pre-filled pen of 3 ml Solution for Injection | Valid |
| 214868 | Tresiba 100 Units/ml Penfill | Penfill of 3 ml Solution for Injection | Valid |
| 214903 | Tresiba 100IU/ml Flextouch | Pre-filled pen of 3 ml Solution for Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, insulin degludec is recorded as Tresiba and Ryzodeg products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-insulin_degludec-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four registrations are valid, single-ingredient products from Novo Nordisk India Pvt Ltd." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-insulin_degludec-1 -->

<!-- review:begin in-lf-20261225-insulin_degludec-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Insulin Degludec the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | pre-filled pen of 3 ml Solution for Injection | 2 |
| Pack and dosage form | penfill of 3 ml Solution for Injection | 2 |
| Strength (first ingredient only, as recorded) | Insulin Degludec (2.56mg) | 1 |
| Strength (first ingredient only, as recorded) | Insulin Degludec (100IU) | 1 |
| Strength (first ingredient only, as recorded) | Insulin Degludec (100IU/ml) | 1 |
| Strength (first ingredient only, as recorded) | Insulin Degludec (2.56mg/1ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-insulin_degludec-1 -->

## Safety Considerations

- **Drug Interactions**: 351 interactions were recorded. Most listed examples are moderate:
  - Other glucose-lowering drugs: metformin, pioglitazone, alogliptin, albiglutide (additive hypoglycaemia risk is the likely concern)
  - Beta-agonists and sympathomimetics: salbutamol, formoterol, epinephrine, phenylephrine, pseudoephedrine
  - Corticosteroids, hormones and others: hydrocortisone, estradiol, levonorgestrel, norethisterone, hydrochlorothiazide, doxycycline, ethanol, acebutolol, alpelisib
  - Topical hydrocortisone and topical alclometasone are rated minor.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several completed Phase 3 RCTs and multiple systematic reviews support degludec in type 1 diabetes, and the product is already marketed in India. Because this is on-label use, the question is mainly confirmation and safety management, not new efficacy.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator, which are currently missing and block safety screening
- Detailed mechanism of action data, to complete the mechanistic analysis
- A hypoglycaemia monitoring plan, with attention to interactions with other glucose-lowering drugs
- Approved indication wording for the four Indian registrations, to confirm type 1 diabetes is explicitly covered

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tresiba (insulin degludec) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8ccd2f4-6ba9-4839-87f8-4742dc9b1c17) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

