---
layout: default
title: Ethambutol
parent: Model Prediction Only (L5)
nav_order: 327
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Ethambutol"
predicted_indications: ["epiglottitis", "laryngitis", "meningococcal infection", "peritonitis", "infectious otitis media"]
description: "Ethambutol: predicted new indication Epiglottitis (evidence level L5). In India: at least 20 listed products"
---

# Ethambutol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ethambutol: Epiglottitis
{: .text-alpha }

## One-Sentence Summary

Ethambutol is an antimycobacterial drug originally used to treat pulmonary tuberculosis.
The TxGNN model predicts it may be effective for **epiglottitis**,
but there are **0 clinical trials** and only **1 publication** (a case series on laryngeal tuberculosis) behind this prediction, so it is best read as a model-driven signal and not a true new indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Epiglottitis |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of ethambutol as: Arabinosyltransferase A inhibitor ([ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, ethambutol is an antimycobacterial agent that inhibits arabinosyl transferases involved in building the mycobacterial cell wall. Its efficacy in tuberculosis is well established as part of standard multidrug regimens.

The only linked literature is a case series of laryngeal tuberculosis, in which the epiglottis was one of the affected sites and ethambutol was part of the treatment. The link is therefore indirect and driven by tuberculosis.

The high TxGNN score most likely reflects network proximity to upper airway tuberculosis. At most, this would be an extension of the existing tuberculosis indication to a different anatomical site, not true repurposing.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2806495](https://pubmed.ncbi.nlm.nih.gov/2806495/) | 1989 | Case series | Eur Respir J | 41 cases of laryngeal tuberculosis (1975–1985). The epiglottis was among the sites affected. Patients were usually treated with isoniazid, rifampicin and ethambutol. |

<!-- review:begin in-lt-20261225-ethambutol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ethambutol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01380080](https://clinicaltrials.gov/study/NCT01380080) | REMEMBER: Reducing Early Mortality & Morbidity by Empiric Tuberculosis (TB) Treatment | Phase 4 | Completed | 851 | YRG CARE Medical Ctr., VHS Chennai CRS · BJ Medical College CRS | 2011-10 – 2016-04 |
| [NCT00864383](https://clinicaltrials.gov/study/NCT00864383) | Controlled Comparison of Two Moxifloxacin Containing Treatment Shortening Regimens in Pulmonary Tuberculosis | Phase 3 | Completed | 1931 | Nirmal Kumar Jain · Mahatma Gandhi Medical College& Hospital · Ram-Tej Hospital, and 27 more | 2008-01 – 2014-02 |
| [NCT06253715](https://clinicaltrials.gov/study/NCT06253715) | Shortened Regimen for Drug-susceptible TB in Children | Phase 3 | Recruiting | 860 | Indian Council of Medical Research - National Institute for Research in Tuberculosis · Dr. D.Y. Patil Medical College, Hospital and Research Center | 2025-01-15 – 2027-09-30 |
| [NCT00351702](https://clinicaltrials.gov/study/NCT00351702) | Preventive Therapy for Tuberculosis in HIV Infected Persons | Phase 3 | Completed | 683 | Tuberculosis Research Centre | 2001-02 – 2011-06 |
| [NCT03474198](https://clinicaltrials.gov/study/NCT03474198) | Two-month Regimens Using Novel Combinations to Augment Treatment Effectiveness for Drug-sensitive Tuberculosis | Phase 2/3 | Completed | 675 | National Institute of TB and Respiratory Diseases | 2018-03-21 – 2022-01-20 |
| [NCT02409290](https://clinicaltrials.gov/study/NCT02409290) | The Evaluation of a Standard Treatment Regimen of Anti-tuberculosis Drugs for Patients With MDR-TB | Phase 3 | Completed | 588 | BJ Medical College Civil Hospital · The National Institute for Research in Tuberculosis · Rajan Babu Institute for Pulmonary Medicine and Tuberculosis | 2016-03 – 2023-05-02 |
| [NCT00933790](https://clinicaltrials.gov/study/NCT00933790) | Comparing Daily vs Intermittent Regimen of ATT in HIV With Pulmonary Tuberculosis | Phase 3 | Completed | 331 | Tuberculosis Research Centre (ICMR) · Govt. Hospital of Thoracic Medicine, Tambaram | 2009-09-14 – 2018-06-30 |
| [NCT00376012](https://clinicaltrials.gov/study/NCT00376012) | Short Course Intermittent Regimens for the Treatment of HIV-Associated Tuberculosis | Phase 3 | Unknown | 300 | Tuberculosis Research Centre | 2001-02 – 2008-09 |
| [NCT00698334](https://clinicaltrials.gov/study/NCT00698334) | Efficacy of Thrice Weekly Directly Observed Treatment, Short-course (DOTS) in HIV-associated Tuberculosis | Phase 3 | Completed | 150 | All India Institute of Medcial Sciences | 2006-04 – 2011-04 |
| [NCT01154959](https://clinicaltrials.gov/study/NCT01154959) | Latency in Pulmonary Tuberculosis | Phase 3 | Completed | 120 | Tuberculosis Research Centre | 2010-02 – 2016-07 |
| [NCT07595042](https://clinicaltrials.gov/study/NCT07595042) | A Trial of Stratified Patient-Centered Treatment Regimens for Active TB (SPECTRA-TB) | Phase 2 | Not Yet Recruiting | 900 | Byramjee Jeejeebhoy Government Medical College (BJGMC) CRS (Site #: 31441) · YRG CARE CRS (Site # 32075) | 2027-06-30 – 2030-10-23 |
| [NCT06192160](https://clinicaltrials.gov/study/NCT06192160) | Trial of Novel Regimens for the Treatment of Pulmonary Tuberculosis | Phase 2 | Suspended | 341 | 31441, Byramjee Jeejeebhoy Government Medical College (BJGMC) CRS | 2025-03-11 – 2028-01-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 14 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ethambutol-1 -->

## India Market Information

Ethambutol is marketed in India as single-ingredient oral tablets. The data compiled for this report contain no approved indication text for these registrations.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 11877 | Anibutol 1000mg Tablet | Strip of 10 tablets | Valid |
| 31445 | Bitol 800mg Tablet | Strip of 10 tablets | Valid |
| 35618 | Combutol 200 Tablet | Strip of 10 tablets | Valid |
| 45085 | Concox 800mg Tablet | Strip of 10 tablets | Valid |
| 51353 | Cure E 800mg Tablet | Strip of 10 tablets | Valid |
| 56571 | Cibutol 800mg Tablet | Strip of 10 tablets | Valid |
| 56636 | CAVIBUTOL 200MG TABLET | Strip of 10 tablets | Valid |
| 81854 | Etham 800mg Tablet | Strip of 10 tablets | Valid |
| 82483 | EBL 800mg Tablet | Strip of 10 tablets | Valid |
| 83450 | ETHRIK 800MG TABLET | Strip of 10 tablets | Valid |
| 117576 | Koxi 600mg Tablet | Strip of 10 tablets | Valid |
| 134972 | Mycobutol 1000 Tablet | Strip of 10 tablets | Valid |
| 144766 | Mycostat 1000mg Tablet | Strip of 10 tablets | Valid |
| 148214 | Marcobutol 800mg Tablet | Strip of 10 tablets | Valid |
| 149161 | Monobutol 800mg Tablet | Strip of 10 tablets | Valid |
| 209270 | Sunibutol 800mg Tablet | Strip of 10 tablets | Valid |
| 212836 | Sunibutol 600mg Tablet | Strip of 10 tablets | Valid |
| 229351 | Taurcox 800mg Tablet | Strip of 10 tablets | Valid |
| 230113 | Thamit 800mg Tablet | Strip of 10 tablets | Valid |
| 232450 | Ulticox 800mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-ethambutol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ethambutol the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Ethambutol (800mg) | 13 |
| Strength (first ingredient only, as recorded) | Ethambutol (1000mg) | 3 |
| Strength (first ingredient only, as recorded) | Ethambutol (600mg) | 2 |
| Strength (first ingredient only, as recorded) | Ethambutol (200mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ethambutol-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the drug–disease knowledge graph, not label text)**: kidney disease, pyoureter, gout, diabetic retinopathy, diabetic cataract, optic neuritis.
- **Drug Interactions**: 112 interacting drugs were identified. Those rated Moderate include metronidazole, picosulfuric acid, naltrexone, rosuvastatin, simvastatin, tinidazole and aluminum hydroxide. Others, such as proton pump inhibitors (omeprazole, pantoprazole, lansoprazole), corticosteroids (prednisone, prednisolone, hydrocortisone), vancomycin, morphine and sulfasalazine, have an unclassified severity level.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials exist, and the single supporting publication is an old case series of laryngeal tuberculosis. It supports using ethambutol for tuberculosis at a new site, not for epiglottitis in general. There is no mechanistic basis for activity against typical epiglottitis pathogens.

**To proceed, the following is needed:**
- Package insert warnings and contraindications, which are currently missing and block safety screening
- Detailed mechanism of action data
- Confirmation that the target population is limited to tuberculous (mycobacterial) epiglottitis or laryngitis, with supporting clinical data
- Any prospective clinical evidence for this site of disease
- A review of ocular toxicity (optic neuritis) and renal function monitoring for any new use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3140361 (ethambutol hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3140361) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

