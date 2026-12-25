---
layout: default
title: Tiotropium
parent: Model Prediction Only (L5)
nav_order: 839
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Tiotropium"
predicted_indications: ["respiratory malformation", "Rienhoff syndrome", "hyperlucent lung", "tracheal stenosis"]
description: "Tiotropium: predicted new indication Respiratory malformation (evidence level L5). In India: at least 20 listed products"
---

# Tiotropium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Tiotropium: Respiratory malformation
{: .text-alpha }

## One-Sentence Summary

Tiotropium is an inhaled long-acting anticholinergic bronchodilator that is already marketed in India.
The TxGNN model predicts it may be relevant to **respiratory malformation** (score 0.9995).
Only indirect support exists: **3 clinical trials** in cystic fibrosis and **5 publications** that do not study this condition directly.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Respiratory malformation |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tiotropium: "Tiotropium is a long-acting, antimuscarinic agent, which is often referred to as an anticholinergic. It has similar affinity to the subtypes of muscarinic receptors, M 1 to M 5. In the airways, it exhibits pharmacological effects through inhibition of M 3 -receptors at the smooth muscle leading to bronchodilation." ([DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9), label version 2025-11-10; accessed 2026-11-19.) Tiotropium belongs to the long-acting muscarinic antagonist (anticholinergic) class. These drugs relax airway smooth muscle and reduce airflow resistance when delivered by inhalation.

No direct mechanistic link to respiratory malformation was established. Respiratory malformations are structural defects, and bronchodilation would not be expected to correct them. At most it might ease secondary airflow limitation. The trials retrieved for this prediction were most likely matched through disease-ontology proximity, because they study other airway conditions.

The high score is therefore a computational signal only. It should not be read as evidence of clinical benefit.

## Clinical Trial Evidence

None of the trials below enrolled patients with respiratory malformation. All three studied tiotropium in cystic fibrosis, and their relevance to the predicted indication was graded as indirect.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01179347](https://clinicaltrials.gov/study/NCT01179347) | Phase 3 | Completed | 464 | Placebo-controlled trial of tiotropium 5 mcg once daily via Respimat for 12 weeks in cystic fibrosis, testing efficacy and safety |
| [NCT00737100](https://clinicaltrials.gov/study/NCT00737100) | Phase 2 | Completed | 510 | Placebo-controlled dose-finding study (2.5 mcg and 5 mcg) of tiotropium via Respimat for 12 weeks in cystic fibrosis, assessing lung function, safety and pharmacokinetics |
| [NCT02172534](https://clinicaltrials.gov/study/NCT02172534) | Phase 1 | Completed | 113 | Safety, tolerability and pharmacokinetics of single and multiple doses (28 days) in children and adolescents/adults with cystic fibrosis |

## Literature Evidence

None of these publications directly studies tiotropium in respiratory malformation.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31522031](https://pubmed.ncbi.nlm.nih.gov/31522031/) | 2019 | RCT | Respiratory Medicine | Tiotropium/olodaterol-induced lung deflation and its effect on cardiocirculatory responses to exercise in patients with chronic airway disease |
| [26229457](https://pubmed.ncbi.nlm.nih.gov/26229457/) | 2015 | Review | Int J Chron Obstruct Pulmon Dis | Role of dual bronchodilation (indacaterol-glycopyrronium) on patient-related outcomes and quality of life |
| [22608352](https://pubmed.ncbi.nlm.nih.gov/22608352/) | 2012 | Cohort | Respiratory Medicine | Nasal ciliary beating is depressed in subjects with chronic airway disease |
| [40850565](https://pubmed.ncbi.nlm.nih.gov/40850565/) | 2025 | Preclinical | Chemico-biological Interactions | Mechanisms of ventilatory dysfunction in mice exposed to an organophosphorus nerve agent, a cholinergic-pathway model |
| [33787023](https://pubmed.ncbi.nlm.nih.gov/33787023/) | 2021 | Case report | Rev Fac Cienc Med (Córdoba) | COVID-19 in a young patient with pectus excavatum, a chest-wall deformity |

<!-- review:begin in-lt-20261225-tiotropium-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tiotropium is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01126437](https://clinicaltrials.gov/study/NCT01126437) | Comparison of Tiotropium in the HandiHaler Versus the Respimat in Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 17183 | 205.452.91017 Boehringer Ingelheim Investigational Site · 205.452.91018 Boehringer Ingelheim Investigational Site · 205.452.91001 Boehringer Ingelheim Investigational Site and 12 more | 2010-05 – 2013-05 |
| [NCT02296138](https://clinicaltrials.gov/study/NCT02296138) | Comparing the Efficacy of Tiotropium + Olodaterol (5/5 µg) Fixed Dose Combination (FDC) Over Tiotropium 5µg in Reducing Moderate to Severe Exacerbatio… | Phase 3 | Completed | 7903 | 1237.19.91016 Boehringer Ingelheim Investigational Site · 1237.19.91013 Boehringer Ingelheim Investigational Site · 1237.19.91040 Boehringer Ingelheim Investigational Site and 25 more | 2015-01-13 – 2017-03-29 |
| [NCT00387088](https://clinicaltrials.gov/study/NCT00387088) | Tiotropium / Respimat One Year Study in COPD. | Phase 3 | Completed | 3991 | 205.372.91005 Boehringer Ingelheim Investigational Site · 205.372.91016 Boehringer Ingelheim Investigational Site · 205.372.91003 Boehringer Ingelheim Investigational Site and 14 more | 2006-09 |
| [NCT00845728](https://clinicaltrials.gov/study/NCT00845728) | Exacerbation Study | Phase 3 | Completed | 3439 | Novartis Investigative Site | 2009-03 – 2012-07 |
| [NCT01431274](https://clinicaltrials.gov/study/NCT01431274) | Tiotropium+Olodaterol Fixed Dose Combination (FDC) Versus Tiotropium and Olodaterol in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 2624 | 1237.5.91010 Boehringer Ingelheim Investigational Site · 1237.5.91002 Boehringer Ingelheim Investigational Site · 1237.5.91007 Boehringer Ingelheim Investigational Site and 6 more | 2011-09 – 2013-09 |
| [NCT01431287](https://clinicaltrials.gov/study/NCT01431287) | Tiotropium +Olodaterol Fixed Dose Combination (FDC) Versus Tiotropium and Olodaterol in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 2539 | 1237.6.91003 Boehringer Ingelheim Investigational Site · 1237.6.91011 Boehringer Ingelheim Investigational Site · 1237.6.91004 Boehringer Ingelheim Investigational Site and 5 more | 2011-09 – 2013-11 |
| [NCT01120691](https://clinicaltrials.gov/study/NCT01120691) | Effect of QVA149 Versus NVA237 and Tiotropium on Chronic Obstructive Pulmonary Disorder (COPD) Exacerbations | Phase 3 | Completed | 2224 | Novartis Investigative Site | 2010-04 – 2012-07 |
| [NCT00463567](https://clinicaltrials.gov/study/NCT00463567) | 26 Week Efficacy, Safety and Tolerability Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2/3 | Completed | 2059 | Novartis Investigator Site | 2007-04 – 2008-08 |
| [NCT03158311](https://clinicaltrials.gov/study/NCT03158311) | Study to Compare QVM149 and Free Triple Combination of Salmeterol/Fluticasone + Tiotropium | Phase 3 | Completed | 1426 | Novartis Investigative Site | 2018-02-05 – 2019-07-19 |
| [NCT01610037](https://clinicaltrials.gov/study/NCT01610037) | Comparison of Long-term Safety of the Combination Product QVA149A Against Placebo and Standard of Care Treatment in Chronic Obstructive Pulmonary Dise… | Phase 3 | Completed | 1215 | Novartis Investigative Site | 2012-10 – 2015-02 |
| [NCT00877383](https://clinicaltrials.gov/study/NCT00877383) | Efficacy and Safety of Indacaterol Plus Tiotropium Versus Tiotropium Alone in Patients With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 1142 | Novartis Investigator Site · Novartis Investigative Site | 2009-04 – 2010-02 |
| [NCT01172808](https://clinicaltrials.gov/study/NCT01172808) | Evaluation of Tiotropium 2.5 and 5 mcg Once Daily Delivered Via the Respimat® Inhaler Compared to Placebo and Salmeterol HydroFluoroAlkane (HFA) Meter… | Phase 3 | Completed | 1071 | 205.418.91008 Boehringer Ingelheim Investigational Site · 205.418.91005 Boehringer Ingelheim Investigational Site · 205.418.91004 Boehringer Ingelheim Investigational Site and 6 more | 2010-08 – 2012-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 18 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tiotropium-1 -->

## India Market Information

Tiotropium is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The list below may be partial, and the approved indication text is not recorded in the local data.

<!-- review:begin in-lic-20261201p-tiotropium-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Tiotropium is marketed in India as a single-ingredient product, and all licences in the compiled data are valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-tiotropium-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1735 | Aerotrop Inhalation | Strip of 15 capsules | Valid |
| 2361 | Aerotrop 18mcg Rotacap | Packet of 15 rotacaps | Valid |
| 3767 | Aerotrop 9mcg Inhaler | Packet of 1 Inhaler | Valid |
| 5075 | Alveotio 9 Inhaler | Bottle of 120 MDI Inhaler | Valid |
| 44457 | Cogvgard Inhaler | Box of 120 MDI Inhaler | Valid |
| 68375 | Divitrop 18mcg Inhaler | Packet of 120 MDI Inhaler | Valid |
| 69294 | Divitrop 9mcg Divicap | Packet of 15 capsules | Valid |
| 181908 | Pulmotrop Axacap | Bottle of 15 capsules | Valid |
| 183059 | Quikhale T 18mcg Capsule | Strip of 30 capsules | Valid |
| 206247 | Solbihale T Redicaps | Packet of 30 redicaps | Valid |
| 214862 | Tiova Inhaler | Packet of 200 MDI Inhaler | Valid |
| 215127 | Tiova Rotacap | Bottle of 30 rotacaps | Valid |
| 215189 | Tiate Transhaler | Packet of 180 MDI Transhaler | Valid |
| 215654 | Tiova Synchrobreathe Inhaler | Bottle of 120 MDI Inhaler | Valid |
| 216396 | Tiomist CFC Free 9mcg Inhaler | Packet of 120 MDI Inhaler | Valid |
| 216460 | Tiate 9mcg Transcaps | Bottle of 15 transcaps | Valid |
| 216792 | Tiomist Respicap | Strip of 15 respicaps | Valid |
| 217355 | Tiovert Inhaler | Packet of 200 MDI Inhaler | Valid |
| 220903 | Theehale Inhaler | Packet of 120 MDI Inhaler | Valid |
| 221156 | Tioprl Dpicaps | Bottle of 30 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-tiotropium-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tiotropium the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | packet of 120 MDI Inhaler | 3 |
| Pack and dosage form | packet of 200 MDI Inhaler | 2 |
| Pack and dosage form | bottle of 120 MDI Inhaler | 2 |
| Pack and dosage form | packet of 15 rotacaps | 1 |
| Pack and dosage form | bottle of 30 rotacaps | 1 |
| Pack and dosage form | box of 120 MDI Inhaler | 1 |
| Pack and dosage form | packet of 180 MDI Transhaler | 1 |
| Pack and dosage form | bottle of 15 transcaps | 1 |
| Pack and dosage form | Other items: 8 | 8 |
| Strength (first ingredient only, as recorded) | Tiotropium (9mcg) | 11 |
| Strength (first ingredient only, as recorded) | Tiotropium (18mcg) | 9 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tiotropium-1 -->

## Safety Considerations

- **Drug Interactions**: 430 interactions are recorded. The main ones are with other anticholinergic agents, which may add to tiotropium's effects. All are rated Moderate:
  - Hyoscyamine
  - Atropine
  - Glycopyrronium (including topical)
  - Clidinium
  - Dicyclomine
  - Trospium
  - Scopolamine
  - Methscopolamine
  - Propantheline
  - Mepenzolate

  Other moderate interactions are with eluxadoline, prucalopride and inhaled human insulin. Cimetidine is rated Minor.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No study has tested tiotropium in respiratory malformation, and a bronchodilator is not expected to correct a structural defect. The high score is a model prediction without supporting clinical data, so the evidence level is L5.

**To proceed, the following is needed:**
- Mechanistic data (MOA) and a plausible biological rationale for a structural airway disorder
- A clear definition of the target patient population, since respiratory malformation covers heterogeneous conditions
- Any clinical or observational data in patients with the target condition
- Package insert warnings and contraindications for a safety review

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available for this drug in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Spiriva Handihaler (tiotropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=820839ef-e53d-47e8-a3b9-d911ff92e6a9) |
| 2026-12-01 | "Tiotropium is marketed in India as a single-ingredient product, and all licences in the co" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

