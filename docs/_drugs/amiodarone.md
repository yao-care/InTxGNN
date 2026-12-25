---
layout: default
title: Amiodarone
parent: Model Prediction Only (L5)
nav_order: 52
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Amiodarone"
predicted_indications: ["catecholaminergic polymorphic ventricular tachycardia", "incessant infant ventricular tachycardia", "obsolete bundle branch block", "rheumatoid arthritis", "brachydactyly-syndactyly syndrome", "heparin cofactor 2 deficiency", "trichotillomania", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "gout"]
description: "Amiodarone: predicted new indication Catecholaminergic polymorphic ventricular tachycardia (evidence level L5). In India: at least 20 listed products"
---

# Amiodarone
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

## Amiodarone: Catecholaminergic polymorphic ventricular tachycardia
{: .text-alpha }

## One-Sentence Summary

Amiodarone is a class III antiarrhythmic drug marketed in India in oral and injectable forms.
The TxGNN model predicts it may be effective for **catecholaminergic polymorphic ventricular tachycardia** (prediction score 0.9978), but there are **no registered clinical trials** and only **9 publications**, mostly case reports, a cohort study and general reviews, behind this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Catecholaminergic polymorphic ventricular tachycardia |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for amiodarone: "Amiodarone is considered a class III antiarrhythmic drug, but it possesses electrophysiologic characteristics of all four Vaughan Williams classes. Like class I drugs, amiodarone blocks sodium channels at rapid pacing frequencies, and like class II drugs, amiodarone exerts a noncompetitive antisympathetic action." ([DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3), label version 2025-11-05; accessed 2026-11-19.) Based on general pharmacology, amiodarone blocks several ion channels (potassium, sodium and calcium) and has beta-adrenergic antagonist activity. In theory this could dampen ventricular arrhythmias triggered by adrenergic stress.

Catecholaminergic polymorphic ventricular tachycardia (CPVT) is a rare inherited arrhythmia syndrome. It is triggered by exercise or emotional stress and is driven by abnormal calcium release inside heart muscle cells (RYR2 or CASQ2 gene variants). The published literature points to beta-blockers and flecainide as the effective drugs. Amiodarone is not an established therapy for CPVT, so the mechanistic link is plausible but weak, and the high model score is not backed by direct clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the retrieved publications is a controlled study of amiodarone in CPVT. They describe the disease or its management in general.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35892906](https://pubmed.ncbi.nlm.nih.gov/35892906/) | 2022 | Systematic review | Life (Basel) | Clinical features, genetics and arrhythmic outcomes of CPVT patients from China |
| [39076628](https://pubmed.ncbi.nlm.nih.gov/39076628/) | 2022 | Cohort | Reviews in Cardiovascular Medicine | Clinical characteristics, genetics, healthcare use and costs of CPVT patients in a Chinese city |
| [26513538](https://pubmed.ncbi.nlm.nih.gov/26513538/) | 2015 | Review | Expert Opinion on Pharmacotherapy | Overview of drug treatment of ventricular arrhythmias |
| [22553997](https://pubmed.ncbi.nlm.nih.gov/22553997/) | 2012 | Case report | PACE | Flecainide suppressed defibrillator-induced storming in a boy with CPVT |
| [39735866](https://pubmed.ncbi.nlm.nih.gov/39735866/) | 2024 | Case report | Frontiers in Cardiovascular Medicine | Right cardiac sympathetic denervation after left denervation in a teenager with CPVT |
| [30116135](https://pubmed.ncbi.nlm.nih.gov/30116135/) | 2018 | Case report | Turk Pediatri Arsivi | Sudden cardiac arrest caused by CPVT in a 2-year-old |
| [29668588](https://pubmed.ncbi.nlm.nih.gov/29668588/) | 2018 | Case report | Medicine | Six-year delayed CPVT diagnosis (RYR2 variant) in a child |
| [37852665](https://pubmed.ncbi.nlm.nih.gov/37852665/) | 2023 | Case report | BMJ Case Reports | Young child with cardiac arrest and recurrent ventricular arrhythmia; diagnostic dilemma |

<!-- review:begin in-lt-20261225-amiodarone-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Amiodarone is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02301390](https://clinicaltrials.gov/study/NCT02301390) | INTERVENE: Indian Trial of Endocardial Ventricular Substrate Ablation to Prevent Recurrent VT Events | N/A | Terminated | 53 | CARE Institute of Medical Science · CARE Hospital · Jawaharlal Institute of Postgraduate Medical Education and Research (JIPMER) | 2009-10 – 2016-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-amiodarone-1 -->

## India Market Information

At least 20 valid licences are recorded; this list may be partial.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 2580 | Amipace 100 Tablet | Strip of 10 tablets | Valid |
| 4090 | Amipace 200 Tablet | Strip of 10 tablets | Valid |
| 5092 | Amiodon 100mg Tablet | Strip of 10 tablets | Valid |
| 5212 | Amiodon 200mg Tablet | Strip of 10 tablets | Valid |
| 6076 | Amedron 200 Tablet | Strip of 10 tablets | Valid |
| 6512 | Amidone 100 Tablet | Strip of 10 tablets | Valid |
| 14038 | Amione 200mg Tablet | Strip of 10 tablets | Valid |
| 34082 | Cordarone Tablet | Strip of 15 tablets | Valid |
| 34160 | Cordarone Injection 3ml | Vial of 3 ml Injection | Valid |
| 43362 | Cardasol 150mg Injection | Vial of 3 ml Injection | Valid |
| 44056 | Cgdrone 100mg Tablet | Strip of 10 tablets | Valid |
| 46492 | Cgdrone 200 Tablet | Strip of 10 tablets | Valid |
| 59039 | Duron 150mg Injection | Vial of 3 ml Injection | Valid |
| 60088 | Duron 100mg Tablet | Strip of 10 tablets | Valid |
| 75745 | Eurythmic 150mg Injection | Vial of 3 ml Injection | Valid |
| 76178 | Eurythmic 200mg Tablet | Strip of 10 tablets | Valid |
| 82476 | Eurythmic 150mg Injection | Prefilled syringe of 3 ml Injection | Valid |
| 176859 | Pacebeat 100mg Tablet | Strip of 10 tablets | Valid |
| 189926 | Ritebeat 100mg Tablet | Strip of 10 tablets | Valid |
| 215526 | Tachyra 100 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-amiodarone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Amiodarone the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 14 |
| Pack and dosage form | vial of 3 ml Injection | 4 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Pack and dosage form | prefilled syringe of 3 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Amiodarone (100mg) | 9 |
| Strength (first ingredient only, as recorded) | Amiodarone (200mg) | 6 |
| Strength (first ingredient only, as recorded) | Amiodarone (150mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-amiodarone-1 -->

## Safety Considerations

- **Drugs with major interactions** (355 interactions recorded in total): agalsidase beta, hydrocortisone, dexamethasone, amphotericin B (including its lipid, cholesteryl sulfate and liposomal forms), cisapride, clarithromycin, clotrimazole, dolasetron and eliglustat. Moderate interactions include famotidine, cimetidine, aprepitant, bisacodyl, budesonide and castor oil.
- **Conditions of concern** (recorded as contraindication relations, not label text): long QT syndrome, torsades de pointes, sick sinus syndrome, atrioventricular block, thyroid disease (hypothyroidism and hyperthyroidism), liver disease and drug-induced liver injury, interstitial lung disease and hypersensitivity pneumonitis, optic neuritis and optic nerve disease, peripheral neuropathy, and potassium deficiency.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trials exist and no study directly tests amiodarone in CPVT, so the evidence level is L5. Beta-blockers and flecainide are the established agents, and amiodarone carries considerable safety concerns, including rhythm, thyroid, liver and lung effects.

**To proceed, the following is needed:**
- Mechanism of action data and the local package insert warnings and contraindications
- Preclinical or clinical data comparing amiodarone with beta-blockers and flecainide in CPVT
- A safety assessment for young patients, who make up most CPVT cases, covering thyroid, liver, lung and proarrhythmia risks

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pacerone (amiodarone hydrochloride) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dcadce9c-d0a0-4235-8ff8-dd93c09e03b3) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

