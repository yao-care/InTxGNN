---
layout: default
title: Ceftazidime
parent: Model Prediction Only (L5)
nav_order: 159
evidence_level: L5
indication_count: 9
monitor_inn: "Ceftazidime"
predicted_indications: ["hyperamylasemia", "polyclonal hyperviscosity syndrome", "congenital analbuminemia", "epiglottitis", "Ureaplasma urethritis", "gonococcal urethritis", "blood group incompatibility", "infectious otitis media", "Peptostreptococcus infectious disease"]
last_modified_at: 2026-11-24
description: "Ceftazidime: predicted new indication hyperamylasemia (evidence level L5). In India: at least 20 listed products"
---

# Ceftazidime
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

## Ceftazidime: Third-generation cephalosporin (beta-lactam antibiotic) → hyperamylasemia
{: .text-alpha }

## One-Sentence Summary

Ceftazidime is a third-generation cephalosporin antibiotic that works by blocking bacterial cell wall synthesis.
The TxGNN model predicts it may be associated with **hyperamylasemia**, but **no clinical trials and no publications** support this prediction.
It rests on the model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hyperamylasemia |
| TxGNN Prediction Score | 0.9951 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ceftazidime: "Ceftazidime is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis. Ceftazidime has activity in the presence of some beta-lactamases, both penicillinases and cephalosporinases, of Gram-negative and Gram-positive bacteria." ([DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93), label version 2026-08-03; accessed 2026-11-19.) Ceftazidime is a beta-lactam antibiotic, and the usual understanding is that it inhibits bacterial cell wall synthesis.

Hyperamylasemia is a laboratory finding (raised amylase in the blood), not an infectious disease. An antibacterial has no clear target in this condition, so there is no plausible mechanistic link between the drug's action and this predicted indication. The high model score therefore cannot be explained by pharmacology and should be treated as a computational signal only, not as a therapeutic rationale.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-ceftazidime-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ceftazidime is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00360607](https://clinicaltrials.gov/study/NCT00360607) | A Comparative Phase IV Study Evaluating Efficacy & Safety Of Magnex(Cefoperazone-Sulbactam) In Intraabdominal Infections | Phase 4 | Completed | 307 | Pfizer Investigational Site | 2004-07 – 2005-04 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Apollo Main Hospital · Apollo First Med Hospital · Apollo Vanagaram Hospital and 1 more | 2016-04-11 – 2029-02 |
| [NCT01808092](https://clinicaltrials.gov/study/NCT01808092) | A Study Comparing Ceftazidime-Avibactam Versus Meropenem in Hospitalized Adults With Nosocomial Pneumonia | Phase 3 | Completed | 969 | Research Site | 2013-04 – 2016-01 |
| [NCT07885891](https://clinicaltrials.gov/study/NCT07885891) | Cefepime-Zidebactam Versus Ceftazidime-Avibactam With or Without Colistin for Hospital-Acquired or Ventilator-Associated Bacterial Pneumonia | Phase 3 | Recruiting | 324 | Fortis Memorial Research Institute (FMRI) · P. D. Hinduja Hospital & MRC · Lilavati Hospital and 7 more | 2026-11-03 – 2027-12-31 |
| [NCT07840105](https://clinicaltrials.gov/study/NCT07840105) | This is a Phase 2 Study to Evaluate the Efficacy, Safety, and Tolerability of Intravenous Ertapenem-zidebactam Versus Ceftazidime-Avibactam in the Tre… | Phase 2 | Not Yet Recruiting | 279 | King George Hospital · All India Institute of Medical Sciences, AIIMS, Raipur · KLES Dr. Prabhakar Kore Hospital and MRC and 16 more | 2026-12-30 – 2027-09-01 |
| [NCT00752219](https://clinicaltrials.gov/study/NCT00752219) | Prospective Multicenter Doubleblind Randomized Study of NXL104/Ceftazidime + Metronidazole vs. Meropenem in Treatment of Complicated Intra-abdominal I… | Phase 2 | Completed | 204 | Medisurge Hospital Ahmedabad · Medisys Clinisearch India Pvt Ltd · MS Ramaiah Memorial Hospital Bangalore and 5 more | 2009-03-31 – 2009-12-31 |
| [NCT04126031](https://clinicaltrials.gov/study/NCT04126031) | Evaluation of Pharmacokinetics, Safety, and Tolerability of Ceftazidime-avibactam in Neonates and Infants. | Phase 2 | Terminated | 48 | Kasturba Medical College and Hospital | 2020-01-14 – 2022-12-30 |
| [NCT06818565](https://clinicaltrials.gov/study/NCT06818565) | Comparison of Efficacy and Safety of Ceftazidime Avibactam Versus Extended Infusions of High Dose Meropenem in Patients of ACLF With Nosocomial Infect… | N/A | Completed | 150 | Institute of Liver & Biliary Sciences (ILBS) | 2025-05-22 – 2026-11-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 8 trials found, 8 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ceftazidime-1 -->

## India Market Information

Ceftazidime is marketed in India. At least 20 injection licences are valid, and the list may be partial. None of the records carries approved-indication text, so the table leaves that column out.

<!-- review:begin in-lic-20261124c-ceftazidime-1 -->

> **Review correction (2026-11-24)**: Originally stated: "At least 20 single-ingredient injection licences are valid, and the list may be partial." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-ceftazidime-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 17910 | Amzid 500mg Injection | Vial of 1 Injection | Valid |
| 21700 | Azedim 125 Injection | Vial of 1 Injection | Valid |
| 22925 | Actaz 1000mg Injection | Vial of 1 Injection | Valid |
| 33120 | Bbcef S 1000mg/500mg Injection | Vial of 1 Powder for Injection | Valid |
| 33512 | Bioceft 1000mg Injection | Vial of 1 Injection | Valid |
| 55348 | C Nox T 1000mg/125mg Injection | Vial of 1 Injection | Valid |
| 56010 | Ciftimed 250mg Injection | Vial of 1 Injection | Valid |
| 56340 | Ceftavin 500mg Injection | Vial of 1 Injection | Valid |
| 85994 | Fortum ES 2gm Injection | Vial of 2 gm Injection | Valid |
| 103134 | Gebizid TZ 1000mg/125mg Injection | Vial of 1 Injection | Valid |
| 117137 | Keftaglan T 1000 mg/125 mg Injection | Vial of 1 Injection | Valid |
| 130747 | Lyzid 1gm Injection | Vial of 1 Injection | Valid |
| 160926 | Novazide 1000mg Injection | Vial of 1 Injection | Valid |
| 165495 | Orzid 2gm Injection | Vial of 1 Injection | Valid |
| 168529 | Olizid 1000 Injection | Vial of 1 Injection | Valid |
| 209865 | Spectrazid 250mg Injection | Vial of 2 ml Injection | Valid |
| 212166 | Safezy-TZ Injection | Vial of 1 Injection | Valid |
| 217210 | Tazid 500mg Injection | Vial of 1 Injection | Valid |
| 223518 | Tazidom 1000mg Injection | Vial of 1 Injection | Valid |
| 253149 | Zydim 250mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-ceftazidime-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ceftazidime the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 17 |
| Pack and dosage form | vial of 1 Powder for Injection | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Pack and dosage form | vial of 2 gm Injection | 1 |
| Strength (first ingredient only, as recorded) | Ceftazidime (1000mg) | 11 |
| Strength (first ingredient only, as recorded) | Ceftazidime (250mg) | 3 |
| Strength (first ingredient only, as recorded) | Ceftazidime (500mg) | 3 |
| Strength (first ingredient only, as recorded) | Ceftazidime (2gm) | 2 |
| Strength (first ingredient only, as recorded) | Ceftazidime (125mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ceftazidime-1 -->

## Safety Considerations

- **Drug Interactions**: 114 interactions were identified in total. The main ones rated Moderate are:
  - Amphotericin B (including the cholesteryl sulfate, lipid complex and liposomal forms)
  - Aminoglycosides: kanamycin, neomycin, streptomycin
  - Picosulfuric acid

  Further interactions with unknown severity are listed for drugs such as vancomycin, metformin, omeprazole and morphine.

Please refer to the package insert for warnings and contraindications, as no label-based data are available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone. No trial or publication addresses hyperamylasemia, and there is no plausible mechanism by which an antibacterial would treat a laboratory finding.

**To proceed, the following is needed:**
- Any clinical or preclinical study directly examining ceftazidime in hyperamylasemia
- Mechanism of action data and a clear biological hypothesis
- Package insert safety information (warnings and contraindications)
- Clarification of whether the signal reflects a drug effect on amylase rather than a treatment benefit

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ceftazidime prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=112c5457-8d71-49f5-b531-9761d7d38c93) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 8 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

