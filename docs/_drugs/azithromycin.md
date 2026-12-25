---
layout: default
title: Azithromycin
parent: Model Prediction Only (L5)
nav_order: 85
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Azithromycin: predicted new indication Polyclonal hyperviscosity syndrome (evidence level L5). Approved use: Streptococcal infection, bacterial pneumonia…"
monitor_inn: "Azithromycin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "punctate epithelial keratoconjunctivitis", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder"]
---

# Azithromycin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Azithromycin: From Bacterial Infections to Polyclonal Hyperviscosity Syndrome
{: .text-alpha }

## One-Sentence Summary

Azithromycin is a macrolide antibiotic originally used for bacterial infections such as streptococcal and staphylococcal infections, bacterial pneumonia, and conjunctivitis.
The TxGNN model predicts it may be effective for **polyclonal hyperviscosity syndrome**, but **no clinical trials and no publications** currently support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Streptococcal infection, bacterial pneumonia, staphylococcal infection, conjunctivitis, and others (the approved indication text on the India licences is blank) |
| Predicted New Indication | Polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9981 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for azithromycin: "Azithromycin is a macrolide antibacterial drug. […] Azithromycin acts by binding to the 23S rRNA of the 50S ribosomal subunit of susceptible microorganisms inhibiting bacterial protein synthesis and impeding the assembly of the 50S ribosomal subunit." ([DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a), label version 2026-09-09; accessed 2026-11-19.) Based on known information, azithromycin is a macrolide antibiotic, its efficacy in bacterial infections is established, and its antibacterial action does not plausibly address the predicted condition.

Polyclonal hyperviscosity syndrome is caused by excess circulating immunoglobulins. Nothing in the data compiled for this report links azithromycin to this mechanism. The high score (0.9981) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The evidence supporting it is at the model-prediction level, so it should be treated as a hypothesis rather than a finding.

The other top-ranked predictions are also weakly supported:

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 2 | Hyperamylasemia | 0.9981 | L5 | A laboratory finding with heterogeneous causes; no supporting data |
| 3 | Congenital analbuminemia | 0.9979 | L5 | Rare genetic disorder; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence |
| 4 | Punctate epithelial keratoconjunctivitis | 0.9978 | L5 | Weak indirect rationale; the only paper is an unrelated microsporidial case report |
| 7 | Monoclonal gammopathy | 0.9961 | L5 | In vitro myeloma data suggest macrolides block autophagy; no efficacy data |
| 9 | Septicemic plague | 0.9952 | L5 | In vitro study showed poor azithromycin activity against *Yersinia pestis* |
| 10 | Congenital hematological disorder (sickle cell disease) | 0.9940 | L5 | Both sickle-cell trials were withdrawn with no enrollment |

Of these, the sickle cell disease direction (anti-inflammatory effects to reduce acute chest syndrome) and the myeloma/plasma cell direction have the most plausible hypotheses, but neither has clinical data yet.

## Clinical Trial Evidence

Currently no related clinical trials are registered for polyclonal hyperviscosity syndrome.

For reference, the lower-ranked prediction of congenital hematological disorder (sickle cell disease) has these trials:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02960503](https://clinicaltrials.gov/study/NCT02960503) | Phase 1/2 | Withdrawn | 0 | Macrolide therapy to improve FEV1 in adults with sickle cell disease; no data generated |
| [NCT02630394](https://clinicaltrials.gov/study/NCT02630394) | Phase 1 | Withdrawn | 0 | Azithromycin prophylaxis for acute chest syndrome in sickle cell disease; no data generated |
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | Recruiting | 5000 | General pharmacokinetics and safety of understudied drugs in children; not specific to this indication |

## Literature Evidence

Currently no related literature is available for polyclonal hyperviscosity syndrome.

For reference, the strongest items under the other predictions are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23546223](https://pubmed.ncbi.nlm.nih.gov/23546223/) | 2013 | Preclinical (in vitro) | Int J Oncol | Macrolides including azithromycin blocked autophagy flux and enhanced bortezomib cytotoxicity in myeloma cells |
| [8540736](https://pubmed.ncbi.nlm.nih.gov/8540736/) | 1995 | In vitro susceptibility | Antimicrob Agents Chemother | Azithromycin showed poor activity against 78 *Yersinia pestis* strains |
| [12698575](https://pubmed.ncbi.nlm.nih.gov/12698575/) | 2002 | Preclinical (animal) | Antibiot Khimioter | Azithromycin was highly active in experimental brucellosis |
| [26408070](https://pubmed.ncbi.nlm.nih.gov/26408070/) | 2015 | Systematic review (Cochrane) | Cochrane Database Syst Rev | Antibiotics for preventing lower respiratory tract infections in high-risk children; indirect relevance |

<!-- review:begin in-lt-20261225-azithromycin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Azithromycin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07436104](https://clinicaltrials.gov/study/NCT07436104) | Mortality Control Program for Economically Productive Age Group in Tribal Area of Melghat. | Phase 4 | Completed | 72564 | Mahatma Gandhi Tribal Hospital Karmgram Utavali Dharni Amaravati | 2004-01-01 – 2023-08-31 |
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Indian Council of Medical Research, Division of Epidemiology and Communicable Diseases | 2020-03-19 – 2038-09-30 |
| [NCT03871491](https://clinicaltrials.gov/study/NCT03871491) | Azithromycin-Prevention in Labor Use Study (A-PLUS) | Phase 3 | Completed | 58747 | Jawaharlal Nehru Medical College · Lata Medical Research Foundation | 2020-09-01 – 2022-09-30 |
| [NCT03130114](https://clinicaltrials.gov/study/NCT03130114) | Antibiotics for Children With Severe Diarrhoea | Phase 3 | Completed | 8268 | Centre for Public Health Kinetics | 2017-05-13 – 2020-01-15 |
| [NCT00643149](https://clinicaltrials.gov/study/NCT00643149) | A Multicenter, Randomized, Double-Blind, Double-Dummy Study Of Azithromycin SR Versus Amoxicillin For The Treatment Of Strep Throat In Children | Phase 3 | Completed | 693 | Pfizer Investigational Site | 2003-05 – 2004-03 |
| [NCT00644293](https://clinicaltrials.gov/study/NCT00644293) | A Multicenter, Randomized, Double-Blind, Double-Dummy Comparative Trial of Azithromycin Sustained Release Versus 3-Day Azithromycin for the Treatment… | Phase 3 | Completed | 598 | Pfizer Investigational Site | 2003-01 – 2004-04 |
| [NCT00644449](https://clinicaltrials.gov/study/NCT00644449) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Acute Symptoms of Chron… | Phase 3 | Completed | 551 | Pfizer Investigational Site | 2003-01 – 2004-03 |
| [NCT00643409](https://clinicaltrials.gov/study/NCT00643409) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Sinus Infections in Adu… | Phase 3 | Completed | 541 | Pfizer Investigational Site | 2003-01 – 2004-02 |
| [NCT00643227](https://clinicaltrials.gov/study/NCT00643227) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Clarithromycin Extended Release for the Treatment of Pneu… | Phase 3 | Completed | 504 | Pfizer Investigational Site | 2003-01 – 2004-03 |
| [NCT00643734](https://clinicaltrials.gov/study/NCT00643734) | A Multicenter, Randomized, Double-Blind, Double-Dummy Trial of Azithromycin SR Compared With Levofloxacin for the Treatment of Mild to Moderate Pneumo… | Phase 3 | Completed | 468 | Pfizer Investigational Site | 2003-04 – 2004-04 |
| [NCT00074841](https://clinicaltrials.gov/study/NCT00074841) | Trial of Azithromycin Plus Chloroquine Versus Sulfadoxine-Pyrimethamine Plus Chloroquine for the Treatment of Uncomplicated Malaria in India | Phase 2/3 | Completed | 230 | Pfizer Investigational Site | 2003-09 – 2005-01 |
| [NCT00282919](https://clinicaltrials.gov/study/NCT00282919) | A Three Day Trial of Azithromycin Plus Chloroquine for the Treatment of Uncomplicated Plasmodium Falciparum Malaria | Phase 2 | Completed | 110 | Pfizer Investigational Site | 2006-03 – 2008-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-azithromycin-1 -->

## India Market Information

Azithromycin is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not recorded on these licences.

<!-- review:begin in-lic-20261201p-azithromycin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Azithromycin is marketed in India with 20 valid single-ingredient registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-azithromycin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1928 | Azileb 250mg Tablet | Strip of 6 tablets | Valid |
| 3850 | AB 500mg Tablet | Strip of 3 tablets | Valid |
| 7184 | Azimo 500mg Tablet | Strip of 6 tablets | Valid |
| 7409 | Azimel 500mg Tablet | Strip of 3 tablets | Valid |
| 13673 | Azeewah 250mg Tablet | Strip of 6 tablets | Valid |
| 15324 | Azisai 500 Tablet | Strip of 3 tablets | Valid |
| 16792 | Azimycin 500mg Tablet | Strip of 3 tablets | Valid |
| 16924 | Azithen-XL 500 Tablet | Strip of 3 tablet xl | Valid |
| 17412 | Aziitech 500mg Tablet | Strip of 3 tablets | Valid |
| 18709 | Azelac 250mg Tablet | Strip of 6 tablets | Valid |
| 19154 | Azintra 100mg Tablet DT | Strip of 10 tablet dt | Valid |
| 20711 | Azeedaz 250mg Tablet | Strip of 6 tablets | Valid |
| 69365 | Direkt 250mg Tablet | Strip of 6 tablets | Valid |
| 81575 | Ezima 500mg Tablet | Strip of 3 tablets | Valid |
| 110932 | Izamed 500mg Tablet | Strip of 1 Tablet | Valid |
| 129612 | Loromycin 500mg Capsule | Strip of 3 capsules | Valid |
| 148642 | Mythro 200mg Syrup | Bottle of 15 ml Syrup | Valid |
| 247338 | Zithrokem 250mg Tablet | Strip of 6 tablets | Valid |
| 252244 | Zithnu 500mg Tablet | Strip of 3 tablets | Valid |
| 252751 | Zavicin 250mg Tablet | Strip of 6 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-azithromycin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Azithromycin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 6 tablets | 8 |
| Pack and dosage form | strip of 3 tablets | 7 |
| Pack and dosage form | strip of 3 capsules | 1 |
| Pack and dosage form | strip of 3 tablet xl | 1 |
| Pack and dosage form | bottle of 15 ml Syrup | 1 |
| Pack and dosage form | strip of 1 Tablet | 1 |
| Pack and dosage form | strip of 10 tablet dt | 1 |
| Strength (first ingredient only, as recorded) | Azithromycin (500mg) | 11 |
| Strength (first ingredient only, as recorded) | Azithromycin (250mg) | 7 |
| Strength (first ingredient only, as recorded) | Azithromycin (200mg) | 1 |
| Strength (first ingredient only, as recorded) | Azithromycin (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-azithromycin-1 -->

## Safety Considerations

- **Contraindications and disease associations (from the knowledge graph, not label text)**: long QT syndrome, familial long QT syndrome, torsades de pointes, liver disease, gallbladder disease, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, myasthenia gravis, neuromuscular junction disease, hearing disorder, and auditory system disease.
- **Drug Interactions**: 235 interactions were identified. The major-severity ones among those listed are:
  - Cisapride (Major)
  - Dolasetron (Major)
  
  Moderate interactions include famotidine, loperamide, clarithromycin, levofloxacin, granisetron, and aluminum and magnesium antacids, as well as several laxatives. Many of the QT-related interactions are consistent with the long QT contraindications above.

Package insert warnings were not available for this report, so please refer to the package insert for the full safety profile.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The 0.9981 TxGNN score for polyclonal hyperviscosity syndrome comes from the TxGNN model (deep learning) only and may reflect similarities the model learned between related diseases, not biological evidence. There are no trials or publications, and azithromycin's antibacterial action does not plausibly address hyperviscosity caused by excess immunoglobulins. No prediction on the list currently reaches the level of evidence needed to advance. Sickle cell disease and plasma cell disorders are the only directions worth tracking as research questions.

**To proceed, the following is needed:**
- Mechanism of action data for azithromycin to allow a mechanistic-link analysis
- Package insert warnings and contraindications from the India regulator, which are currently missing and block safety screening
- Any experimental or clinical evidence for the predicted indication; otherwise, redirect effort to the sickle cell disease (anti-inflammatory) or plasma cell disorder hypotheses
- A QT-prolongation and drug-interaction risk assessment if any new indication moves forward

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zithromax (azithromycin dihydrate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8d24bacb-feff-4c6a-b8df-625e1435387a) |
| 2026-12-01 | "Azithromycin is marketed in India with 20 valid single-ingredient registrations." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

