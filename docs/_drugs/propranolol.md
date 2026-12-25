---
layout: default
title: Propranolol
parent: Model Prediction Only (L5)
nav_order: 708
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Propranolol"
predicted_indications: ["distal myopathy, Tateyama type", "congenital myopathy with excess of thin filaments", "chondroma", "cirrhotic cardiomyopathy"]
description: "Propranolol: predicted new indication Distal myopathy, Tateyama type (evidence level L5). In India: at least 20 listed products"
---

# Propranolol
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

## Propranolol: Distal myopathy, Tateyama type
{: .text-alpha }

## One-Sentence Summary

Propranolol is a non-selective beta-blocker, originally used for hypertension, atrial fibrillation, hypertrophic cardiomyopathy and infantile hemangioma.
The TxGNN model predicts it may be effective for **distal myopathy, Tateyama type**, but there are **no clinical trials** and **no publications** supporting this prediction, so it rests on the model score alone.
The report also covers two better-supported alternatives from the same prediction list: **cirrhotic cardiomyopathy** (3 publications) and **cardiomyopathy** (19 publications).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Distal myopathy, Tateyama type |
| TxGNN Prediction Score | 0.9940 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for propranolol: "The mechanism of the antihypertensive effect of propranolol has not been established. Among factors that contribute to the antihypertensive action are: decreased cardiac output, inhibition of renin release by the kidneys, and diminution of tonic sympathetic nerve outflow from vasomotor centers in the brain." ([DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade), label version 2026-08-27; accessed 2026-11-19.) Propranolol is a non-selective beta-blocker (it blocks beta-1 and beta-2 receptors) whose efficacy in cardiovascular conditions such as hypertension, arrhythmia and hypertrophic cardiomyopathy is well established.

For the top-ranked prediction, **no mechanistic link is supported by the data compiled for this report**. Tateyama-type distal myopathy is a rare skeletal muscle disorder, and there is no known pathway by which beta-adrenergic blockade would address its pathology. The high score (0.994) is a model output only. Notably, the knowledge graph lists myopathy and skeletal muscle disease among propranolol's contraindications, which argues against this prediction.

The other predictions differ in plausibility:
- **Congenital myopathy with excess of thin filaments** (score 0.9930): no mechanistic link, no trials, no literature.
- However, this athlete's-heart phenotype is a physiological adaptation usually managed by detraining, and no studies were found.
- **Chondroma** (0.9914): no clear link, no evidence.
- **Cirrhotic cardiomyopathy** (0.9912): propranolol is widely used in cirrhosis for portal hypertension, and one 2024 report suggests it can correct prolonged QT intervals. Other work shows blunted cardiovascular effects in severe disease and possible harm to circulatory and renal function in refractory ascites, so benefit and risk both depend on disease stage.
- **Cardiomyopathy** (0.9912): this overlaps largely with the existing hypertrophic cardiomyopathy indication, and beta-blockade has different considerations in other forms, such as systolic dysfunction.

---

## Clinical Trial Evidence

Currently no related clinical trials registered, for the top-ranked prediction or for any of the other five predictions.

---

## Literature Evidence

**Top-ranked prediction (distal myopathy, Tateyama type):** Currently no related literature available.

**Cirrhotic cardiomyopathy (rank 5)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38738176](https://pubmed.ncbi.nlm.nih.gov/38738176/) | 2024 | Clinical study | Front Pharmacol | Propranolol may correct prolonged QT intervals, which are common in cirrhosis |
| [35763518](https://pubmed.ncbi.nlm.nih.gov/35763518/) | 2022 | Clinical study | PLoS One | Real-time propranolol infusion studied across degrees of cirrhosis severity; cardiovascular effects of beta-blockers were blunted in more severe disease |
| [32446716](https://pubmed.ncbi.nlm.nih.gov/32446716/) | 2020 | Clinical study | J Hepatol | Non-selective beta-blockers impaired circulatory homeostasis and renal function in refractory ascites |

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [6686544](https://pubmed.ncbi.nlm.nih.gov/6686544/) | 1983 | Clinical hemodynamic study | Eur Heart J | Effects of propranolol and verapamil on diastolic stiffness in hypertrophic cardiomyopathy |
| [7200796](https://pubmed.ncbi.nlm.nih.gov/7200796/) | 1982 | Clinical hemodynamic study | Br Heart J | Nifedipine plus propranolol appeared superior to nifedipine alone in 12 patients with hypertrophic obstructive cardiomyopathy |
| [7191199](https://pubmed.ncbi.nlm.nih.gov/7191199/) | 1980 | Clinical study | Am J Cardiol | Propranolol and arrhythmia in hypertrophic cardiomyopathy |
| [1611637](https://pubmed.ncbi.nlm.nih.gov/1611637/) | 1992 | Clinical study | Cardiology | Propranolol and disopyramide effects on left ventricular function at rest and during exercise in hypertrophic cardiomyopathy |
| [7192151](https://pubmed.ncbi.nlm.nih.gov/7192151/) | 1980 | Clinical study | Br Heart J | Propranolol effects on myocardial oxygen consumption and haemodynamics in hypertrophic obstructive cardiomyopathy |
| [28431779](https://pubmed.ncbi.nlm.nih.gov/28431779/) | 2017 | Drug monograph/Review | Profiles Drug Subst Excip Relat Methodol | Propranolol is a non-cardioselective beta-blocker used in hypertension, arrhythmias and hypertrophic cardiomyopathy |

Most of the cardiomyopathy literature concerns hypertrophic cardiomyopathy, which is already an established indication, and part of it consists of generic drug monographs. It therefore adds little new evidence.

---

<!-- review:begin in-lt-20261225-propranolol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Propranolol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02649335](https://clinicaltrials.gov/study/NCT02649335) | To Study the Effect of Nonselective Beta Blockers in Advanced Stage Liver Disease With Ascites | Phase 3 | Completed | 190 | Department of Hepatology,Postgraduate Institute of Medical Education and Research | 2015-07-01 – 2016-12-30 |
| [NCT01000779](https://clinicaltrials.gov/study/NCT01000779) | Comparison of Endoscopic Variceal Ligation (EVL) With Propranolol in Non Cirrhotic Portal Hypertension (NCPH) | Phase 3 | Completed | 100 | Department of Gastroenterology, GB Pant Hospital, | 2005-01 – 2009-10 |
| [NCT03237637](https://clinicaltrials.gov/study/NCT03237637) | Comparative Study to Evaluate the Effectiveness of Atenolol and Propranolol in the Treatment of Infantile Hemangiomas | Phase 3 | Unknown | 60 | PGIMER | 2017-03-24 – 2018-12 |
| [NCT01134692](https://clinicaltrials.gov/study/NCT01134692) | Probiotics for Portal Hypertension | Phase 3 | Unknown | – | GB Pant hospital | – |
| [NCT00766805](https://clinicaltrials.gov/study/NCT00766805) | Endoscopic Variceal Ligation (EVL)+ Drugs Versus Endoscopic Variceal Ligation (EVL) Alone For Secondary Prophylaxis | N/A | Completed | 177 | Department of Gastroenterology, G B Pant Hospital | 2002-10 – 2007-06 |
| [NCT00772057](https://clinicaltrials.gov/study/NCT00772057) | Beta-blockers for Prevention Of Growth Of Small Esophageal Varices In Cirrhosis: An Randomized Controlled Trial (RCT) | N/A | Completed | 164 | Department of Gastroenterology, G B Pant Hospital | 2004-10 – 2008-10 |
| [NCT04208776](https://clinicaltrials.gov/study/NCT04208776) | Efficacy of Combination of Midodrine With Propranolol in Preventing First Bleed in Decompensated Cirrhotics With Severe Ascites. | N/A | Completed | 140 | Institute of Liver and Biliary Sciences | 2020-02-04 – 2021-12-31 |
| [NCT00905996](https://clinicaltrials.gov/study/NCT00905996) | Primary Prophylaxis of Gastric Varix Bleed | N/A | Completed | 74 | Shiv K Sarin | 2006-08 – 2009-01 |
| [NCT00888784](https://clinicaltrials.gov/study/NCT00888784) | Secondary Prophylaxis Gastric Variceal Bleed | N/A | Completed | 64 | G B Pant Hospital | 2006-08 – 2009-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 9 trials found, 9 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-propranolol-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25747 | Betacap TR 40 Capsule | Strip of 10 capsule pr | Valid |
| 25802 | Betacap 20 Tablet | Strip of 10 tablets | Valid |
| 27459 | Betasag 20mg Tablet | Strip of 10 tablets | Valid |
| 29801 | Betabris LA 40mg Tablet ER | Strip of 10 tablet er | Valid |
| 39327 | Capinol LA 40mg Tablet | Strip of 10 tablets | Valid |
| 48271 | Cenopran 40mg Tablet SR | Strip of 10 tablet sr | Valid |
| 68981 | DavaIndia Propranolol 40mg Tablet | Strip of 10 tablets | Valid |
| 87006 | Flunorm P 20mg/10mg Tablet | Strip of 15 tablets | Valid |
| 137726 | Migradon-F Tablet SR | Strip of 10 tablet sr | Valid |
| 148270 | Megcool F 40mg/10mg Tablet | Strip of 10 tablets | Valid |
| 151074 | Norten 20mg Tablet | Strip of 10 tablets | Valid |
| 157530 | Nigrain Lite Tablet SR | Strip of 10 tablet sr | Valid |
| 164232 | Oslol 10 Tablet | Strip of 10 tablets | Valid |
| 174779 | Pronol 10mg Tablet | Strip of 15 tablets | Valid |
| 175129 | Provanol SR 60 Tablet | Strip of 10 tablet sr | Valid |
| 177437 | Pilol 40mg Tablet | Strip of 10 tablets | Valid |
| 177647 | Pop 20mg Tablet | Strip of 10 tablets | Valid |
| 238409 | Vasbor 20mg Tablet SR | Strip of 10 tablet sr | Valid |
| 241869 | Walbeta LA 40mg Tablet | Strip of 10 tablets | Valid |
| 253006 | Zeflurin Plus 40mg/10mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Some are fixed combinations or low-dose variants, as their names suggest (for example Megcool F, Flunorm P and Zeflurin Plus). All are oral formulations.

<!-- review:begin in-lic-20261124-propranolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient products; none are cancelled." Removed: it described the products as single-ingredient (or as having no combination products), which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124-propranolol-1 -->

---

<!-- review:begin in-lf-20261225-propranolol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Propranolol the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 11 |
| Pack and dosage form | strip of 10 tablet sr | 5 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Pack and dosage form | strip of 10 capsule pr | 1 |
| Pack and dosage form | strip of 10 tablet er | 1 |
| Strength (first ingredient only, as recorded) | Propranolol (40mg) | 10 |
| Strength (first ingredient only, as recorded) | Propranolol (20mg) | 7 |
| Strength (first ingredient only, as recorded) | Propranolol (10mg) | 2 |
| Strength (first ingredient only, as recorded) | Propranolol (60mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-propranolol-1 -->

## Safety Considerations

**Contraindications suggested by the knowledge graph** (drug-disease edges, not package insert text): the graph links propranolol to 30 conditions, including:
- Muscle disorders: myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, myasthenia gravis
- Metabolic and endocrine: diabetes mellitus, diabetic ketoacidosis, potassium deficiency, gout, hyperparathyroidism, hypercalcemia
- Liver and kidney: liver disease, hepatic coma and encephalopathy, kidney disease, anuria
- Others: bronchitis, pancreatitis, gallbladder disease, systemic lupus erythematosus, anxiety disorders

The muscle-related entries are directly relevant to the top-ranked prediction, since it is a myopathy.

**Drug Interactions:** 307 interactions were found. The main ones are:
- **Major:** epinephrine
- **Moderate:** bupropion, morphine, cimetidine, canagliflozin, chlorpropamide, lorcaserin, atropine and other anticholinergics, and corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone)
- **Minor:** aspirin, ascorbic acid, magnesium oxide

Please also refer to the package insert for official warnings, as label text was not available for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, distal myopathy of the Tateyama type, rests on a model score alone (evidence level L5). There are no trials or literature, no plausible mechanism, and the knowledge graph lists myopathy as a contraindication. Of the other predictions, cirrhotic cardiomyopathy is the only one with a plausible link and recent literature (L4), but that evidence is indirect and mixed, with signals of possible harm in advanced disease. It is best treated as a research question rather than a candidate for development.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator. This is a blocking gap for safety screening.
- Mechanism of action data, which would allow a proper mechanistic analysis.
- For cirrhotic cardiomyopathy: prospective or randomised data that stratify by cirrhosis severity and ascites status, and a clear benefit-risk assessment.
- Any preclinical or clinical rationale for beta-blockade in Tateyama-type distal myopathy; without it, this prediction should not be pursued.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Inderal Xl (propranolol hydrochloride) prescribing information, ANI Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac196ff5-9215-402b-bc57-69aa87f8bade) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 9 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

