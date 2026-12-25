---
layout: default
title: Oxybutynin
parent: Model Prediction Only (L5)
nav_order: 630
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Oxybutynin"
predicted_indications: ["restless legs syndrome", "gastroduodenitis", "peptic ulcer disease"]
description: "Oxybutynin: predicted new indication Restless legs syndrome (evidence level L5). In India: 9 listed products (9 not discontinued)"
---

# Oxybutynin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Oxybutynin: Restless legs syndrome
{: .text-alpha }

## One-Sentence Summary

Oxybutynin is an antimuscarinic drug originally used to treat overactive bladder, neurogenic bladder and cauda equina syndrome.
The TxGNN model predicts it may be effective for **restless legs syndrome**, but **no clinical trials and no publications** currently support this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Restless legs syndrome |
| TxGNN Prediction Score | 0.9974 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for oxybutynin: "Oxybutynin relaxes bladder smooth muscle. Oxybutynin chloride exerts a direct antispasmodic effect on smooth muscle and inhibits the muscarinic action of acetylcholine on smooth muscle. No blocking effects occur at skeletal neuromuscular junctions or autonomic ganglia (antinicotinic effects)." ([DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67), label version 2026-11-11; accessed 2026-11-19.) Oxybutynin is known to be a muscarinic antagonist with direct antispasmodic activity on smooth muscle, and its efficacy in overactive bladder is established.

The link to restless legs syndrome is weak. This condition is mainly tied to dopaminergic dysfunction and brain iron deficiency, and no direct mechanistic path to muscarinic blockade has been established. Anticholinergics with central activity may even worsen restless legs symptoms. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Other predictions in the candidate list**

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Gastroduodenitis | 0.9962 | L5 | Antimuscarinic action could in theory reduce gastric secretion and motility, but anticholinergics are not standard therapy and no evidence was provided. |
| 3 | Peptic ulcer disease | 0.9931 | L5 | Same rationale as historical anticholinergic ulcer therapy, which has been displaced by proton pump inhibitors and H2 blockers. Only old, low-tier publications exist. |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For the top prediction (restless legs syndrome), currently no related literature is available.

For the third-ranked prediction (peptic ulcer disease), the following publications were found:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14173506](https://pubmed.ncbi.nlm.nih.gov/14173506/) | 1964 | Uncontrolled clinical evaluation | Current Therapeutic Research | Historical clinical evaluation of oxybutynin chloride in gastrointestinal disease (no abstract available) |
| [4380481](https://pubmed.ncbi.nlm.nih.gov/4380481/) | 1965 | Pharmacology/Review | Arch Int Pharmacodyn Ther | Describes oxybutynin as a musculotropic antispasmodic with moderate anticholinergic action |
| [2360335](https://pubmed.ncbi.nlm.nih.gov/2360335/) | 1990 | Case report | DICP (Ann Pharmacother) | Reports oxybutynin-induced reflux esophagitis, probably from reduced lower esophageal sphincter tone, a safety signal against use in upper GI disease |

<!-- review:begin in-lt-20261225-oxybutynin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Oxybutynin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01557244](https://clinicaltrials.gov/study/NCT01557244) | A Study To Find Out How Fesoterodine Works In Children Aged 6 To 17 Years With Bladder Overactivity Caused By A Neurological Condition | Phase 3 | Completed | 181 | Department of Pediatrics, Christian Medical College and Hospital | 2012-07-02 – 2020-02-13 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-oxybutynin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 34821 | Cystran 2.5 Tablet | Strip of 10 tablets | Valid |
| 34837 | Cystran 5 Tablet | Strip of 10 tablets | Valid |
| 151542 | Nocturin 2.5mg Tablet | Strip of 10 tablets | Valid |
| 151713 | Nocturin 5mg Tablet | Strip of 10 tablets | Valid |
| 161779 | Oxyspas 2.5 Tablet | Strip of 10 tablets | Valid |
| 161802 | Oxyspas 5 Tablet | Strip of 10 tablets | Valid |
| 214989 | Tropan 5 Tablet | Strip of 10 tablets | Valid |
| 215033 | Tropan 2.5 Tablet | Strip of 10 tablets | Valid |
| 215266 | Tropan XL 5 Tablet | Strip of 10 tablet er | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, oxybutynin is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124b-oxybutynin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient registrations exist in total, all oral. The remaining four are Nocturin 5 mg and 2.5 mg (Elder), Oxyspas 5 (Cipla) and Tropan 5 (Sun Pharmaceutical)." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-oxybutynin-1 -->

<!-- review:begin in-lf-20261225-oxybutynin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Oxybutynin the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | strip of 10 tablet er | 1 |
| Strength (first ingredient only, as recorded) | Oxybutynin (5mg) | 5 |
| Strength (first ingredient only, as recorded) | Oxybutynin (2.5mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-oxybutynin-1 -->

## Safety Considerations

- **Contraindications / conditions of concern (from knowledge-graph links, not label text)**:
  - Gastrointestinal: paralytic ileus, intestinal obstruction, toxic megacolon, ulcerative colitis and inflammatory bowel disease, gastroesophageal reflux disease, esophagitis, hiatus hernia
  - Urinary and prostate: bladder neck obstruction, benign prostatic hyperplasia
  - Eye and neuromuscular: angle-closure glaucoma, myasthenia gravis
  - Cardiovascular: hypertension, coronary artery disease, heart conduction disease, sudden cardiac arrest
  - Other: kidney disease, liver disease, hyperthyroidism
- **Drug Interactions**: 205 interactions were recorded. Those listed include:
  - **Major**: potassium chloride and potassium citrate
  - **Moderate**: other anticholinergic or antispasmodic agents (atropine, hyoscyamine, glycopyrronium, dicyclomine, trospium, propantheline, clidinium, mepenzolate, methscopolamine), opioids (morphine, opium, loperamide, eluxadoline), metoclopramide, aprepitant and pramlintide
- **Additional signals**: central anticholinergic activity may worsen restless legs symptoms, and a case report links oxybutynin to reflux esophagitis.

Package insert warnings were not available in the data compiled for this report; please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone (L5). No trials or literature support it, the mechanism does not fit known restless legs pathophysiology, and anticholinergic activity may aggravate the condition. The gastrointestinal alternatives are likewise supported only by old, low-tier evidence and carry a reflux signal.

**To proceed, the following is needed:**
- Mechanism of action data and a credible mechanistic rationale linking muscarinic antagonism to restless legs syndrome
- Preclinical or clinical evidence, including a literature search focused on anticholinergics and restless legs symptoms
- Package insert warnings and contraindications from the India licence holders, and approved indication text for the registered products
- A safety assessment of the central anticholinergic effects and the numerous drug interactions in the target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67) |
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

