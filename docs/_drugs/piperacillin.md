---
layout: default
title: Piperacillin
parent: Model Prediction Only (L5)
nav_order: 675
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Piperacillin: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Bacterial infections"
monitor_inn: "Piperacillin"
predicted_indications: ["rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "sclerosing cholangitis", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "brain small vessel disease 1 with or without ocular anomalies", "diabetic nephropathy", "WHIM syndrome"]
---

# Piperacillin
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

## Piperacillin: From Bacterial Infection Treatment to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Piperacillin is a beta-lactam antibiotic, marketed in India mainly as an injectable combined with tazobactam for bacterial infections.
The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but **no clinical trials** and **no supporting publications** were found for this use.
The retrieved literature only mentions rheumatoid arthritis as the background condition of patients treated for infections, so this prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bacterial infections (general antibacterial use; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of piperacillin as: Bacterial penicillin-binding protein inhibitor ([ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820), CC BY-SA 3.0; accessed 2026-12-01.) Piperacillin is a beta-lactam antibiotic of the penicillin class. This class inhibits bacterial cell wall synthesis, and its efficacy in bacterial infections is well established.

No credible mechanistic link to rheumatoid arthritis was identified. Piperacillin has no known anti-inflammatory or immunomodulatory activity relevant to this autoimmune disease. The retrieved articles mention rheumatoid arthritis only because the patients had it and developed infections that were treated with antibiotics, or because of methotrexate toxicity. This reflects co-occurrence, not a therapeutic effect.

The high TxGNN score is therefore not supported by clinical or mechanistic evidence. It should be treated as a model-generated hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the retrieved publications tests piperacillin as a treatment for rheumatoid arthritis. The most relevant items are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37599303](https://pubmed.ncbi.nlm.nih.gov/37599303/) | 2023 | Case report | Orthopadie (Heidelberg) | Prosthetic knee joint infection in an RA patient on upadacitinib; piperacillin/tazobactam was given for pneumonia. |
| [22605835](https://pubmed.ncbi.nlm.nih.gov/22605835/) | 2012 | Case report | BMJ Case Reports | Purulent pericarditis in an RA patient on methotrexate and etanercept; empirical piperacillin-tazobactam was used. |
| [41268563](https://pubmed.ncbi.nlm.nih.gov/41268563/) | 2025 | Case report | Frontiers in Immunology | Atypical bullous erysipelas caused by *E. coli* in a long-term immunosuppressed RA patient. |
| [41257433](https://pubmed.ncbi.nlm.nih.gov/41257433/) | 2026 | Cohort | British Journal of Clinical Pharmacology | Predictive model for eosinophilia in patients treated with ampicillin/sulbactam or piperacillin/tazobactam. |
| [33987340](https://pubmed.ncbi.nlm.nih.gov/33987340/) | 2021 | Cohort | Annals of Translational Medicine | Prevalence and characteristics of antibiotic-associated drug-induced liver injury. |
| [38343452](https://pubmed.ncbi.nlm.nih.gov/38343452/) | 2024 | Case report | Proceedings (Baylor Univ. Med. Center) | Low-dose methotrexate toxicity with pancytopenia in an RA patient, treated with leucovorin rescue. |
| [34178513](https://pubmed.ncbi.nlm.nih.gov/34178513/) | 2021 | Case report | Cureus | Pancytopenia from low-dose methotrexate in RA. |

<!-- review:begin in-lt-20261225-piperacillin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Piperacillin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Apollo Main Hospital · Apollo First Med Hospital · Apollo Vanagaram Hospital and 1 more | 2016-04-11 – 2029-02 |
| [NCT01290003](https://clinicaltrials.gov/study/NCT01290003) | Role of Antibiotics in Preventing Infection in Babies Born Through Meconium Stained Liquor | N/A | Completed | 250 | Kalawati Saran children's Hospital, Lady Hardinge Medical College | 2010-06 – 2011-01 |
| [NCT03765645](https://clinicaltrials.gov/study/NCT03765645) | Comparison of 9 Doses vs 3 Doses of Post Operative Antibiotics in Live Liver Donors | N/A | Completed | 126 | ILBS | 2018-10-04 – 2020-08-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-piperacillin-1 -->

## India Market Information

The recorded piperacillin products are injectables. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records compiled for this report contain no approved-indication text.

<!-- review:begin in-lic-20261124c-piperacillin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Piperacillin has 20 valid single-ingredient registrations, all injectable." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-piperacillin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 23436 | Adzopip 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 31303 | Blutaz 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 33240 | Bactaz-P 1.125gm Injection | Vial of 1 Powder for Injection | Valid |
| 63489 | Depep 4.5 Injection | Vial of 1 Injection | Valid |
| 70787 | Demtaz 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 83119 | Everpip TZ 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 115171 | Jemtaz 4.5 Injection | Vial of 1 Injection | Valid |
| 155090 | Niptaz 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 179168 | Phyton Injection | Vial of 1 Injection | Valid |
| 179645 | Peptum 4.5 Powder for Injection | Vial of 1 Powder for Injection | Valid |
| 182013 | Piprax-T Injection | Vial of 1 Injection | Valid |
| 190635 | Revotaz 2000mg/250mg Injection | Vial of 10 ml Injection | Valid |
| 197227 | Rapip-TZ Injection | Vial of 1 Injection | Valid |
| 209561 | Shipip-T Injection | Vial of 1 Injection | Valid |
| 225708 | Tezobact P 1000mg/125mg Injection | Vial of 1 Injection | Valid |
| 228886 | Tezoclip 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 229735 | Tazomic 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 229929 | Tazocis P 4000mg/500mg Injection | Vial of 1 Injection | Valid |
| 232173 | Unipep TZ 2000mg/250mg Injection | Vial of 1 Injection | Valid |
| 239742 | Viptaz 4000mg/500mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-piperacillin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Piperacillin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 17 |
| Pack and dosage form | vial of 1 Powder for Injection | 2 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Piperacillin (4000mg) | 16 |
| Strength (first ingredient only, as recorded) | Piperacillin (2000mg) | 2 |
| Strength (first ingredient only, as recorded) | Piperacillin (1000mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-piperacillin-1 -->

## Safety Considerations

- **Drug Interactions**: 81 interactions were recorded. Main ones:
  - **Major**: Vancomycin (combined use is also linked to nephrotoxicity concerns).
  - **Moderate**: Doxycycline, Tetracycline, Minocycline, Kanamycin, Streptomycin, Picosulfuric acid.
  - **Minor**: Clarithromycin.
- **Other considerations from the literature and predictions**:
  - Piperacillin is associated with drug-induced liver injury and cholestasis.
  - It can cause eosinophilia.
  - It requires renal dose adjustment.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score (L5). There are no clinical trials, no relevant mechanism, and the literature reflects only co-occurrence of rheumatoid arthritis with infections. The other predicted indications (for example sclerosing cholangitis, diabetic nephropathy and rare genetic syndromes) are likewise unsupported, and some have safety signals that argue against use.

**To proceed, the following is needed:**
- Mechanism of action data and a plausible biological link to rheumatoid arthritis
- Package insert warnings and contraindications from the Indian regulator, needed for safety screening
- Preclinical or early clinical evidence of anti-inflammatory or disease-modifying activity in rheumatoid arthritis
- Approved-indication text for the Indian registrations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200820 (piperacillin sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200820) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

