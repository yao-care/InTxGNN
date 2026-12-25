---
layout: default
title: Levofloxacin
parent: Model Prediction Only (L5)
nav_order: 487
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Levofloxacin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder"]
description: "Levofloxacin: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). In India: at least 20 listed products"
---

# Levofloxacin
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

## Levofloxacin: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Levofloxacin is a broad-spectrum fluoroquinolone antibacterial that is marketed in India as oral tablets.
The TxGNN model predicts it may be useful for **punctate epithelial keratoconjunctivitis**, with a score of 0.9992.
Evidence is very thin: **0 clinical trials** and **1 publication** (an outbreak report that does not test levofloxacin).

<!-- review:begin in-lic-20261124c-levofloxacin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Levofloxacin is a broad-spectrum fluoroquinolone antibacterial that is marketed in India as single-ingredient oral tablets." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-levofloxacin-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for levofloxacin: "Levofloxacin is a member of the fluoroquinolone class of antibacterial agents. […] Levofloxacin is the L-isomer of the racemate, ofloxacin, a quinolone antimicrobial agent. The antibacterial activity of ofloxacin resides primarily in the L-isomer. The mechanism of action of levofloxacin and other fluoroquinolone antimicrobials involves inhibition of bacterial topoisomerase IV and DNA gyrase (both of which are type II topoisomerases), enzymes required for DNA replication, transcription, repair and recombination." ([DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5), label version 2026-11-05; accessed 2026-11-19.) Based on its drug class, levofloxacin is a fluoroquinolone that kills bacteria by inhibiting bacterial DNA replication enzymes. Because it works against a broad range of bacteria, applying it to infections of the ocular surface is plausible.

The only retrieved paper is a report of a microsporidial keratoconjunctivitis outbreak linked to swimming-pool water in Taiwan. Microsporidia are intracellular, fungi-related organisms that fluoroquinolones do not reliably treat. The paper therefore gives no support for efficacy.

The very high TxGNN score most likely reflects the model's closeness to other eye-surface infection and inflammation conditions, not direct evidence. The prediction should be treated as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30055152](https://pubmed.ncbi.nlm.nih.gov/30055152/) | 2018 | Outbreak report | American Journal of Ophthalmology | Microsporidial keratoconjunctivitis outbreak tied to contaminated swimming-pool water in Taiwan. It does not evaluate levofloxacin treatment. |

<!-- review:begin in-lt-20261225-levofloxacin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Levofloxacin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Apollo Main Hospital · Apollo First Med Hospital · Apollo Vanagaram Hospital and 1 more | 2016-04-11 – 2029-02 |
| [NCT07947056](https://clinicaltrials.gov/study/NCT07947056) | A Clinical Trial to Improve Treatment Outcomes Among Persons With Drug Sensitive Pulmonary TB Treated With 4 or 6 Months of High Dose Rifampicin Conta… | Phase 3 | Recruiting | 2500 | All India Institute of Medical Sciences(AIIMS), Mangalagiri · All India Institute of Medical Sciences, Guwahati · Govt. PDU Medical College and 12 more | 2026-06-06 – 2029-12 |
| [NCT02754765](https://clinicaltrials.gov/study/NCT02754765) | Evaluating Newly Approved Drugs for Multidrug-resistant TB | Phase 3 | Completed | 754 | Aundh Chest Hospital | 2016-12 – 2023-06 |
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | National Institute of TB and Respiratory Diseases | 2018-03-21 – 2022-01-20 |
| [NCT02409290](https://clinicaltrials.gov/study/NCT02409290) | The Evaluation of a Standard Treatment Regimen of Anti-tuberculosis Drugs for Patients With MDR-TB | Phase 3 | Completed | 588 | BJ Medical College Civil Hospital · The National Institute for Research in Tuberculosis · Rajan Babu Institute for Pulmonary Medicine and Tuberculosis | 2016-03 – 2023-05-02 |
| [NCT00644449](https://clinicaltrials.gov/study/NCT00644449) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Acute Symptoms of Chron… | Phase 3 | Completed | 551 | Pfizer Investigational Site | 2003-01 – 2004-03 |
| [NCT00643409](https://clinicaltrials.gov/study/NCT00643409) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Sinus Infections in Adu… | Phase 3 | Completed | 541 | Pfizer Investigational Site | 2003-01 – 2004-02 |
| [NCT00643734](https://clinicaltrials.gov/study/NCT00643734) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Mild to Moderate Pneumo… | Phase 3 | Completed | 468 | Pfizer Investigational Site | 2003-04 – 2004-04 |
| [NCT03003273](https://clinicaltrials.gov/study/NCT03003273) | Early Stoppage Versus Continuation of Antimicrobial Therapy in Low Risk Pediatric Cancer Patients With Febrile Neutropenia, Before Recovery of Counts:… | Phase 3 | Terminated | 142 | Department of Medical Oncology, AIIMS | 2017-01 – 2018-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 9 trials found, 9 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-levofloxacin-1 -->

## India Market Information

The record may be partial.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 11175 | Avulox 500mg Tablet | Strip of 10 tablets | Valid |
| 66405 | Decaflox 500mg Tablet | Strip of 10 tablets | Valid |
| 75606 | Evabit 500mg Tablet | Strip of 10 tablets | Valid |
| 79798 | Elev 250mg Tablet | Strip of 10 tablets | Valid |
| 82302 | Elvox 500mg Tablet | Strip of 5 tablets | Valid |
| 122062 | Lquin 750 Tablet | Strip of 5 tablets | Valid |
| 127653 | L Bakterie 500mg Tablet | Strip of 10 tablets | Valid |
| 128899 | Livopen 250mg Tablet | Strip of 10 tablets | Valid |
| 131798 | Lefloxil 500 Tablet | Strip of 10 tablets | Valid |
| 132195 | Livoxit 500mg Tablet | Strip of 10 tablets | Valid |
| 133310 | Lefoq 250mg Tablet | Strip of 10 tablets | Valid |
| 133341 | Levoase 500mg Tablet | Strip of 10 tablets | Valid |
| 171676 | Ofladea 500mg Tablet | Strip of 10 tablets | Valid |
| 192687 | R-Levo 250 Tablet | Strip of 10 tablets | Valid |
| 197875 | Rinlevo 500mg Tablet | Strip of 10 tablets | Valid |
| 199122 | Ryvlox 500mg Tablet | Strip of 10 tablets | Valid |
| 212618 | Selevo OZ 250mg/500mg Tablet | Strip of 10 tablets | Valid |
| 225191 | Tri Alevo 250mg Tablet | Strip of 10 tablets | Valid |
| 238899 | Volflox 500mg Tablet | Strip of 10 tablets | Valid |
| 241417 | Voxquin OZ 250mg/500mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All listed products are oral tablets. No topical or ophthalmic formulation appears in the local records, which matters for an ocular surface indication.

<!-- review:begin in-lf-20261225-levofloxacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Levofloxacin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | strip of 5 tablets | 2 |
| Strength (first ingredient only, as recorded) | Levofloxacin (500mg) | 12 |
| Strength (first ingredient only, as recorded) | Levofloxacin (250mg) | 7 |
| Strength (first ingredient only, as recorded) | Levofloxacin (750mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-levofloxacin-1 -->

## Safety Considerations

- **Drug Interactions**: 434 interactions are recorded. Major-level examples include tramadol and hydrocortisone. Moderate-level examples include metformin, pioglitazone, alogliptin, ibuprofen, ketorolac, famotidine, ethinylestradiol, salbutamol, formoterol and adenosine.
- **Conditions flagged for caution** (not taken from label text): long QT syndrome and torsades de pointes, epilepsy, liver disease and drug-induced liver injury, tendinitis, peripheral neuropathy, myasthenia gravis, diabetes (including ketoacidosis), impaired renal function, rhabdomyolysis, *Clostridium difficile* colitis, and several blood-count disorders (thrombocytopenia, leukopenia, anemia, pancytopenia).

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence level is L5. The only paper concerns a microsporidial outbreak, a cause fluoroquinolones are not expected to treat, and no trial tests levofloxacin for this condition. The high score alone does not justify moving forward.

**To proceed, the following is needed:**
- Evidence that links levofloxacin to bacterial causes of punctate epithelial keratoconjunctivitis, such as clinical or microbiological studies
- Detailed mechanism of action data
- A route-compatibility assessment, since only oral tablets are recorded locally and no ocular formulation is listed
- Package insert warnings and contraindications to complete the safety screen

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: levofloxacin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=814450ae-439e-4a5d-8c60-9b21b6f14be5) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 9 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

