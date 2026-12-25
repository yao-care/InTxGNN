---
layout: default
title: Lactulose
parent: Model Prediction Only (L5)
nav_order: 468
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Lactulose: predicted new indication Acute urate nephropathy (evidence level L5). Approved use: Hepatic encephalopathy, hepatic coma, constipation"
monitor_inn: "Lactulose"
predicted_indications: ["acute urate nephropathy", "nephrolithiasis", "obstructive jaundice", "bile duct disease", "biliary tract disease", "hyperphosphatemia (disease)", "exercise-induced malignant hyperthermia", "bile duct neoplasm"]
---

# Lactulose
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Lactulose: From Hepatic Encephalopathy to Acute Urate Nephropathy
{: .text-alpha }

## One-Sentence Summary

Lactulose is a non-absorbable osmotic disaccharide, originally used to treat hepatic encephalopathy, hepatic coma and constipation.
The TxGNN model's top-ranked prediction is **acute urate nephropathy**, but it has **no clinical trials and no publications** behind it, so it is a model prediction only.
Among the other predicted indications, **obstructive jaundice** has the most support (about 20 publications, mostly small clinical and animal studies, and no registered trials), and it is the most realistic direction to pursue.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hepatic encephalopathy, hepatic coma, constipation (the licence records contain no approved indication text) |
| Predicted New Indication | Acute urate nephropathy (top-ranked); obstructive jaundice has the strongest evidence |
| TxGNN Prediction Score | 0.9989 (acute urate nephropathy) |
| Evidence Level | L5 (acute urate nephropathy); L3 (obstructive jaundice) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold (acute urate nephropathy); obstructive jaundice may be taken forward as a research question |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for lactulose: "Lactulose causes a decrease in blood ammonia concentration and reduces the degree of portalsystemic encephalopathy. These actions are considered to be results of the following: Bacterial degradation of lactulose in the colon acidifies the colonic contents." ([DailyMed: Enulose (lactulose) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa3aae7c-6f98-4fbb-85dc-32affe9874d5), label version 2024-12-18; accessed 2026-11-19.) Lactulose is generally known as a non-absorbable osmotic disaccharide that acidifies colonic contents and lowers ammonia. Its efficacy in hepatic encephalopathy and constipation is well established.

**Acute urate nephropathy (rank 1).** No plausible link between lactulose and uric acid-related kidney injury is evident from the data. The very high score (0.9989) reflects model output only. Without any supporting study, it should not be treated as a credible lead.

**Obstructive jaundice (rank 3).** Here the evidence gives a coherent hypothesis. Bile duct obstruction removes bile from the gut, which impairs the intestinal barrier, allows bacterial translocation and causes endotoxaemia. Endotoxaemia contributes to postoperative renal failure and other complications. Lactulose is proposed to reduce gut endotoxin load and support the intestinal barrier. Supporting studies include a prospective clinical study (1986, 24 patients), a rabbit model of endotoxaemia (2003), and several rat studies of bacterial translocation. One study also showed that lactulose inhibits endotoxin-induced TNF production by monocytes in vitro (1990). The evidence is not uniformly positive: a 1997 review notes that a renoprotective effect has not been conclusively shown in clinical studies, and a 1989 rat study found that lactulose did not prevent bile infarction or transaminase elevation.

**Other predictions.** Bile duct disease (rank 4) largely overlaps with the obstructive jaundice evidence. Biliary tract disease (rank 5) and bile duct neoplasm (rank 8) are supported only by indirect or non-lactulose-specific studies. For bile duct neoplasm, any benefit would be supportive (infection prevention), not anti-tumour. The only item for hyperphosphatemia (rank 6) is a review of constipation in chronic kidney disease, which supports the existing constipation indication, not phosphate lowering. Nephrolithiasis (rank 2) and exercise-induced malignant hyperthermia (rank 7) have no supporting data at all.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for any of the predicted indications.

---

## Literature Evidence

The table below covers the most relevant publications for the best-supported prediction, obstructive jaundice. Study types are as classified in the data compiled for this report. Findings are summarised from titles and abstracts only, and full texts were not reviewed.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2032107](https://pubmed.ncbi.nlm.nih.gov/2032107/) | 1991 | Prospective randomised multicentre study | Br J Surg | 102 patients with obstructive jaundice were randomised to preoperative lactulose, sodium deoxycholate or no specific treatment, to prevent postoperative renal dysfunction |
| [3768644](https://pubmed.ncbi.nlm.nih.gov/3768644/) | 1986 | Clinical and experimental study | Br J Surg | In 24 surgical patients, preoperative oral lactulose reduced portal and systemic endotoxaemia versus controls |
| [12957136](https://pubmed.ncbi.nlm.nih.gov/12957136/) | 2003 | Clinical/mechanistic study | J Surg Res | Tested lactulose against bacterial translocation and endotoxaemia in rabbits with bile duct ligation |
| [23297639](https://pubmed.ncbi.nlm.nih.gov/23297639/) | 2012 | Clinical study | Zh Mikrobiol Epidemiol Immunobiol | Bile duct decompression plus lactulose and its effect on intestinal microecology in obstructive jaundice |
| [8944448](https://pubmed.ncbi.nlm.nih.gov/8944448/) | 1996 | Clinical and experimental study | Br J Surg | Intestinal barrier dysfunction in obstructive jaundice, reversed by internal biliary drainage |
| [15782993](https://pubmed.ncbi.nlm.nih.gov/15782993/) | 2005 | Review | Hepato-gastroenterology | Argues for preoperative hydration and lactulose to prevent postoperative renal dysfunction in acute obstructive jaundice |
| [9145459](https://pubmed.ncbi.nlm.nih.gov/9145459/) | 1997 | Review/commentary | Scand J Gastroenterol Suppl | A renoprotective effect of lactulose has not been conclusively shown in clinical studies |
| [12598962](https://pubmed.ncbi.nlm.nih.gov/12598962/) | 2002 | Animal study | Pediatr Surg Int | Melatonin and lactulose effects on liver and kidneys in rats with obstructive jaundice |
| [10576346](https://pubmed.ncbi.nlm.nih.gov/10576346/) | 1999 | Animal study | Hepato-gastroenterology | Sodium deoxycholate, lactulose and glutamine on bacterial translocation in bile duct-ligated rats |
| [2614579](https://pubmed.ncbi.nlm.nih.gov/2614579/) | 1989 | Mechanistic study (rats) | J Pathol | Lactulose, polymyxin B and neomycin did not prevent bile infarction or transaminase elevation after bile duct ligation |

The other predicted indications have little or no lactulose-specific literature. Acute urate nephropathy, nephrolithiasis and exercise-induced malignant hyperthermia have none.

---

<!-- review:begin in-lt-20261225-lactulose-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Lactulose is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06538077](https://clinicaltrials.gov/study/NCT06538077) | BCAA vs. Rifaximin in Patients With Cirrhosis for Secondary Prophylaxis of HE | Phase 4 | Recruiting | 336 | PGIMER | 2025-02-01 – 2027-08 |
| [NCT00375375](https://clinicaltrials.gov/study/NCT00375375) | Effect of Lactulose on Minimal Hepatic Encephalopathy and Health-Related Quality of Life | Phase 4 | Completed | 80 | Postgraduate Institute of Medical Education and Research | 2004-01 – 2004-12 |
| [NCT03987893](https://clinicaltrials.gov/study/NCT03987893) | PEG3350 in ACLF With Hepatic Encephalopathy | Phase 4 | Unknown | 60 | Postgraduate Institute of Medical Education and Research | 2018-05-20 – 2020-08-20 |
| [NCT01175538](https://clinicaltrials.gov/study/NCT01175538) | Primary Prophylaxis of Hepatic Encephalopathy in Patients With Cirrhosis | Phase 4 | Unknown | – | G B Pant Hospital | 2008-01 – 2010-09 |
| [NCT01178372](https://clinicaltrials.gov/study/NCT01178372) | Secondary Prophylaxis of Hepatic Encephalopathy in Cirrhosis | Phase 4 | Unknown | – | G B Pant Hospital | 2008-09 – 2010-09 |
| [NCT05341180](https://clinicaltrials.gov/study/NCT05341180) | Efficacy of Polyethylene Glycol vs Lactulose With Isabgol in Acute Fissure-in-Ano: PEGASIS Trial | Phase 2/3 | Completed | 144 | All India Institute of Medical Sciences | 2022-05-27 – 2023-07-22 |
| [NCT01008293](https://clinicaltrials.gov/study/NCT01008293) | Effect of Probiotics in Treatment of Minimal Hepatic Encephalopathy (MHE) and Health Related Quality of Life | Phase 2/3 | Completed | 120 | Dept. of Gastroenterology and H.N.U., All India Institute of Medical Sciences | 2009-10 – 2012-10 |
| [NCT05700695](https://clinicaltrials.gov/study/NCT05700695) | Intravenous BCAA for HE in ACLF (BCAA-HE-ACLF) | Phase 1 | Completed | 182 | Dr. Madhumita Premkumar | 2023-01-17 – 2025-06-05 |
| [NCT01218568](https://clinicaltrials.gov/study/NCT01218568) | Rifaximin Plus Lactulose Versus Lactulose Alone for the Treatment of Hepatic Encephalopathy: a Double Blind Randomized Trial | N/A | Completed | 120 | Institute of Liver & Biliary Sciences (ILBS) | 2010-10 – 2012-10 |
| [NCT03448770](https://clinicaltrials.gov/study/NCT03448770) | To Compare Efficacy and Safety of Lactulose Versus Polyethylene Glycol for Treatment of Overt Hepatic Encephalopathy in Cirrhotics. | N/A | Unknown | 110 | Institute of liver and Biliary Sciences | 2017-08-01 – 2018-07-31 |
| [NCT06808009](https://clinicaltrials.gov/study/NCT06808009) | Goal Directed Ammonia Lowering Therapy in Hyperammonemic ACLF Patients With no Overt HE to Reduce Major Adverse Liver Related Outcomes (GOAL Trial) | N/A | Not Yet Recruiting | 90 | Institute of Liver & Biliary Sciences (ILBS) | 2025-02-05 – 2026-02-28 |
| [NCT02321371](https://clinicaltrials.gov/study/NCT02321371) | Effect of Goal Directed Ammonia Lowering Therapy in Acute on Chronic Liver Failure Patients With Hepatic Encephalopathy. | N/A | Completed | 73 | Institute of Liver & Biliary Sciences | 2014-10-19 – 2016-01-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 18 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-lactulose-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved indication text.

<!-- review:begin in-lic-20261201p-lactulose-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient licences and no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-lactulose-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 8313 | Agilax Syrup | Bottle of 100 ml Syrup | Valid |
| 12822 | Arolact Oral Solution | Bottle of 200 ml Oral Solution | Valid |
| 32785 | Betalose Oral Suspension | Bottle of 100 ml Oral Suspension | Valid |
| 35781 | Cadilose Oral Solution | Bottle of 60 ml Oral Solution | Valid |
| 64929 | Delac 10gm Syrup | Bottle of 100 ml Syrup | Valid |
| 82915 | Eziluk 3.35gm Syrup | Bottle of 100 ml Syrup | Valid |
| 83453 | Evaquat Oral Solution | Bottle of 50 ml Oral Solution | Valid |
| 96367 | Gutmove 10gm Oral Solution | Bottle of 200 ml Oral Solution | Valid |
| 122635 | Laczoom Oral Solution | Bottle of 100 ml Oral Solution | Valid |
| 122666 | Lactudos Oral Solution | Bottle of 200 ml Oral Solution | Valid |
| 125037 | Laxogen 10gm Syrup | Bottle of 200 ml Syrup | Valid |
| 125441 | Laxern 10gm Syrup | Bottle of 150 ml Syrup | Valid |
| 125997 | Luxatin Syrup Sugar Free | Bottle of 300 ml Syrup | Valid |
| 127834 | Lactolex Oral Solution | Bottle of 100 ml Oral Solution | Valid |
| 198761 | Roflooz 10gm Syrup | Bottle of 200 ml Syrup | Valid |
| 202749 | StayHappi Lactulose 10gm Syrup | Bottle of 100 ml Syrup | Valid |
| 205800 | Safex Liquid | Bottle of 100 ml Liquid | Valid |
| 206614 | Saflooz 10mg Syrup | Bottle of 100 ml Syrup | Valid |
| 210914 | Saflooz 10mg Syrup | Bottle of 200 ml Syrup | Valid |
| 235440 | Vimbiz 10gm Oral Solution | Bottle of 200 ml Oral Solution | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-lactulose-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lactulose the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 100 ml Syrup | 5 |
| Pack and dosage form | bottle of 200 ml Oral Solution | 4 |
| Pack and dosage form | bottle of 200 ml Syrup | 3 |
| Pack and dosage form | bottle of 100 ml Oral Solution | 2 |
| Pack and dosage form | bottle of 100 ml Oral Suspension | 1 |
| Pack and dosage form | bottle of 100 ml Liquid | 1 |
| Pack and dosage form | bottle of 300 ml Syrup | 1 |
| Pack and dosage form | bottle of 50 ml Oral Solution | 1 |
| Pack and dosage form | Other items: 2 | 2 |
| Strength (first ingredient only, as recorded) | Lactulose (10gm) | 14 |
| Strength (first ingredient only, as recorded) | Lactulose (3.35gm) | 3 |
| Strength (first ingredient only, as recorded) | Lactulose (10mg) | 2 |
| Strength (first ingredient only, as recorded) | Lactulose (1000mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lactulose-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (disease-level links, not label text): diabetes mellitus, diabetic ketoacidosis, appendicitis, galactosemia, glycogen storage disease, G6PD deficiency, cystinuria, glucose-galactose malabsorption.
- **Drug Interactions:** 533 interactions are recorded. The listed examples are mostly moderate, such as abiraterone, tramadol, acetazolamide, hydrocortisone, salbutamol, alfuzosin, hydrochlorothiazide, amiloride, amiodarone, amisulpride, anagrelide, propofol, apalutamide, apomorphine, triamcinolone, arsenic trioxide, lumefantrine, asenapine and atomoxetine. Sodium citrate is minor. The full list should be reviewed before any new use is planned.

Please refer to the package insert for warnings and label contraindications, which are not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The top-ranked prediction, acute urate nephropathy, has no trials, no literature and no plausible mechanism, so it is not actionable.
- Obstructive jaundice (and the overlapping bile duct disease) has a coherent mechanism and small clinical and animal studies. However, there are no registered trials, the clinical benefit is not conclusively shown, and some studies are negative or inconclusive. It is best treated as a research question, not a Go.

**To proceed, the following is needed:**
- Full-text review of the key obstructive jaundice studies, especially the 1991 randomised study (its results and the arms' outcomes were not available in the data compiled for this report)
- A literature search for newer or ongoing trials of lactulose in obstructive jaundice and perioperative renal protection
- Detailed mechanism of action data
- Package insert warnings and contraindications from the Indian licences, which block safety screening
- Review of the interaction profile and knowledge-graph contraindications (notably diabetes and galactosemia) for the target surgical population
- No further work on acute urate nephropathy, nephrolithiasis or exercise-induced malignant hyperthermia unless new supporting evidence emerges

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available from the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Enulose (lactulose) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa3aae7c-6f98-4fbb-85dc-32affe9874d5) |
| 2026-12-01 | "There are 20 valid single-ingredient licences and no cancelled ones." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

