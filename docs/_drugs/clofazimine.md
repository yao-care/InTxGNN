---
layout: default
title: Clofazimine
parent: Model Prediction Only (L5)
nav_order: 200
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Clofazimine: predicted new indication Pneumocystosis (evidence level L5). Approved use: Pyoderma gangrenosum, leprosy, multibacillary leprosy"
monitor_inn: "Clofazimine"
predicted_indications: ["pneumocystosis", "malaria", "gastrin secretion abnormality"]
---

# Clofazimine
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

## Clofazimine: From Pyoderma Gangrenosum and Leprosy to Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Clofazimine is an anti-leprosy drug, originally used for leprosy (including multibacillary leprosy) and pyoderma gangrenosum.
The TxGNN model predicts it may be effective for **Pneumocystosis**, but **no clinical trials** and only **3 publications** are available, none of which show clofazimine acting against Pneumocystis.
This prediction rests on the model alone and should be treated as a hypothesis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pyoderma gangrenosum, leprosy, multibacillary leprosy (approved indication text is not listed in the Indian licence records) |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (11 of 11) – CDSCO approval status is not included in this data |
| Number of Listed Products | 11 (valid: 11) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for clofazimine: "LAMPRENE is an anti-mycobacterial drug. […] Clofazimine exerts a slow bactericidal effect on Mycobacterium leprae (Hansen’s bacillus). Clofazimine inhibits mycobacterial growth and binds preferentially to mycobacterial DNA. Clofazimine also exerts anti-inflammatory properties in treating erythema nodosum leprosum reactions." ([DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250), label version 2026-08-17; accessed 2026-11-19.) Based on known information, clofazimine is a long-established antimycobacterial agent used in multidrug leprosy therapy, and its efficacy in leprosy is established.

No credible mechanistic link to Pneumocystis has been established. The three papers retrieved concern opportunistic infections in AIDS in general, clofazimine as prophylaxis against *Mycobacterium avium* complex (MAC), and a case report of *M. kansasii* infection that was complicated by *Pneumocystis* pneumonia. In these papers, Pneumocystis is a co-occurring condition in people with AIDS, not a target of clofazimine.

The high score (0.9990) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, such as AIDS-related opportunistic infections, not biological evidence of antifungal activity.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8501340](https://pubmed.ncbi.nlm.nih.gov/8501340/) | 1993 | Randomised open-label trial (MAC prophylaxis, not Pneumocystis-specific) | J Infect Dis | Clofazimine 50 mg tested as prophylaxis against disseminated MAC in 110 HIV patients, who had a prior Pneumocystis pneumonia episode or CD4 ≤100/mm³. The target was MAC, not Pneumocystis. |
| [2714863](https://pubmed.ncbi.nlm.nih.gov/2714863/) | 1989 | Case report | Infection | AIDS patient with *M. kansasii* lung disease complicated by Pneumocystis pneumonia. Recovered on a regimen including clofazimine; Pneumocystis was treated with trimethoprim-sulfamethoxazole. |
| [11363899](https://pubmed.ncbi.nlm.nih.gov/11363899/) | 1996 | Review | PI Perspective | General update on opportunistic infections. No Pneumocystis-specific efficacy for clofazimine. |

---

<!-- review:begin in-lt-20261225-clofazimine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Clofazimine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02754765](https://clinicaltrials.gov/study/NCT02754765) | Evaluating Newly Approved Drugs for Multidrug-resistant TB | Phase 3 | Completed | 754 | Aundh Chest Hospital | 2016-12 – 2023-06 |
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | National Institute of TB and Respiratory Diseases | 2018-03-21 – 2022-01-20 |
| [NCT02409290](https://clinicaltrials.gov/study/NCT02409290) | The Evaluation of a Standard Treatment Regimen of Anti-tuberculosis Drugs for Patients With MDR-TB | Phase 3 | Completed | 588 | BJ Medical College Civil Hospital · The National Institute for Research in Tuberculosis · Rajan Babu Institute for Pulmonary Medicine and Tuberculosis | 2016-03 – 2023-05-02 |
| [NCT03896685](https://clinicaltrials.gov/study/NCT03896685) | Evaluating Newly Approved Drugs in Combination Regimens for Multidrug-Resistant TB With Fluoroquinolone Resistance (endTB-Q) | Phase 3 | Completed | 323 | Aundh Chest Hospital | 2020-04-06 – 2024-12-31 |
| [NCT04311502](https://clinicaltrials.gov/study/NCT04311502) | Clofazimine- and Rifapentine-Containing Treatment Shortening Regimens in Drug-Susceptible Tuberculosis: The CLO-FAST Study | Phase 2 | Terminated | 104 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2021-11-05 – 2025-06-24 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-clofazimine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 34999 | Clofozine 100mg Capsule | Box of 100 capsules | Valid |
| 39679 | Clofros 100mg Capsule | Strip of 10 capsules | Valid |
| 40009 | Clofros 50mg Capsule | Strip of 10 capsules | Valid |
| 40922 | Clofozine 50mg Capsule | Box of 100 capsules | Valid |
| 43576 | Clofaz 100mg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 44281 | Clofaz 50mg Capsule | Strip of 10 capsules | Valid |
| 86739 | Feza 50 Capsule | Strip of 10 capsules | Valid |
| 88207 | Fazim 50mg Capsule | Strip of 10 capsules | Valid |
| 103777 | Hansepran 100 Capsule | Strip of 10 capsules | Valid |
| 123980 | Lepromine 50mg Capsule | Strip of 10 capsules | Valid |
| 126401 | Lepromine 100mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, clofazimine is recorded as oral capsules. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-clofazimine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 11 valid single-ingredient registrations in total, all oral capsules." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-clofazimine-1 -->

---

<!-- review:begin in-lf-20261225-clofazimine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Clofazimine the data hold 11 product entries; entries not marked as discontinued: 11; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 8 |
| Pack and dosage form | box of 100 capsules | 2 |
| Pack and dosage form | strip of 10 soft gelatin capsules | 1 |
| Strength (first ingredient only, as recorded) | Clofazimine (50mg) | 6 |
| Strength (first ingredient only, as recorded) | Clofazimine (100mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 11 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-clofazimine-1 -->

## Safety Considerations

- **Contraindications (not label text)**: liver disease, gallbladder disease, diarrheal disease, active peptic ulcer disease, digestive system disease, intestinal disease, splenic infarction, splenic disease, hypersplenism.
- **Drug Interactions**: 111 interactions were found in total. Notable ones:
  - **Major**: cisapride, dolasetron
  - **Moderate**: famotidine, loperamide, bisacodyl, clarithromycin, levofloxacin, ondansetron, granisetron, palonosetron, and several laxatives (e.g. lactulose, magnesium hydroxide, polyethylene glycol)
  - **Minor**: metronidazole

Package insert warnings and contraindications were not available for this report; please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but there are no clinical trials and no literature showing clofazimine activity against Pneumocystis. The evidence is model-only (L5), and the literature mentions Pneumocystis only as a co-occurring condition.

**To proceed, the following is needed:**
- Mechanism of action data for clofazimine
- In vitro evidence of activity against *Pneumocystis* species
- Package insert warnings and contraindications from the Indian regulator
- A safety review of the gastrointestinal and splenic associations, and of the major interactions (cisapride, dolasetron)

---

### Other Predicted Indications (for reference)

- **Malaria (score 0.9960, Evidence Level L4, Research Question):** Only indirect preclinical support exists, such as in vitro antiplasmodial activity of clofazimine analogues (PMID 29026393). The other retrieved papers concern tuberculosis regimens or unrelated compounds. No malaria trials are registered.
- **Gastrin secretion abnormality (score 0.9960, Evidence Level L5, Hold):** No trials or literature are available, so the prediction is entirely unsupported.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lamprene (clofazimine) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e07448f-f888-4747-80ab-570c1b621250) |
| 2026-12-01 | "There are 11 valid single-ingredient registrations in total, all oral capsules." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 11 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

