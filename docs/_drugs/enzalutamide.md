---
layout: default
title: Enzalutamide
parent: Model Prediction Only (L5)
nav_order: 310
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Enzalutamide"
predicted_indications: ["prostate leiomyoma", "Brenner tumor", "fibroma of prostate", "benign reproductive system neoplasm", "benign prostate phyllodes tumor"]
description: "Enzalutamide: predicted new indication Prostate leiomyoma (evidence level L5). In India: 17 listed products (17 not discontinued)"
---

# Enzalutamide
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

## Enzalutamide: Prostate leiomyoma
{: .text-alpha }

## One-Sentence Summary

Enzalutamide is an androgen receptor inhibitor originally used to treat prostate cancer.
Both are essentially the already-approved prostate cancer indication rather than a genuinely new use.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prostate leiomyoma |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 for male reproductive organ cancer and prostate neoplasm (on-label evidence); L5 for the top-ranked prediction |
| India Market Status | Listed in a compiled Indian medicine price dataset (17 of 17) – CDSCO approval status is not included in this data |
| Number of Listed Products | 17 (valid: 17) |
| Recommended Decision | Proceed with Guardrails (restricted to prostate cancer); Hold for the other predictions |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for enzalutamide: "Enzalutamide is an androgen receptor inhibitor that acts on different steps in the androgen receptor signaling pathway. Enzalutamide has been shown to competitively inhibit androgen binding to androgen receptors; and consequently, inhibits nuclear translocation of androgen receptors and their interaction with DNA." ([DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf), label version 2026-07-28; accessed 2026-11-19.) Based on known pharmacology, enzalutamide is a second-generation androgen receptor (AR) signaling inhibitor. It blocks androgen binding, nuclear translocation of the AR, and AR binding to DNA.

The high-scoring predictions are mostly different labels for prostate disease or closely related ontology terms. "Male reproductive organ cancer" and "prostate neoplasm" are parent terms that contain prostate cancer, so the supporting trial and literature evidence is almost entirely on-label prostate cancer work. This is confirmation of the existing indication, not novel repurposing. No evidence was found for other male reproductive cancers such as testicular or penile cancer.

Other predictions are rare or benign prostate lesions (prostate leiomyoma, fibroma of prostate, benign prostate phyllodes tumor, prostate phyllodes tumor, benign neoplasm of prostate). They may be biologically conceivable through AR biology, but no trials or supporting literature exist.

---

## Clinical Trial Evidence

The other predictions have no registered trials.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02446405](https://clinicaltrials.gov/study/NCT02446405) | Phase 3 | Active, not recruiting | 1125 | ENZAMET: enzalutamide vs conventional non-steroidal antiandrogen with first-line ADT in metastatic prostate cancer |
| [NCT06551324](https://clinicaltrials.gov/study/NCT06551324) | Phase 3 | Active, not recruiting | 600 | MEVPRO-1: mevrometostat plus enzalutamide vs enzalutamide or docetaxel in mCRPC after abiraterone |
| [NCT02987543](https://clinicaltrials.gov/study/NCT02987543) | Phase 3 | Completed | 387 | PROfound: olaparib vs enzalutamide or abiraterone in mCRPC with HRR gene mutations |
| [NCT03834493](https://clinicaltrials.gov/study/NCT03834493) | Phase 3 | Terminated | 1244 | KEYNOTE-641: pembrolizumab plus enzalutamide vs placebo plus enzalutamide in mCRPC |
| [NCT06136624](https://clinicaltrials.gov/study/NCT06136624) | Phase 3 | Recruiting | 1310 | OMAHA-003: opevesostat vs abiraterone or enzalutamide in heavily pretreated mCRPC |
| [NCT06496581](https://clinicaltrials.gov/study/NCT06496581) | Phase 3 | Recruiting | 500 | Standard of care ± 177Lu-PSMA-617 in poor-responding de novo mHSPC; enzalutamide likely in the backbone |
| [NCT03641560](https://clinicaltrials.gov/study/NCT03641560) | Phase 4 | Completed | 52 | Single-arm safety and efficacy study of enzalutamide in Indian patients with docetaxel-pretreated mCRPC |
| [NCT07512076](https://clinicaltrials.gov/study/NCT07512076) | Phase 2 | Not yet recruiting | 26 | Dose optimization of enzalutamide in elderly patients with advanced prostate cancer |
| [NCT04332744](https://clinicaltrials.gov/study/NCT04332744) | Phase 2 | Completed | 54 | Talazoparib plus enzalutamide in metastatic hormone-naïve prostate cancer |
| [NCT01547299](https://clinicaltrials.gov/study/NCT01547299) | Phase 2 | Completed | 52 | Neoadjuvant enzalutamide before prostatectomy in localized prostate cancer |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22894553](https://pubmed.ncbi.nlm.nih.gov/22894553/) | 2012 | RCT (AFFIRM) | N Engl J Med | Enzalutamide increased survival in prostate cancer after chemotherapy |
| [29949494](https://pubmed.ncbi.nlm.nih.gov/29949494/) | 2018 | RCT (PROSPER) | N Engl J Med | Enzalutamide in nonmetastatic castration-resistant prostate cancer with rapidly rising PSA |
| [31329516](https://pubmed.ncbi.nlm.nih.gov/31329516/) | 2019 | RCT (ARCHES) | J Clin Oncol | Enzalutamide plus ADT in metastatic hormone-sensitive prostate cancer |
| [41633900](https://pubmed.ncbi.nlm.nih.gov/41633900/) | 2026 | Post hoc analysis | Eur Urol | ARCHES 5-year efficacy and safety of enzalutamide plus ADT in mHSPC |
| [41124201](https://pubmed.ncbi.nlm.nih.gov/41124201/) | 2026 | RCT (EMBARK) | N Engl J Med | Improved overall survival with enzalutamide in biochemically recurrent prostate cancer |
| [42223064](https://pubmed.ncbi.nlm.nih.gov/42223064/) | 2026 | RCT | N Engl J Med | PARP inhibitor plus androgen-signaling inhibition plus ADT in metastatic prostate cancer |
| [27477525](https://pubmed.ncbi.nlm.nih.gov/27477525/) | 2017 | Extended RCT analysis (PREVAIL) | Eur Urol | Longer-term efficacy and safety in chemotherapy-naïve mCRPC |
| [40439959](https://pubmed.ncbi.nlm.nih.gov/40439959/) | 2025 | Cohort | Adv Ther | Overall survival with apalutamide vs enzalutamide in mCSPC |
| [39275993](https://pubmed.ncbi.nlm.nih.gov/39275993/) | 2024 | Review | Expert Rev Anticancer Ther | Current uses and resistance mechanisms of enzalutamide |
| [32534790](https://pubmed.ncbi.nlm.nih.gov/32534790/) | 2020 | Review | Trends Cancer | Treatment advances in advanced prostate cancer |

---

<!-- review:begin in-lt-20261225-enzalutamide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Enzalutamide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03641560](https://clinicaltrials.gov/study/NCT03641560) | A Safety and Efficacy Study of Enzalutamide in Indian Patients With Progressive Metastatic Castration-Resistant Prostate Cancer (mCRPC) Previously Tre… | Phase 4 | Completed | 52 | Site IN00002 · Site IN00004 · Site IN00008 and 5 more | 2018-09-19 – 2024-02-20 |
| [NCT06120491](https://clinicaltrials.gov/study/NCT06120491) | Saruparib (AZD5305) vs Placebo in Men With Metastatic Castration-Sensitive Prostate Cancer Receiving Physician's Choice New Hormonal Agents | Phase 3 | Active Not Recruiting | 1898 | Research Site | 2023-11-21 – 2031-04-30 |
| [NCT07711002](https://clinicaltrials.gov/study/NCT07711002) | Saruparib in Combination With Physician's Choice of ARPI in Patients With mHSPC Previously Treated With Docetaxel or 177Lu-PSMA Therapy Without Diseas… | Phase 3 | Recruiting | 1330 | Research Site | 2026-09-15 – 2033-05-27 |
| [NCT07611110](https://clinicaltrials.gov/study/NCT07611110) | AZD2265 Compared With Standard of Care in PSMA-positive Metastatic Castration-resistant Prostate Cancer (VECTRA-01) | Phase 3 | Recruiting | 670 | Research Site | 2026-05-04 – 2030-06-06 |
| [NCT04821622](https://clinicaltrials.gov/study/NCT04821622) | Study of Talazoparib With Enzalutamide in Men With DDR Gene Mutated mCSPC | Phase 3 | Active Not Recruiting | 599 | Gujarat Hospital - Gastro and Vascular Centre · Artemis hospital · Medanta- The Medicity hospital and 9 more | 2021-05-12 – 2027-08-28 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-enzalutamide-1 -->

## India Market Information

In the Indian Medicine Dataset, enzalutamide is recorded as oral capsules and tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available for any of them.

<!-- review:begin in-lic-20261201s-enzalutamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Enzalutamide has 17 valid registrations in India, all single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-enzalutamide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1554 | Azel 80 Capsule | Strip of 14 capsules | Valid |
| 1970 | Azel 40mg Capsule | Strip of 28 capsules | Valid |
| 26759 | Bdenza 40mg Capsule | Strip of 28 capsules | Valid |
| 36341 | Capmide 40mg Capsule | Strip of 4 capsules | Valid |
| 72884 | Enzamide 40mg Tablet | Strip of 28 tablets | Valid |
| 72886 | Enzyl Capsule | Strip of 28 capsules | Valid |
| 73177 | Enzyl 80 Capsule | Strip of 14 capsules | Valid |
| 74170 | Enzamide 80 Capsule | Strip of 14 capsules | Valid |
| 74617 | Enzana Capsule | Strip of 7 capsules | Valid |
| 75796 | Enzuta 40mg Capsule | Strip of 28 capsules | Valid |
| 76844 | Encrpc 40mg Capsule | Strip of 28 capsules | Valid |
| 95128 | Glenza 80mg Capsule | Strip of 14 capsules | Valid |
| 162483 | Obnyx Capsule | Box of 28 capsules | Valid |
| 202587 | Samluta 40mg Capsule | Strip of 28 capsules | Valid |
| 243863 | Xylutide Capsule | Strip of 28 capsules | Valid |
| 243928 | Xylutide 40mg Capsule | Strip of 4 capsules | Valid |
| 243972 | Xtandi 40mg Soft Capsule | Bottle of 112 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-enzalutamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Enzalutamide the data hold 17 product entries; entries not marked as discontinued: 17; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 28 capsules | 7 |
| Pack and dosage form | strip of 14 capsules | 4 |
| Pack and dosage form | strip of 4 capsules | 2 |
| Pack and dosage form | strip of 7 capsules | 1 |
| Pack and dosage form | strip of 28 tablets | 1 |
| Pack and dosage form | bottle of 112 capsules | 1 |
| Pack and dosage form | box of 28 capsules | 1 |
| Strength (first ingredient only, as recorded) | Enzalutamide (40mg) | 13 |
| Strength (first ingredient only, as recorded) | Enzalutamide (80mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 17 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-enzalutamide-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted hormonal therapy (androgen receptor inhibitor), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; blood pressure, seizure risk, falls and fatigue are key clinical concerns |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 571 interactions were identified in total. Major-level interactions include bupropion, dolasetron and eliglustat. Moderate-level interactions include famotidine, rabeprazole, omeprazole, hydrocortisone, dexamethasone, clarithromycin, aprepitant, loperamide, saxagliptin, empagliflozin and linagliptin, among others.
- **Clinical risks to monitor** (from the assessment of the prostate neoplasm group): seizure, falls, fatigue, hypertension, and CYP-mediated drug interactions.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails (restricted to prostate cancer); Hold for all other predicted indications**

**Rationale:**
- The strongest evidence (multiple completed Phase 3 RCTs such as AFFIRM, PROSPER, ARCHES and EMBARK, plus the ENZAMET trial) supports enzalutamide in prostate cancer, which is the already-approved use. It should be labeled as on-label confirmation rather than new repurposing, and not extended to other organ sites.
- The top-ranked prediction and the rare or benign prostate lesions, as well as Brenner tumor, have no trials or supporting literature (L5), so no clinical inference can be made.
- The "benign neoplasm of prostate" and "benign reproductive system neoplasm" predictions rely only on prostate cancer data and indirect preclinical work (L4), and the benefit-risk balance is unfavorable without dedicated studies.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Indian regulatory sources (currently missing and blocking safety screening)
- Detailed mechanism-of-action data from DrugBank
- Approved indication text for the Indian registrations
- Dedicated studies before any consideration of benign or rare prostatic or non-prostatic indications
- A drug-interaction management plan covering the major-level interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xtandi (enzalutamide) prescribing information, Astellas Pharma US, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b129fdc9-1d8e-425c-a5a9-8a2ed36dfbdf) |
| 2026-12-01 | "Enzalutamide has 17 valid registrations in India, all single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 17 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

