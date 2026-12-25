---
layout: default
title: Folic Acid
parent: Model Prediction Only (L5)
nav_order: 377
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Folic Acid: predicted new indication Biotin metabolic disease (evidence level L5). Approved use: Vitamin deficiency disorder"
monitor_inn: "Folic acid"
predicted_indications: ["biotin metabolic disease"]
---

# Folic Acid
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

## Folic Acid: From Vitamin Deficiency and Anemia to Biotin Metabolic Disease
{: .text-alpha }

## One-Sentence Summary

Folic acid (vitamin B9) is originally used to treat vitamin deficiency disorders and deficiency-related anemias, including folic acid deficiency anemia.
The TxGNN model predicts it may be relevant to **biotin metabolic disease**, but there are **no registered clinical trials** and the **20 publications** found are mostly general reviews on vitamins, not direct evidence for this use.
The prediction is best treated as a model-generated hypothesis only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Vitamin deficiency disorder; folic acid deficiency anemia; iron deficiency anemia; hypochromic anemia; deficiency anemia; microcytic anemia (the approved indication text on the India licences is blank) |
| Predicted New Indication | Biotin metabolic disease |
| TxGNN Prediction Score | 0.9949 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for folic acid: "Folic acid acts on megaloblastic bone marrow to produce a normoblastic marrow. In man, an exogenous source of folate is required for nucleoprotein synthesis and the maintenance of normal erythropoiesis. Folic acid is the precursor of tetrahydrofolic acid, which is involved as a cofactor for transformylation reactions in the biosynthesis of purines and thymidylates of nucleic acids." ([DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1), label version 2026-10-05; accessed 2026-11-19.) Based on known information, folic acid is a water-soluble B vitamin that acts as a cofactor precursor in one-carbon metabolism. Its efficacy in folate-deficiency anemia is well established.

The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Folic acid (B9) and biotin (B7) are both B vitamins involved in cellular metabolism.

The mechanistic link is weak, though. Folic acid cannot replace biotin in biotin-dependent carboxylases. Biotin metabolic diseases, such as biotinidase deficiency and holocarboxylase synthetase deficiency, are treated with pharmacologic doses of biotin itself. No direct mechanism by which folic acid would correct the underlying defect was identified. The score is therefore more likely a "same vitamin family" association than a real therapeutic signal.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No randomized trials or studies directly testing folic acid in biotin metabolic disease were found. The most relevant items are reviews that discuss several vitamins together.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23622402](https://pubmed.ncbi.nlm.nih.gov/23622402/) | 2013 | Review | Handb Clin Neurol | Vitamin-responsive disorders (cobalamin, folate, biotin, B1, E); catalytic roles of vitamin cofactors and inborn errors of vitamin metabolism |
| [38203763](https://pubmed.ncbi.nlm.nih.gov/38203763/) | 2024 | Review | Int J Mol Sci | Vitamin B12 deficiency and the nervous system; B12 links to biotin and folate in biochemical reactions |
| [37123774](https://pubmed.ncbi.nlm.nih.gov/37123774/) | 2023 | Review | Cureus | Vitamins and type 2 diabetes; lower thiamine, pyridoxine and biotin levels in diabetes |
| [25388747](https://pubmed.ncbi.nlm.nih.gov/25388747/) | 2015 | Review | Endocr Metab Immune Disord Drug Targets | Individual and combined vitamins in type 2 diabetes |
| [41692080](https://pubmed.ncbi.nlm.nih.gov/41692080/) | 2026 | Review | Clin Dermatol | B vitamins in dermatology; roles in cellular metabolism and erythrocyte synthesis |
| [14989256](https://pubmed.ncbi.nlm.nih.gov/14989256/) | 2004 | Review | Arch Biochem Biophys | Micronutrient supplementation and DNA damage; deficiencies in B12, folic acid, B6 and others |
| [7027768](https://pubmed.ncbi.nlm.nih.gov/7027768/) | 1981 | Review | Acta Vitaminol Enzymol | Vitamins in metabolic diseases: malabsorption, metabolic errors, and vitamin-dependent syndromes |
| [13199008](https://pubmed.ncbi.nlm.nih.gov/13199008/) | 1954 | Animal study | Biol Latina | Combined biotin and folic acid deficiency induced in rats on a purified diet |
| [16183151](https://pubmed.ncbi.nlm.nih.gov/16183151/) | 2006 | Animal study | Int J Cardiol | Folic acid reduced VCAM-1 expression in rats with hyperhomocysteinemia (not biotin-related) |
| [21496936](https://pubmed.ncbi.nlm.nih.gov/21496936/) | 2011 | Clinical study | Diabetes Res Clin Pract | Micronutrient supplementation and neuropathy scores in type 2 diabetes |

---

<!-- review:begin in-lt-20261225-folic_acid-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Folic Acid is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02644499](https://clinicaltrials.gov/study/NCT02644499) | Comparison of Combination Disease Modifying Antirheumatic Drugs With Methotrexate Therapy in Early Rheumatoid Arthritis | Phase 4 | Completed | 186 | Jawaharlal Institute of Postgraduate Medical Education & Research (JIPMER) | 2015-12-31 – 2017-09-15 |
| [NCT01583959](https://clinicaltrials.gov/study/NCT01583959) | Study of Different Doses of Folic Acid in Combination With Methotrexate in Rheumatoid Arthritis | Phase 4 | Completed | 100 | New OPD, #3035, Level 3, Rheumatology Clinic, Tuesday and Friday | 2012-04 – 2013-12 |
| [NCT05590260](https://clinicaltrials.gov/study/NCT05590260) | Prevention of Iron Deficiency Anemia Post-delivery | Phase 3 | Completed | 4857 | Lata Medical Research Foundation · KLE Society's Jawaharlal Nehru Medical College | 2023-05-30 – 2025-07-28 |
| [NCT01061736](https://clinicaltrials.gov/study/NCT01061736) | Evaluation of Sarilumab (SAR153191/REGN88) on Top of Methotrexate in Rheumatoid Arthritis Patients | Phase 2/3 | Completed | 1675 | Investigational Site Number 356015 · Investigational Site Number 356007 · Investigational Site Number 356003 and 9 more | 2010-03 – 2013-10 |
| [NCT01711359](https://clinicaltrials.gov/study/NCT01711359) | A Study in Participants With Moderate to Severe Rheumatoid Arthritis | Phase 3 | Completed | 588 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-11 – 2015-08 |
| [NCT02762838](https://clinicaltrials.gov/study/NCT02762838) | Comparative Clinical Trial of Efficacy and Safety of BCD-055 and Remicade® in Combination With Methotrexate in Patients With Active Rheumatoid Arthrit… | Phase 3 | Completed | 426 | Shalby Hospital · Sapthagiri Institute of Medical Sciences and Research Centre · S.P Medical College & A.G. of Hospitals and 3 more | 2016-01 – 2018-07 |
| [NCT02930343](https://clinicaltrials.gov/study/NCT02930343) | Comparison of Disease Modifying Antirheumatic Drugs Therapy in Patients With RA Failing Methotrexate Monotherapy | Phase 3 | Terminated | 136 | Department of Clinical Immunology , Jawaharlal Institute of Post graduate Medical Educationa and Research | 2016-09 – 2018-08 |
| [NCT00781196](https://clinicaltrials.gov/study/NCT00781196) | Folic Acid Supplementation in Phenytoin Induced Gingival Overgrowth | Phase 3 | Completed | 120 | All India Institute of Medical Sciences | 2008-05 – 2009-07 |
| [NCT02786823](https://clinicaltrials.gov/study/NCT02786823) | Effect of Folic Acid and Vitamin B12 Supplementation in Subjects With Type 2 Diabetes | Phase 2/3 | Completed | 80 | All India Institute of Medical Sciences, Bhubaneswar | 2017-05-01 – 2017-09-15 |
| [NCT02318446](https://clinicaltrials.gov/study/NCT02318446) | Efficacy Study of Folic Acid Supplementation in Adolescent Epileptics | Phase 3 | Unknown | 36 | Smt. Kashibai Navale Medical College and General Hospital | 2015-03 – 2016-05 |
| [NCT00717730](https://clinicaltrials.gov/study/NCT00717730) | Folic Acid and Vitamin B12 in Young Indian Children | Phase 2 | Completed | 1000 | Society for Essential Health Action and Training | 2010-01 – 2011-09 |
| [NCT01490944](https://clinicaltrials.gov/study/NCT01490944) | Impact of Vitamin B12 Supplementation With Iron and Folic Acid on Adolescent Girls | Phase 2 | Unknown | 360 | Kirti Nagar Slums | 2012-01 – 2013-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 17 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-folic_acid-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is blank in the data compiled for this report.

<!-- review:begin in-lic-20261124c-folic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Folic acid has 20 valid single-ingredient licences in India, none cancelled." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-folic_acid-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 10389 | Amyvit Plus Injection | Vial of 1 Injection | Valid |
| 13723 | Alfolic 5mg Tablet | Strip of 10 tablets | Valid |
| 34296 | CB12 Injection | Vial of 2 ml Injection | Valid |
| 41384 | Coba C Injection | Vial of 1 Injection | Valid |
| 84545 | Folicel Tablet | Strip of 30 tablets | Valid |
| 84717 | Folistar Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 85345 | Folcin 2 Injection | Ampoule of 1 ml Injection | Valid |
| 85641 | Folistat 5mg Tablet | Strip of 10 tablets | Valid |
| 86303 | Folimet 5mg Tablet | Strip of 10 tablets | Valid |
| 90193 | Folifred Tablet | Strip of 10 tablets | Valid |
| 137564 | Mecolight C Injection | Vial of 1 Injection | Valid |
| 151649 | Neurorex AMP Injection | Box of 1 Injection | Valid |
| 186909 | Rifol 5mg Tablet | Strip of 10 tablets | Valid |
| 187297 | Rolifol-Dha Softgel Capsule | Strip of 15 soft gelatin capsules | Valid |
| 222153 | Tradnerv C Injection | Vial of 1 Injection | Valid |
| 230412 | Ultrafolin Tablet | Strip of 10 tablets | Valid |
| 231156 | UPF 5mg Tablet | Strip of 10 tablets | Valid |
| 231606 | Unifol 15 mcg/500 mcg Injection | Vial of 10 ml Injection | Valid |
| 234510 | Vufol 5mg Tablet | Strip of 10 tablets | Valid |
| 235066 | Vegecob-C Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Both oral (tablets, soft gelatin capsules) and injectable forms are marketed.

---

<!-- review:begin in-lf-20261225-folic_acid-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Folic Acid the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | vial of 1 Injection | 5 |
| Pack and dosage form | strip of 30 tablets | 1 |
| Pack and dosage form | strip of 15 soft gelatin capsules | 1 |
| Pack and dosage form | strip of 10 soft gelatin capsules | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Pack and dosage form | ampoule of 1 ml Injection | 1 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Pack and dosage form | Other items: 1 | 1 |
| Strength (first ingredient only, as recorded) | Folic Acid (5mg) | 10 |
| Strength (first ingredient only, as recorded) | Folic Acid (0.7mg) | 8 |
| Strength (first ingredient only, as recorded) | Folic Acid (1.5mg) | 1 |
| Strength (first ingredient only, as recorded) | Folic Acid (15mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-folic_acid-1 -->

## Safety Considerations

- **Drug Interactions**: 430 interactions were recorded. Most are of unknown severity. The only graded ones are Pancrelipase (Moderate) and Sulfasalazine (Minor). Other listed agents include metformin, omeprazole, pantoprazole, lansoprazole, glimepiride, prednisone, simvastatin and mesalazine, all of unknown severity.
- **Disease-related cautions (knowledge graph, not label text)**: The graph links folic acid to contraindication-type relationships with several conditions, including kidney disease, nephrolithiasis, peptic ulcer disease, diabetes mellitus, inflammatory bowel disease, ulcerative colitis, sickle cell anemia, hemolytic anemia, hereditary hemochromatosis, Wilson disease and hypercalcemia. These come from a model graph and have not been verified against package inserts. They should be reviewed with caution.

Package insert warnings and contraindications for India were not available and need to be obtained.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score (L5). There are no clinical trials, and the literature is general vitamin reviews with no direct evidence. Folic acid cannot substitute for biotin, and biotin metabolic diseases are already treated with biotin itself.

**To proceed, the following is needed:**
- A plausible biological mechanism showing how folic acid could affect biotin-dependent pathways (e.g., biotinidase or holocarboxylase synthetase deficiency)
- Mechanism of action data for folic acid
- Preclinical or clinical studies directly testing this use
- Package insert warnings and contraindications from the India regulator, to allow safety screening
- A review of the graph-derived disease cautions against label information

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Quiofic (folic acid) prescribing information, Solubiomix, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b868b314-591d-458b-be82-2bcd0b73cce1) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

