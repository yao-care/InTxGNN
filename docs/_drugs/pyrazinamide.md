---
layout: default
title: Pyrazinamide
parent: Model Prediction Only (L5)
nav_order: 713
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Pyrazinamide: predicted new indication Infectious otitis media (evidence level L5). Approved use: Pulmonary tuberculosis, meningeal tuberculosis, tuberculous meningitis"
monitor_inn: "Pyrazinamide"
predicted_indications: ["infectious otitis media", "middle ear disease", "otosalpingitis", "chronic otitis media", "suppurative otitis media", "non-suppurative otitis media", "middle ear cholesterol granuloma", "allergic otitis media", "Lyme disease", "infectious otitis interna"]
---

# Pyrazinamide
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

## Pyrazinamide: From Tuberculosis to Infectious Otitis Media
{: .text-alpha }

## One-Sentence Summary

Pyrazinamide is a first-line anti-tuberculosis drug, originally used for pulmonary tuberculosis and tuberculous meningitis.
The TxGNN model predicts it may be effective for **infectious otitis media** with a very high score, but **no clinical trials and no publications** directly support this prediction.
The only supporting literature across the ear-related predictions concerns rare **tuberculous** middle ear infection, which is an extension of the existing TB indication rather than true repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary tuberculosis, meningeal tuberculosis, tuberculous meningitis (the approved indication text in the India licence records is empty) |
| Predicted New Indication | Infectious otitis media |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pyrazinamide as: Fatty acid synthase inhibitor; 70S ribosome inhibitor ([ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, pyrazinamide is a component of standard multidrug anti-tuberculosis therapy. Its efficacy in tuberculosis is established, and it is active only against *Mycobacterium tuberculosis*, through the acid-dependent activity of its metabolite pyrazinoic acid.

The prediction for infectious otitis media is **not mechanistically convincing**. Pyrazinamide has no recognised activity against the usual otitis media pathogens (*S. pneumoniae*, *H. influenzae*, *M. catarrhalis*). The high score comes from the TxGNN model (deep learning) and most likely reflects similarities the model learned between related diseases, such as tuberculous otitis, not biological evidence or a validated mechanism.

Other ear-related predictions fall into two groups:
- **Tuberculous subsets** (middle ear disease, chronic and suppurative otitis media): pyrazinamide is already part of anti-TB regimens, so this extends the approved TB indication to an extrapulmonary site.
- **Non-infectious or non-mycobacterial conditions** (non-suppurative, allergic, cholesterol granuloma): there is no plausible mechanism. The scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for infectious otitis media or any of the other top-10 predicted indications.

---

## Literature Evidence

No literature was retrieved for infectious otitis media. The table below lists the most relevant publications retrieved for closely related predictions (middle ear disease and chronic otitis media). All are low-tier evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26785789](https://pubmed.ncbi.nlm.nih.gov/26785789/) | 2013 | Case report | Int J Mycobacteriol | Nasal and middle ear tuberculosis in a 55-year-old woman, treated with rifampicin, isoniazid and pyrazinamide for 9 months; no recurrence after one year |
| [15168420](https://pubmed.ncbi.nlm.nih.gov/15168420/) | 2004 | Case report | Am J Kidney Dis | Tuberculous otitis media in a renal transplant recipient after repeated empiric antibiotic courses |
| [41783873](https://pubmed.ncbi.nlm.nih.gov/41783873/) | 2026 | Case report | Cureus | Tuberculous otitis media presenting as otorrhea; delayed diagnosis because of rarity |
| [8011030](https://pubmed.ncbi.nlm.nih.gov/8011030/) | 1994 | Clinical observation | Laryngo-Rhino-Otologie | 12 patients with TB first found in the head and neck area, one with middle ear involvement |
| [21439219](https://pubmed.ncbi.nlm.nih.gov/21439219/) | 2011 | Animal study (mouse) | J Am Assoc Lab Anim Sci | Torticollis in TB-infected mice, including some on pyrazinamide-containing regimens; not a treatment-efficacy study |

---

<!-- review:begin in-lt-20261225-pyrazinamide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pyrazinamide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01380080](https://clinicaltrials.gov/study/NCT01380080) | REMEMBER: Reducing Early Mortality & Morbidity by Empiric Tuberculosis (TB) Treatment | Phase 4 | Completed | 851 | YRG CARE Medical Ctr., VHS Chennai CRS · BJ Medical College CRS | 2011-10 – 2016-04 |
| [NCT00405301](https://clinicaltrials.gov/study/NCT00405301) | Study of Safety and Efficacy of Different Regimes of Reintroduction of Anti-TB Drugs in Anti-TB Drugs Induced Liver Damage | Phase 4 | Completed | 175 | Sri Venkateswara Institute of Medical Sciences · All India Institute of Medical Sciences | 2006-12 – 2008-12 |
| [NCT00864383](https://clinicaltrials.gov/study/NCT00864383) | Controlled Comparison of Two Moxifloxacin Containing Treatment Shortening Regimens in Pulmonary Tuberculosis | Phase 3 | Completed | 1931 | Nirmal Kumar Jain · Mahatma Gandhi Medical College& Hospital · Ram-Tej Hospital, and 27 more | 2008-01 – 2014-02 |
| [NCT06253715](https://clinicaltrials.gov/study/NCT06253715) | Shortened Regimen for Drug-susceptible TB in Children | Phase 3 | Recruiting | 860 | Indian Council of Medical Research - National Institute for Research in Tuberculosis · Dr. D.Y. Patil Medical College, Hospital and Research Center | 2025-01-15 – 2027-09-30 |
| [NCT02754765](https://clinicaltrials.gov/study/NCT02754765) | Evaluating Newly Approved Drugs for Multidrug-resistant TB | Phase 3 | Completed | 754 | Aundh Chest Hospital | 2016-12 – 2023-06 |
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | National Institute of TB and Respiratory Diseases | 2018-03-21 – 2022-01-20 |
| [NCT02409290](https://clinicaltrials.gov/study/NCT02409290) | The Evaluation of a Standard Treatment Regimen of Anti-tuberculosis Drugs for Patients With MDR-TB | Phase 3 | Completed | 588 | BJ Medical College Civil Hospital · The National Institute for Research in Tuberculosis · Rajan Babu Institute for Pulmonary Medicine and Tuberculosis | 2016-03 – 2023-05-02 |
| [NCT05917340](https://clinicaltrials.gov/study/NCT05917340) | Intensified Short Course Regimen for TBM in Adults | Phase 3 | Not Yet Recruiting | 372 | ICMR- National Institute for Research in Tuberculosis | 2024-03 – 2027-09 |
| [NCT00933790](https://clinicaltrials.gov/study/NCT00933790) | Comparing Daily vs Intermittent Regimen of ATT in HIV With Pulmonary Tuberculosis | Phase 3 | Completed | 331 | Tuberculosis Research Centre (ICMR) · Govt. Hospital of Thoracic Medicine, Tambaram | 2009-09-14 – 2018-06-30 |
| [NCT00376012](https://clinicaltrials.gov/study/NCT00376012) | Short Course Intermittent Regimens for the Treatment of HIV-Associated Tuberculosis | Phase 3 | Unknown | 300 | Tuberculosis Research Centre | 2001-02 – 2008-09 |
| [NCT00698334](https://clinicaltrials.gov/study/NCT00698334) | Efficacy of Thrice Weekly Directly Observed Treatment, Short-course (DOTS) in HIV-associated Tuberculosis | Phase 3 | Completed | 150 | All India Institute of Medcial Sciences | 2006-04 – 2011-04 |
| [NCT01154959](https://clinicaltrials.gov/study/NCT01154959) | Latency in Pulmonary Tuberculosis | Phase 3 | Completed | 120 | Tuberculosis Research Centre | 2010-02 – 2016-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 16 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-pyrazinamide-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not recorded in the licence data.

<!-- review:begin in-lic-20261124c-pyrazinamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Pyrazinamide has 20 valid single-ingredient registrations in India." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-pyrazinamide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 12536 | Actizid 750mg Tablet | Strip of 10 tablets | Valid |
| 31564 | Bizen 500mg Tablet | Strip of 10 tablets | Valid |
| 33318 | Bizen 1000mg Tablet | Strip of 10 tablets | Valid |
| 83965 | Eurozide 750mg Tablet | Strip of 10 tablets | Valid |
| 92211 | Fracox 750mg Tablet | Strip of 10 tablets | Valid |
| 134915 | Macrozide 1500 Tablet | Strip of 6 tablets | Valid |
| 136891 | Macrozide 1000 Tablet | Strip of 6 tablets | Valid |
| 143588 | Mzide 500mg Tablet | Strip of 10 tablets | Valid |
| 172424 | Ocyzina 750mg Tablet | Strip of 10 tablets | Valid |
| 174379 | P Zide 500 Tablet | Strip of 10 tablets | Valid |
| 180073 | Pyra 1200mg Tablet | Strip of 10 tablets | Valid |
| 180681 | PYRA 500MG TABLET | Strip of 10 tablets | Valid |
| 182706 | Pyranij 500mg Tablet | Strip of 10 tablets | Valid |
| 189112 | Rifact Z Kid Tablet | Strip of 12 tablets | Valid |
| 196881 | Rezide 500mg Tablet | Strip of 10 tablets | Valid |
| 225503 | Toszinamide Forte Tablet | Strip of 10 tablets | Valid |
| 227785 | Tbzide Tablet | Strip of 10 tablets | Valid |
| 228175 | Tibizim 750mg Tablet | Strip of 10 tablets | Valid |
| 249094 | Zypra 750 Tablet | Strip of 10 tablets | Valid |
| 249770 | Zypyra 500mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral tablets.

---

<!-- review:begin in-lf-20261225-pyrazinamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pyrazinamide the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 17 |
| Pack and dosage form | strip of 6 tablets | 2 |
| Pack and dosage form | strip of 12 tablets | 1 |
| Strength (first ingredient only, as recorded) | Pyrazinamide (500mg) | 7 |
| Strength (first ingredient only, as recorded) | Pyrazinamide (750mg) | 7 |
| Strength (first ingredient only, as recorded) | Pyrazinamide (1000mg) | 2 |
| Strength (first ingredient only, as recorded) | Pyrazinamide (NA) | 2 |
| Strength (first ingredient only, as recorded) | Pyrazinamide (1500mg) | 1 |
| Strength (first ingredient only, as recorded) | Pyrazinamide (1200mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pyrazinamide-1 -->

## Safety Considerations

- **Disease-level cautions (from knowledge graph contraindication links, not label text)**: liver failure and acute liver failure, hepatitis, liver disease, gallbladder disease, porphyria (including inherited porphyria and porphyrin metabolism disease), gout, diabetes mellitus and diabetic ketoacidosis, peripheral nervous system disease and peripheral neuropathy, substance abuse/dependence, and slow acetylator status.
- **Drug Interactions**: 56 interactions were identified. Those graded Moderate are **picosulfuric acid** and **naltrexone**. Others, with severity not graded, include pantoprazole, omeprazole, lansoprazole, ranitidine, famotidine, mesalazine, sulfasalazine, morphine, vancomycin, streptomycin, amphotericin B, prednisone, prednisolone, metronidazole, aspirin, glyburide, amoxicillin and potassium chloride.

Please refer to the package insert for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction (infectious otitis media) rests on a computational score alone, with no trials, no literature and no plausible mechanism against common otitis media pathogens. The only supporting evidence is a handful of case reports on tuberculous ear infection, which is already covered by standard anti-TB therapy.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-marketed products (currently a blocking gap for safety screening)
- Mechanism of action data
- Narrowing the question to **tuberculous otitis media**, where a systematic review of case series could clarify the role of pyrazinamide, rather than pursuing general infectious otitis media
- Inner ear and middle ear penetration data for pyrazinamide
- For the Lyme disease prediction (rank 9, flagged as a research question): preclinical validation of activity against *B. burgdorferi* persisters before any clinical consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL614 (pyrazinamide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL614) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

