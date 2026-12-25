---
layout: default
title: Dabigatran Etexilate
parent: Model Prediction Only (L5)
nav_order: 225
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dabigatran Etexilate: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not stated in the data compiled for this report"
monitor_inn: "Dabigatran etexilate"
predicted_indications: ["sclerosing cholangitis", "obsolete familial combined hyperlipidemia", "hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "primary release disorder of platelets"]
---

# Dabigatran Etexilate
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

## Dabigatran etexilate: From Anticoagulation to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Dabigatran etexilate is an oral direct thrombin inhibitor marketed in India as an anticoagulant. The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but this is a computational prediction only. There are **0 clinical trials** and **1 publication** linked to it, and that publication does not test dabigatran for this condition.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the data compiled for this report (the approved indication text is empty for all registrations) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dabigatran etexilate: "Dabigatran and its acyl glucuronides are competitive, direct thrombin inhibitors. Because thrombin (serine protease) enables the conversion of fibrinogen into fibrin during the coagulation cascade, its inhibition prevents the development of a thrombus." ([DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901), label version 2026-11-02; accessed 2026-11-19.) Based on general pharmacology, dabigatran is a direct thrombin inhibitor. Its efficacy as an anticoagulant is established, and mechanistically it might be relevant to sclerosing cholangitis.

A possible link is that thrombin signalling (through PAR receptors) contributes to liver inflammation and fibrosis. Blocking thrombin could, in theory, dampen these processes in a fibrosing bile duct disease. This remains a hypothesis. No data compiled for this report show that it applies to sclerosing cholangitis.

The very high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The other top predictions (lipid disorders and a platelet release disorder) have no clear mechanistic connection to thrombin inhibition. This suggests the model may be picking up learned similarities between diseases rather than a real effect.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for sclerosing cholangitis.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36906733](https://pubmed.ncbi.nlm.nih.gov/36906733/) | 2023 | Other (DDI/pharmacokinetic evaluation) | Clinical Pharmacokinetics | Evaluates cytochrome P450 and transporter-mediated drug interaction potential of cilofexor, an FXR agonist in development for primary sclerosing cholangitis and NASH. It does not study dabigatran efficacy. |

---

<!-- review:begin in-lt-20261225-dabigatran_etexilate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dabigatran Etexilate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1056 Boehringer Ingelheim Investigational Site · 1160.26.1057 Boehringer Ingelheim Investigational Site · 1160.26.1064 Boehringer Ingelheim Investigational Site and 17 more | 2005-12 |
| [NCT00808067](https://clinicaltrials.gov/study/NCT00808067) | RELY-ABLE Long Term Multi-center Extension of Dabigatran Treatment in Patients With Atrial Fibrillation Who Completed RE-LY Trial | Phase 3 | Completed | 5897 | 1160.71.1057 Boehringer Ingelheim Investigational Site · 1160.71.1056 Boehringer Ingelheim Investigational Site · 1160.71.1065 Boehringer Ingelheim Investigational Site and 10 more | 2008-11 – 2012-12 |
| [NCT02239120](https://clinicaltrials.gov/study/NCT02239120) | Dabigatran Etexilate for Secondary Stroke Prevention in Patients With Embolic Stroke of Undetermined Source (RE-SPECT ESUS) | Phase 3 | Completed | 5390 | St. Johns medical College and Hospital · Post Graduate Institute of Medical Education and Research · Lalitha Super Specialities Hospital and 8 more | 2014-11-27 – 2018-08-14 |
| [NCT00329238](https://clinicaltrials.gov/study/NCT00329238) | Secondary Prevention of Venous Thrombo Embolism (VTE). | Phase 3 | Completed | 2867 | 1160.47.91002 Boehringer Ingelheim Investigational Site · 1160.47.91011 Boehringer Ingelheim Investigational Site · 1160.47.91015 Boehringer Ingelheim Investigational Site and 12 more | 2006-05 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Care Institute Of Medical Sciences · Medanta- The Medicity · Nizam's Institute of Medical Sciences and 6 more | 2014-07-22 – 2017-06-05 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.91006 Boehringer Ingelheim Investigational Site · 1160.46.91010 Boehringer Ingelheim Investigational Site · 1160.46.91002 Boehringer Ingelheim Investigational Site and 11 more | 2008-04 |
| [NCT00291330](https://clinicaltrials.gov/study/NCT00291330) | Efficacy and Safety of Dabigatran Compared to Warfarin for 6 Month Treatment of Acute Symptomatic Venous Thromboembolism | Phase 3 | Completed | 2564 | 1160.53.91011 Boehringer Ingelheim Investigational Site · 1160.53.91012 Boehringer Ingelheim Investigational Site · 1160.53.91019 Boehringer Ingelheim Investigational Site and 10 more | 2006-02 |
| [NCT00657150](https://clinicaltrials.gov/study/NCT00657150) | Dabigatran Etexilate Compared With Enoxaparin in Prevention of Venous Thromboembolism (VTE) Following Total Hip Arthroplasty | Phase 3 | Completed | 2055 | 1160.64.9105 Boehringer Ingelheim Investigational Site · 1160.64.9112 Boehringer Ingelheim Investigational Site · 1160.64.9109 Boehringer Ingelheim Investigational Site and 10 more | 2008-03 |
| [NCT01661101](https://clinicaltrials.gov/study/NCT01661101) | Management of Myocardial Injury After Noncardiac Surgery Trial | Phase 3 | Completed | 1754 | Sidhu Hospital · Surat Institute of Digestive Sciences · Amrita Institute of Medical Sciences and Research Institute and 6 more | 2013-01 – 2018-03-01 |
| [NCT02913326](https://clinicaltrials.gov/study/NCT02913326) | A Clinical Trial Comparing Efficacy and Safety of Dabigatran Etexilate With Warfarin in Patients With Cerebral Venous and Dural Sinus Thrombosis (RE-S… | Phase 3 | Completed | 120 | Mazumdar Shaw Medical centre · Nizam's Institute of Medical Sciences · Caritas Hospital and 3 more | 2016-12-13 – 2018-06-22 |
| [NCT06818279](https://clinicaltrials.gov/study/NCT06818279) | Compare the Efficacy and Safety of Dabigatran and Enoxaparin in Patients With Portal Vein Thrombosis With Cirrhosis | Phase 2/3 | Not Yet Recruiting | 120 | Institute of Liver & Biliary Sciences (ILBS) | 2025-01-31 – 2026-01-31 |
| [NCT00621855](https://clinicaltrials.gov/study/NCT00621855) | RE-DEEM Dose Finding Study for Dabigatran Etexilate in Patients With Acute Coronary Syndrome | Phase 2 | Completed | 1878 | 1160.67.91004 Boehringer Ingelheim Investigational Site · 1160.67.91001 Boehringer Ingelheim Investigational Site · 1160.67.91005 Boehringer Ingelheim Investigational Site and 4 more | 2008-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 14 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-dabigatran_etexilate-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available for any of them.

<!-- review:begin in-lic-20261201p-dabigatran_etexilate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-dabigatran_etexilate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1664 | Afogatran 150 Capsule | Strip of 10 capsules | Valid |
| 58956 | Dabigo 75mg Capsule | Strip of 10 capsules | Valid |
| 59415 | Dabipla 110mg Capsule | Strip of 10 capsules | Valid |
| 59500 | Dablexa 150 Capsule | Strip of 10 capsules | Valid |
| 59733 | Dabiclot 75mg Capsule | Strip of 10 capsules | Valid |
| 62792 | Dabirex 150 Capsule | Strip of 10 capsules | Valid |
| 63256 | Dabigza 150 Capsule | Bottle of 14 capsules | Valid |
| 63354 | Dabxiga 110mg Capsule | Strip of 10 capsules | Valid |
| 65419 | Debijohn 110mg Tablet | Strip of 10 tablets | Valid |
| 66113 | Dabimend 110 Capsule | Strip of 10 capsules | Valid |
| 66260 | Dbgron 150 Capsule | Strip of 10 capsules | Valid |
| 66701 | Debiganto 150mg Tablet | Strip of 10 tablets | Valid |
| 67121 | Dabirock 150mg Capsule | Strip of 10 capsules | Valid |
| 67767 | Dabitel 150 Capsule | Strip of 10 capsules | Valid |
| 68085 | Dabitel 110mg Capsule | Strip of 10 capsules | Valid |
| 69423 | Dabipack 150mg Capsule | Strip of 10 capsules | Valid |
| 70954 | Dabisung 75mg Capsule | Strip of 10 capsules | Valid |
| 71648 | Dabirock 75mg Capsule | Strip of 10 capsules | Valid |
| 136039 | Macdaxa 110mg Capsule | Strip of 10 capsules | Valid |
| 138058 | Macdaxa 150mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-dabigatran_etexilate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dabigatran Etexilate the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 17 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | bottle of 14 capsules | 1 |
| Strength (first ingredient only, as recorded) | Dabigatran Etexilate (150mg) | 10 |
| Strength (first ingredient only, as recorded) | Dabigatran Etexilate (110mg) | 6 |
| Strength (first ingredient only, as recorded) | Dabigatran Etexilate (75mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dabigatran_etexilate-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: blood coagulation disease, anemia, macrocytic anemia, intracerebral hemorrhage. These come from drug-disease contraindication links in the TxGNN knowledge graph and should be checked against the official package insert.
- **Bleeding risk**: As an anticoagulant, dabigatran may raise bleeding risk. This matters especially for conditions involving bleeding or liver impairment.

No drug interaction records were found. Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials, and the single linked publication concerns a different drug. The mechanistic link is hypothetical, and the drug's bleeding risk is a concern in a liver and bile duct disease.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Preclinical evidence on thrombin/PAR signalling in cholestatic liver fibrosis or sclerosing cholangitis models
- Review of safety and bleeding risk in patients with cholestatic liver disease
- Confirmation of route compatibility and a literature search for dabigatran-specific studies in this disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dabigatran (dabigatran etexilate) prescribing information, AvPAK](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39ac558a-b375-f3c1-e063-6394a90aa901) |
| 2026-12-01 | "All 20 registrations are valid single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

