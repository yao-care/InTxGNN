---
layout: default
title: Nebivolol
parent: Model Prediction Only (L5)
nav_order: 583
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Nebivolol: predicted new indication Malignant hypertensive renal disease (evidence level L5). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "Nebivolol"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
---

# Nebivolol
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

## Nebivolol: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Nebivolol is a beta-blocker originally used to treat hypertension.
The TxGNN model predicts it may be useful for **malignant hypertensive renal disease**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9942 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nebivolol: "The mechanism of action of the antihypertensive response of BYSTOLIC has not been definitively established. Possible factors that may be involved include: decreased heart rate, decreased myocardial contractility, diminution of tonic sympathetic outflow to the periphery from cerebral vasomotor centers, suppression of renin activity and vasodilation and decreased peripheral vascular resistance." ([DailyMed: Bystolic (nebivolol hydrochloride) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8b8ad213-1dc8-454e-a524-075685c0e1a8), label version 2024-08-01; accessed 2026-11-19.) Based on known pharmacology, nebivolol is a beta-1 selective blocker that also promotes nitric oxide-mediated vasodilation through beta-3 agonism. Its efficacy in hypertension is established, and it is marketed for that use.

Malignant hypertensive renal disease is a severe, hypertension-driven form of kidney injury. Blood-pressure lowering and possible endothelial protection give a plausible, theoretical link to the original indication.

There are important limits. Malignant hypertension is a hypertensive emergency usually managed with intravenous agents, which makes an oral beta-blocker unlikely to be first-line. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions with the same model score level were also reviewed:
- **Pulmonary hypertension owing to lung disease and/or hypoxia** (score 0.9939): the only one of the five with any literature (12 papers, evidence level L4). The papers are mostly preclinical or indirect, such as nebivolol protecting liver, kidney and endothelium via AKT1/Hif-1α/eNOS signaling in animals and cells. None tests nebivolol in patients with pulmonary hypertension.
- **Pulmonary hypertension with unclear multifactorial mechanism** (score 0.9939) and **Braddock syndrome** (score 0.9914): no studies, and no evident mechanistic link.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for malignant hypertensive renal disease.

For the pulmonary hypertension (hypoxia-related) prediction, the most relevant retrieved papers are listed below. They are indirect and none studies nebivolol in pulmonary hypertension patients.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21883997](https://pubmed.ncbi.nlm.nih.gov/21883997/) | 2012 | Randomized placebo-controlled trial | Cardiovasc Ther | Nebivolol vs carvedilol on exercise capacity in healthy subjects at high-altitude hypoxia |
| [21045724](https://pubmed.ncbi.nlm.nih.gov/21045724/) | 2011 | Clinical physiology study | J Hypertens | Selective vs nonselective beta-blockade and 24-h blood pressure under hypobaric hypoxia |
| [23506636](https://pubmed.ncbi.nlm.nih.gov/23506636/) | 2013 | Clinical comparative study | Int J Cardiol | CARNEBI trial: carvedilol vs nebivolol vs bisoprolol in moderate heart failure |
| [19789971](https://pubmed.ncbi.nlm.nih.gov/19789971/) | 2009 | Review | Cardiovasc Drugs Ther | Respiratory effects of beta-blockers in heart failure |
| [23400988](https://pubmed.ncbi.nlm.nih.gov/23400988/) | 2013 | Clinical physiology study | Anesth Analg | Highly selective beta-1 blockade (nebivolol) impaired cerebral perfusion after hemodilution in rats |
| [36947849](https://pubmed.ncbi.nlm.nih.gov/36947849/) | 2023 | Preclinical (animal) | Can J Physiol Pharmacol | Nebivolol protected against methotrexate nephrotoxicity in rats via AKT1/Hif-1α/eNOS |
| [32128711](https://pubmed.ncbi.nlm.nih.gov/32128711/) | 2020 | Preclinical (animal) | Pharmacol Rep | Renal protective effect of nebivolol in rat acute renal injury models |
| [34693844](https://pubmed.ncbi.nlm.nih.gov/34693844/) | 2022 | Preclinical (animal) | Drug Chem Toxicol | Nebivolol reduced methotrexate liver damage via AKT1/Hif1α/eNOS |
| [35202159](https://pubmed.ncbi.nlm.nih.gov/35202159/) | 2022 | Preclinical (in vitro) | Toxins | Nebivolol protected endothelial cells from aristolochic acid oxidative stress |

<!-- review:begin in-lt-20261225-nebivolol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Nebivolol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06201611](https://clinicaltrials.gov/study/NCT06201611) | Evaluating a Nitric Oxide Generator, Nebivolol as a Disease Modifier in Patients With Diabetic Neuropathy. | Phase 2/3 | Recruiting | 120 | St John's Medical College Hospital · St John's Research Institute | 2024-11-15 – 2026-03-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-nebivolol-1 -->

## India Market Information

Nebivolol is listed in the Indian Medicine Dataset as oral tablets (strips of 10 tablets); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for these registrations.

<!-- review:begin in-lic-20261124c-nebivolol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nebivolol is marketed in India as oral tablets (strips of 10 tablets), with 20 valid single-ingredient registrations and no cancelled ones." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-nebivolol-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 40852 | Clonib 5mg Tablet | Strip of 10 tablets | Valid |
| 42739 | Cardilol H 5mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 47466 | Cardiolol S 5mg/2.5mg Tablet | Strip of 10 tablets | Valid |
| 64087 | DavaIndia Nebivolol 5mg Tablet | Strip of 10 tablets | Valid |
| 150935 | Nebistar LN 5mg/10mg Tablet | Strip of 10 tablets | Valid |
| 152502 | Nebycare AM 5mg/5mg Tablet | Strip of 10 tablets | Valid |
| 152823 | Nebipil SA Tablet | Strip of 10 tablets | Valid |
| 154051 | Nebiqol AM 5mg/5mg Tablet | Strip of 10 tablets | Valid |
| 154686 | Nebipure 5mg Tablet | Strip of 10 tablets | Valid |
| 155472 | Nebiheal 2.5mg Tablet | Strip of 10 tablets | Valid |
| 156093 | Nebivalve 5mg Tablet | Strip of 10 tablets | Valid |
| 156170 | Nebicon 5mg Tablet | Strip of 10 tablets | Valid |
| 156383 | Nevol 2.5mg Tablet | Strip of 10 tablets | Valid |
| 157269 | Nebimax AM 5mg/5mg Tablet | Strip of 10 tablets | Valid |
| 157862 | Nebrol Plus Tablet | Strip of 10 tablets | Valid |
| 158308 | Nbvol 5mg Tablet | Strip of 10 tablets | Valid |
| 158886 | Nyfe-SA 2.5mg/2.5mg Tablet | Strip of 10 tablets | Valid |
| 159117 | Nebiraw 2.5mg Tablet | Strip of 10 tablets | Valid |
| 159215 | Nebiraw 5mg Tablet | Strip of 10 tablets | Valid |
| 160855 | Nebivas H 5mg/12.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-nebivolol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Nebivolol the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Nebivolol (5mg) | 16 |
| Strength (first ingredient only, as recorded) | Nebivolol (2.5mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-nebivolol-1 -->

## Safety Considerations

- **Disease associations flagged as contraindications in the knowledge graph** (not taken from label text): liver failure, liver disease, gallbladder disease, diabetes mellitus, diabetic ketoacidosis, peripheral vascular disease, intermittent claudication, peripheral arterial disease, hypoglycemia, atrioventricular block, bronchial disease, sick sinus syndrome, familial sick sinus syndrome.
- **Drug Interactions**: 174 interactions were identified. Those shown include mostly moderate-level interactions with:
  - Epinephrine
  - Corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide)
  - Anticholinergics (atropine, hyoscyamine, glycopyrronium, dicyclomine)
  - Bupropion
  - Morphine
  - Lorcaserin
  - SGLT2 inhibitors and antidiabetics (canagliflozin, dapagliflozin, chlorpropamide)
  - Calcium salts

  Minor interactions include acetylsalicylic acid and magnesium oxide.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output only (evidence level L5), with no clinical trials or literature for malignant hypertensive renal disease. Malignant hypertension is normally treated acutely with other agents. The score likely reflects proximity to nebivolol's existing hypertension indication.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for Indian products (currently missing and blocking safety screening)
- Mechanism of action data from DrugBank
- Clinical or well-designed preclinical evidence of nebivolol in hypertensive renal disease
- Review of the knowledge-graph contraindications (e.g., bronchial disease, atrioventricular block, diabetes) against the target population
- If a lead is wanted among the other predictions, pulmonary hypertension is the only one with any supporting literature; it remains a research question at evidence level L4

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Bystolic (nebivolol hydrochloride) prescribing information, Allergan, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8b8ad213-1dc8-454e-a524-075685c0e1a8) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

