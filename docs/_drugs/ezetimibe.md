---
layout: default
title: Ezetimibe
parent: Model Prediction Only (L5)
nav_order: 336
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Ezetimibe"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
description: "Ezetimibe: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). In India: at least 20 listed products"
---

# Ezetimibe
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

## Ezetimibe: Cholesterol-ester transfer protein deficiency
{: .text-alpha }

## One-Sentence Summary

Ezetimibe is a cholesterol absorption inhibitor, originally used to treat hyperlipidemia, familial hyperlipidemia, homozygous familial hypercholesterolemia and sitosterolemia.
This prediction is essentially an on-label or closely related use, so it has low novelty as a true repurposing candidate.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9909 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

Ezetimibe inhibits NPC1L1-mediated intestinal cholesterol absorption, which lowers LDL-C and apolipoprotein B. According to the Mechanism of Action section of the US FDA-approved prescribing information for ezetimibe: "Ezetimibe reduces blood cholesterol by inhibiting the absorption of cholesterol by the small intestine. The molecular target of ezetimibe has been shown to be the sterol transporter, Niemann-Pick C1-Like 1 (NPC1L1), which is involved in the intestinal uptake of cholesterol and phytosterols." ([DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9), label version 2026-10-08; accessed 2026-11-19.) This mechanism is well established for its approved use in hyperlipidemia.

Hyperlipoproteinemia is a closely related lipid disorder to the original indications. The mechanism that lowers cholesterol in hyperlipidemia applies directly, so this prediction is better seen as an extension within the same disease family than as a new therapeutic area. The label scope should be checked before it is counted as repurposing.

Other predictions from the model:
- Heterozygous and paediatric populations are the main extension. Ezetimibe gives additive LDL-C lowering with statins in patients with LDL receptor defects.
- One preclinical mouse report links NPC1L1 deficiency to altered FGF15 and bile acid pool. There are no human data for this ultra-rare condition. Status: Research Question.
- **Cholesterol-ester transfer protein deficiency (0.9909, L5)**: Not supported. This condition raises HDL-C and does not mainly need LDL lowering. The retrieved literature does not evaluate ezetimibe. Status: Hold.

## Clinical Trial Evidence

The table lists the most relevant trials for hyperlipoproteinemia.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00753883](https://clinicaltrials.gov/study/NCT00753883) | Phase 4 | Completed | 40 | Open-label randomized comparison of ezetimibe added to a statin versus statin alone for LDL lowering in hypercholesterolemia |
| [NCT03847506](https://clinicaltrials.gov/study/NCT03847506) | Phase 4 | Completed | 127 | Double-blind trial of ezetimibe/rosuvastatin plus candesartan/amlodipine in hypertension with hyperlipidemia |
| [NCT00092833](https://clinicaltrials.gov/study/NCT00092833) | Phase 3 | Terminated | 49 | Open-label treatment-use study of ezetimibe 10 mg/day in homozygous FH or sitosterolemia |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | Completed | 50 | Ezetimibe added to atorvastatin or simvastatin in homozygous FH |
| [NCT01984424](https://clinicaltrials.gov/study/NCT01984424) | Phase 3 | Completed | 511 | Evolocumab versus ezetimibe in statin-intolerant patients (ezetimibe as comparator, indirect evidence) |
| [NCT00271817](https://clinicaltrials.gov/study/NCT00271817) | Phase 3 | Completed | 1220 | Ezetimibe/simvastatin plus extended-release niacin in type IIa/IIb hyperlipidemia |
| [NCT00092573](https://clinicaltrials.gov/study/NCT00092573) | Phase 3 | Completed | 576 | Fenofibrate plus ezetimibe in mixed hyperlipidemia |
| [NCT00093899](https://clinicaltrials.gov/study/NCT00093899) | Phase 3 | Completed | 611 | Ezetimibe/simvastatin plus fenofibrate in mixed hyperlipidemia |
| [NCT00705211](https://clinicaltrials.gov/study/NCT00705211) | N/A | Completed | 1794 | 52-week post-marketing surveillance of Zetia in Japan, supporting long-term safety |
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) | Phase 3 | Completed | 720 | ENHANCE: ezetimibe plus high-dose simvastatin versus simvastatin alone in heterozygous FH |

Note: the withdrawn trial NCT06789432 (0 participants) provides no evidence.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40347969](https://pubmed.ncbi.nlm.nih.gov/40347969/) | 2025 | RCT (phase 3) | Lancet | TANDEM: obicetrapib/ezetimibe fixed-dose combination for LDL-C reduction |
| [41206969](https://pubmed.ncbi.nlm.nih.gov/41206969/) | 2026 | RCT | JAMA | Oral PCSK9 inhibitor enlicitide in heterozygous FH |
| [25282519](https://pubmed.ncbi.nlm.nih.gov/25282519/) | 2015 | RCT | Lancet | RUTHERFORD-2: evolocumab in heterozygous FH despite statin with or without ezetimibe |
| [37850379](https://pubmed.ncbi.nlm.nih.gov/37850379/) | 2024 | RCT | Circulation | ORION-5: inclisiran in homozygous FH |
| [40682836](https://pubmed.ncbi.nlm.nih.gov/40682836/) | 2025 | Review | Mol Med Rep | Advances in drugs targeting hyperlipidemia |
| [33766264](https://pubmed.ncbi.nlm.nih.gov/33766264/) | 2021 | Review | J Am Coll Cardiol | New and emerging LDL-C and apoB lowering therapies on top of statins, ezetimibe and PCSK9 inhibitors |
| [30702994](https://pubmed.ncbi.nlm.nih.gov/30702994/) | 2019 | Review | Circ Res | Overview of cholesterol-lowering agents |
| [35593194](https://pubmed.ncbi.nlm.nih.gov/35593194/) | 2022 | Review | J Cardiovasc Pharmacol Ther | Comprehensive review of PCSK9 inhibitors |
| [35101175](https://pubmed.ncbi.nlm.nih.gov/35101175/) | 2022 | Cohort | Lancet | Worldwide retrospective cohort of homozygous FH |
| [38599725](https://pubmed.ncbi.nlm.nih.gov/38599725/) | 2024 | Review | Indian Heart J | Familial hypercholesterolemia, including its burden in India |

Most of these studies concern other lipid-lowering agents in which ezetimibe is a comparator or background therapy, so they support the disease setting more than ezetimibe itself.

<!-- review:begin in-lt-20261225-ezetimibe-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ezetimibe is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02715726](https://clinicaltrials.gov/study/NCT02715726) | Evaluation of Alirocumab Versus Ezetimibe on Top of Statin in Asia in High Cardiovascular Risk Patients With Hypercholesterolemia | Phase 3 | Completed | 615 | Investigational Site Number 3560017 · Investigational Site Number 3560001 · Investigational Site Number 3560003 and 14 more | 2016-07-27 – 2018-08-06 |
| [NCT06317051](https://clinicaltrials.gov/study/NCT06317051) | Optimising Metabolic Management for People With Human Immunodeficiency Virus (HIV) on Integrase Based Antiretroviral Therapy (ART) | Phase 3 | Active Not Recruiting | 300 | CART-CRS | 2024-12-16 – 2027-12 |
| [NCT01597700](https://clinicaltrials.gov/study/NCT01597700) | Acotral® Versus Zetia® Ezetimibe Bioequivalance Study. | Phase 1 | Completed | 52 | GSK Investigational Site | 2012-01-13 – 2012-01-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ezetimibe-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72353 | Ezedoc 10 Tablet | Strip of 10 tablets | Valid |
| 72585 | Ezetib 10mg Tablet | Strip of 10 tablets | Valid |
| 73284 | Ezetimide 10mg Tablet | Strip of 10 tablets | Valid |
| 73458 | Ezechol 10mg Tablet | Strip of 10 tablets | Valid |
| 73905 | Ezitrol 10mg Tablet | Strip of 10 tablets | Valid |
| 75189 | Ezedoc 5mg Tablet | Strip of 10 tablets | Valid |
| 75342 | Ezentib 10 Tablet | Strip of 10 tablets | Valid |
| 75383 | Ezee 10mg Tablet | Strip of 10 tablets | Valid |
| 75507 | Etimibe 10mg Tablet | Strip of 10 tablets | Valid |
| 75580 | Ezlip 10mg Tablet | Strip of 10 tablets | Valid |
| 76024 | Ezibloc 10mg Tablet | Strip of 10 tablets | Valid |
| 77216 | Ezta 10mg Tablet | Strip of 10 tablets | Valid |
| 77577 | Ezzitry 10mg Tablet | Strip of 10 tablets | Valid |
| 78059 | Ezee Fresh Capsule | Strip of 10 capsules | Valid |
| 134773 | Mibe 10mg Tablet | Strip of 10 tablets | Valid |
| 247215 | Zeteze 10mg Tablet | Strip of 10 tablets | Valid |
| 248002 | Zetiheal 10mg Tablet | Strip of 10 tablets | Valid |
| 248699 | Zetimax 10mg Tablet | Strip of 10 tablets | Valid |
| 249491 | Zetica 10mg Tablet | Strip of 10 tablets | Valid |
| 249787 | Zeticure 10 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The recorded products are oral (tablets, plus a capsule product). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-ezetimibe-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations in total, all oral (tablets, plus one capsule product)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-ezetimibe-1 -->

<!-- review:begin in-lf-20261225-ezetimibe-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ezetimibe the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 19 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Strength (first ingredient only, as recorded) | Ezetimibe (10mg) | 19 |
| Strength (first ingredient only, as recorded) | Ezetimibe (5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ezetimibe-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: pancreatitis, liver disease, gallbladder disease, myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, substance abuse/dependence, rhabdomyolysis, nodular fasciitis.
- **Drug Interactions**: 171 interactions were identified. Those rated Moderate are chenodeoxycholic acid, eluxadoline, rosuvastatin and simvastatin. Others, such as calcitriol, pantoprazole, glimepiride, metformin, omeprazole and morphine, have no severity rating.

Please refer to the package insert for warnings and contraindications, since label text was not available for this report.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Ezetimibe has multiple completed Phase 3 trials and a long post-marketing record in lipid disorders, and the predicted indication is a close relative of its approved uses. Because this is largely on-label, novelty is low, and the evidence is strongest for combination use with statins.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indication text for the Indian registrations (currently missing, and a blocking gap for safety screening)
- Confirmation of whether hyperlipoproteinemia is already covered by the approved label
- Detailed mechanism of action data
- Monitoring plan for liver and muscle safety, especially when combined with statins
- Review of the interaction profile for commonly co-prescribed drugs
- The other predictions (CYP7A1 deficiency, CETP deficiency) should not advance: the first stays a research question, and the second should be held

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data are not available in the data compiled for this report, but t" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ezetimibe prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c37c695b-fb40-423c-9b73-d1aa58a34db9) |
| 2026-12-01 | "There are 20 valid single-ingredient registrations in total, all oral (tablets, plus one c" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

