---
layout: default
title: Insulin Lispro
parent: Model Prediction Only (L5)
nav_order: 439
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Insulin Lispro: predicted new indication Autoimmune oophoritis (evidence level L5). Approved use: Type 2 diabetes mellitus (also type 1 diabetes mellitus and diabetic…"
monitor_inn: "Insulin lispro"
predicted_indications: ["autoimmune oophoritis", "thiamine-responsive dysfunction syndrome", "classic stiff person syndrome", "focal stiff limb syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "pancreatic agenesis", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy"]
---

# Insulin Lispro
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

## Insulin Lispro: From Type 2 Diabetes Mellitus to Autoimmune Oophoritis
{: .text-alpha }

## One-Sentence Summary

Insulin lispro is a rapid-acting insulin analogue originally used to treat type 1 and type 2 diabetes mellitus, including diabetic ketoacidosis.
The TxGNN model predicts it may be effective for **autoimmune oophoritis**, but **no clinical trials and no publications** currently support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Type 2 diabetes mellitus (also type 1 diabetes mellitus and diabetic ketoacidosis) |
| Predicted New Indication | Autoimmune oophoritis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (14 of 14) – CDSCO approval status is not included in this data |
| Number of Listed Products | 14 (valid: 14) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for insulin lispro: "Regulation of glucose metabolism is the primary activity of insulins and insulin analogs, including insulin lispro products. Insulins lower blood glucose by stimulating peripheral glucose uptake by skeletal muscle and fat, and by inhibiting hepatic glucose production." ([DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0), label version 2026-09-03; accessed 2026-11-19.) Based on known information, insulin lispro is a rapid-acting insulin analogue, its efficacy in diabetes mellitus is well established, and mechanistically it acts through insulin signaling.

For autoimmune oophoritis, the only link is speculative. Insulin signaling operates in ovarian granulosa cells, and autoimmune endocrine conditions can overlap with type 1 diabetes. This is not a therapeutic rationale for insulin lispro. The high TxGNN score is a model prediction and should not be read as evidence of benefit.

Other high-ranking predictions show the same pattern. Several (thiamine-responsive dysfunction syndrome, pancreatic agenesis) mainly reflect diabetes management, which is an extension of the existing indication. Several others (stiff person syndrome spectrum) reflect shared anti-GAD autoimmunity with type 1 diabetes. Two (drug-induced localized lipodystrophy, pressure-induced localized lipoatrophy) likely reflect injection-site adverse effects of insulin and are not therapeutic signals. Opsismodysplasia has a pathway-level link through INPPL1 (SHIP2), a negative regulator of insulin signaling, but no evidence that insulin alters the skeletal phenotype.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for autoimmune oophoritis.

For the rank 7 prediction, pancreatic agenesis, one general review is available. It is indirect evidence only:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12150359](https://pubmed.ncbi.nlm.nih.gov/12150359/) | 2002 | Review | Journal of the American Pharmaceutical Association | Overview of insulin therapy in type 2 diabetes and practical aspects of starting it; does not address pancreatic agenesis directly |

<!-- review:begin in-lt-20261225-insulin_lispro-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Insulin Lispro is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00279201](https://clinicaltrials.gov/study/NCT00279201) | The DURABLE Trial: Evaluating the Durability of Starter Insulin Regimens in Patients With Type 2 Diabetes (IOOV) | Phase 4 | Completed | 2091 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2005-12 – 2009-11 |
| [NCT00191282](https://clinicaltrials.gov/study/NCT00191282) | Hyperglycemia and Cardiovascular Outcomes With Type 2 Diabetes | Phase 4 | Completed | 1116 | For additional information regarding investigative sites for this trial, please call 1-877-CTLILLY (1-877-285-4559, 1-317-651-4559), Monday-Friday, 9:00 AM to 5:00 PM Eastern Time (UTC/GMT - 5 hours, EST) or speak with your personal physician | 2002-10 – 2007-10 |
| [NCT01175824](https://clinicaltrials.gov/study/NCT01175824) | Comparison of the Efficacy and Safety of Two Insulin Intensification Strategies | Phase 4 | Completed | 478 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2011-04 – 2012-11 |
| [NCT00548808](https://clinicaltrials.gov/study/NCT00548808) | A Study for Type 2 Diabetic Patients | Phase 4 | Completed | 426 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2007-11 – 2009-08 |
| [NCT00664534](https://clinicaltrials.gov/study/NCT00664534) | Pre-Mix Insulin Lispro Treatment for Type 2 Diabetes Patients Who Consume a Light Breakfast | Phase 4 | Completed | 344 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-04 – 2010-11 |
| [NCT00191464](https://clinicaltrials.gov/study/NCT00191464) | Long-Term Effects of Insulin Plus Metformin Regimens on the Overall and Postprandial Glycemic Control of Patients With Type 2 Diabetes | Phase 4 | Completed | 320 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon-Fri from 9AM to 5PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2003-12 – 2005-09 |
| [NCT06370715](https://clinicaltrials.gov/study/NCT06370715) | A Study of LY900014 in Adult Participants With Type 2 Diabetes Mellitus in India | Phase 4 | Completed | 153 | Osmania Medical College & Hospital · King George Hospital, Visakhapatnam · Diabetes Research Centre and 9 more | 2024-04-18 – 2025-09-02 |
| [NCT03214367](https://clinicaltrials.gov/study/NCT03214367) | A Study of LY900014 in Participants With Type 1 Diabetes | Phase 3 | Completed | 1392 | For additional information regarding investigative sites for this trial, contact 1-888-545-5972 Mon - Fri, 9 AM to 4 PM or 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri, 9 AM to 5 PM Eastern Time or speak with your personal physician. · For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2017-07-17 – 2019-08-22 |
| [NCT03214380](https://clinicaltrials.gov/study/NCT03214380) | A Study of LY900014 Compared to Insulin Lispro in Participants With Type 2 Diabetes | Phase 3 | Completed | 933 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. · For additional information regarding investigative sites for this trial, contact 1-888-545-5972 Mon - Fri, 9 AM to 4 PM or 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri, 9 AM to 5 PM Eastern Time or speak with your personal physician. | 2017-07-14 – 2019-03-13 |
| [NCT05462756](https://clinicaltrials.gov/study/NCT05462756) | A Study of Insulin Efsitora Alfa (LY3209590) as a Weekly Basal Insulin Compared to Insulin Glargine in Adult Participants With Type 2 Diabetes on Mult… | Phase 3 | Completed | 730 | Life Care Hospital and Research Centre · Topiwala National Medical College & B. Y. L. Nair Charitable Hospital · BSES MG Hospital and 3 more | 2022-08-11 – 2024-02-27 |
| [NCT00976391](https://clinicaltrials.gov/study/NCT00976391) | A Study to Determine the Safety and Efficacy of Albiglutide Administered in Combination With Insulin Glargine | Phase 3 | Completed | 586 | GSK Investigational Site | 2009-09 – 2012-05 |
| [NCT00494013](https://clinicaltrials.gov/study/NCT00494013) | Comparison of Two Basal Insulins for Patients With Type 2 Diabetes (IOOY) | Phase 3 | Completed | 442 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2007-08 – 2008-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 14 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-insulin_lispro-1 -->

## India Market Information

The approved indication text is not recorded for these registrations.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72446 | Eglucent Mix 25 100IU/ml Suspension for Injection | Cartridge of 3 ml Suspension for Injection | Valid |
| 72485 | Eglucent Rapid 100IU/ml Solution for Injection | Cartridge of 3 ml Solution for Injection | Valid |
| 72518 | Eglucent Mix 50 100IU/ml Suspension for Injection | Cartridge of 3 ml Suspension for Injection | Valid |
| 72628 | Eglucent Mix 25 Kwikpen 100IU/ml | Pre-filled pen of 1 Suspension for Injection | Valid |
| 73299 | Eglucent Rapid 100IU/ml Kwikpen | Pre-filled pen of 3 ml Solution for Injection | Valid |
| 73707 | Eglucent Mix 50 Kwikpen 100IU/ml | Disposable pen of 1 Suspension for Injection | Valid |
| 74410 | Eglucent Kwikpen | Pre-filled pen of 1 Solution for Injection | Valid |
| 103700 | Humalog 100IU/ml Solution for Injection | Cartridge of 3 ml Solution for Injection | Valid |
| 103706 | Humalog Mix 25 100IU/ml Cartridge | Cartridge of 3 ml Injection | Valid |
| 103745 | Humalog Mix 50 100IU/ml Cartridge | Cartridge of 3 ml Suspension for Injection | Valid |
| 103754 | Humalog 100IU/ml Kwikpen | Disposable pen of 3 ml Solution for Injection | Valid |
| 103763 | Humalog Mix 25 Kwikpen 100IU/ml | Disposable pen of 3 ml Suspension for Injection | Valid |
| 103774 | Humalog Mix 50 Kwikpen 100IU/ml | Pre-filled pen of 3 ml Suspension for Injection | Valid |
| 104016 | Humalog 200IU/ml Kwikpen | Pre-filled pen of 3 ml Solution for Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. They are injectable only (cartridges and pens), in solution and premixed suspension forms.

<!-- review:begin in-lic-20261106-insulin_lispro-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 14 registrations are single-ingredient products and currently valid." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-insulin_lispro-1 -->

<!-- review:begin in-lf-20261225-insulin_lispro-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Insulin Lispro the data hold 14 product entries; entries not marked as discontinued: 14; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | cartridge of 3 ml Suspension for Injection | 3 |
| Pack and dosage form | cartridge of 3 ml Solution for Injection | 2 |
| Pack and dosage form | pre-filled pen of 3 ml Solution for Injection | 2 |
| Pack and dosage form | pre-filled pen of 1 Suspension for Injection | 1 |
| Pack and dosage form | pre-filled pen of 1 Solution for Injection | 1 |
| Pack and dosage form | pre-filled pen of 3 ml Suspension for Injection | 1 |
| Pack and dosage form | cartridge of 3 ml Injection | 1 |
| Pack and dosage form | disposable pen of 3 ml Solution for Injection | 1 |
| Pack and dosage form | Other items: 2 | 2 |
| Strength (first ingredient only, as recorded) | Insulin Lispro (25%) | 4 |
| Strength (first ingredient only, as recorded) | Insulin Lispro (50%) | 4 |
| Strength (first ingredient only, as recorded) | Insulin Lispro (100IU) | 3 |
| Strength (first ingredient only, as recorded) | Insulin Lispro (100IU/ml) | 2 |
| Strength (first ingredient only, as recorded) | Insulin Lispro (200IU) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 14 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-insulin_lispro-1 -->

## Safety Considerations

- **Drug Interactions**: The data compiled for this report list 352 known interactions. Most of those shown are moderate, with a few minor. Examples:
  - Moderate: metformin, alogliptin, albiglutide (additive glucose-lowering effects), epinephrine, salbutamol, formoterol, phenylephrine, pseudoephedrine, hydrocortisone, estradiol, ethinylestradiol, levonorgestrel, hydrochlorothiazide, acetazolamide, doxycycline, acebutolol, alpelisib, ethanol
  - Minor: topical hydrocortisone, topical alclometasone

Please refer to the package insert for warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for autoimmune oophoritis is supported only by a model score, with no clinical trials or literature, and the mechanistic link is speculative. Many of the other top predictions reflect existing diabetes care or injection-site adverse effects rather than new therapeutic opportunities.

**To proceed, the following is needed:**
- Package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Preclinical or clinical evidence linking insulin lispro to autoimmune oophoritis
- Assessment of route compatibility and similarity to the original indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient products and" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Admelog (insulin lispro) prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=12ec9e3f-e2ac-43a1-b334-8b6538cf2bb0) |
| 2026-12-25 | Registration facts for India (counted over 14 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

