---
layout: default
title: Tamoxifen
parent: Model Prediction Only (L5)
nav_order: 805
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Tamoxifen: predicted new indication Mammary Paget disease (evidence level L5). Approved use: Female breast carcinoma (invasive ductal breast carcinoma…"
monitor_inn: "Tamoxifen"
predicted_indications: ["mammary Paget disease", "Ehrlich tumor carcinoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
---

# Tamoxifen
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

## Tamoxifen: From Female Breast Carcinoma to Mammary Paget Disease
{: .text-alpha }

## One-Sentence Summary

Tamoxifen is an estrogen receptor-blocking hormone therapy originally used to treat breast cancer (female breast carcinoma and ductal carcinoma).
The TxGNN model predicts it may be effective for **Mammary Paget Disease**,
but the direct support is thin: **1 related clinical trial** (which does not test tamoxifen as a treatment for this disease) and **10 publications**, mostly case reports and reviews.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Female breast carcinoma (invasive ductal breast carcinoma, breast ductal adenocarcinoma) |
| Predicted New Indication | Mammary Paget disease |
| TxGNN Prediction Score | 0.9969 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tamoxifen: "Tamoxifen is an estrogen agonist/antagonist. Tamoxifen competes with estrogen for binding to the estrogen receptor, which can result in a decrease in estrogen receptor signaling-dependent growth in breast tissue. Tamoxifen has demonstrated antitumor activity against human breast cancer cell lines xenografted in mice." ([DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02), label version 2021-11-29; accessed 2026-11-19.) Based on known information, tamoxifen is a hormone-blocking (anti-estrogen) therapy whose efficacy in hormone receptor-positive breast cancer is well established, and mechanistically it may be applicable to mammary Paget disease.

Mammary Paget disease is usually associated with underlying ductal carcinoma in situ or invasive breast cancer, which is often hormone receptor-positive. Tamoxifen's estrogen receptor antagonism therefore offers a plausible, indirect link. However, no direct evidence exists for Paget disease as a distinct entity. One case report describes a response in hormone receptor-positive *extramammary* Paget disease, which is a different disease.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00002920](https://clinicaltrials.gov/study/NCT00002920) | Phase 3 | Completed | 313 | Medroxyprogesterone vs observation to prevent endometrial disorder in postmenopausal women taking tamoxifen (population includes Paget's disease of the nipple). It does not test tamoxifen as a treatment for Paget disease. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25759627](https://pubmed.ncbi.nlm.nih.gov/25759627/) | 2014 | Meta-analysis | Breast Care | Local recurrence after mastectomy vs breast-conserving surgery for Paget's disease; total recurrence rate reported as 20–40% |
| [34463889](https://pubmed.ncbi.nlm.nih.gov/34463889/) | 2022 | Case report | Investigational New Drugs | Successful tamoxifen treatment of hormone receptor-positive metastatic extramammary Paget disease (a different disease) |
| [14965622](https://pubmed.ncbi.nlm.nih.gov/14965622/) | 2001 | Case report | Breast | Extensive Paget's disease of the nipple; a response was achieved with tamoxifen, with radiotherapy giving a complete response |
| [1648987](https://pubmed.ncbi.nlm.nih.gov/1648987/) | 1991 | Review | Br J Surg | 48 women with Paget's disease of the nipple; mostly treated surgically, tamoxifen used in one case |
| [17319355](https://pubmed.ncbi.nlm.nih.gov/17319355/) | 2006 | Case series | Niger J Clin Pract | Paget's disease of the nipple-areola complex in 8 of 240 breast cancer patients in Benin City |
| [16277886](https://pubmed.ncbi.nlm.nih.gov/16277886/) | 2005 | Case report | Clin Breast Cancer | Paget's disease of the nipple as local recurrence after breast-conservation treatment |
| [8955252](https://pubmed.ncbi.nlm.nih.gov/8955252/) | 1996 | Case report | Am Surg | Paget's disease of the male breast; review of 32 reported cases |

<!-- review:begin in-lt-20261225-tamoxifen-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tamoxifen is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00999921](https://clinicaltrials.gov/study/NCT00999921) | Effects of Tamoxifen in Premenopausal Women With Benign Breast Disease Not at High-Risk of Developing Breast Cancer | Phase 4 | Completed | 256 | Department of Surgery, Medical College, Kolkata | 2008-01 – 2015-01 |
| [NCT05161195](https://clinicaltrials.gov/study/NCT05161195) | Roll-over Study to Allow Continued Access to Ribociclib | Phase 4 | Active Not Recruiting | 134 | Novartis Investigative Site | 2022-07-07 – 2030-08-14 |
| [NCT05514054](https://clinicaltrials.gov/study/NCT05514054) | A Study of Imlunestrant Versus Standard Endocrine Therapy in Participants With Early Breast Cancer | Phase 3 | Active Not Recruiting | 8000 | Hemato Oncology Clinic · KD Hospital · Medstar Speciality Hospital and 15 more | 2022-10-04 – 2032-03 |
| [NCT05952557](https://clinicaltrials.gov/study/NCT05952557) | An Adjuvant Endocrine-based Therapy Study of Camizestrant (AZD9833) in ER+/HER2- Early Breast Cancer (CAMBRIA-2) | Phase 3 | Active Not Recruiting | 5511 | Research Site | 2023-10-05 – 2037-05-06 |
| [NCT05774951](https://clinicaltrials.gov/study/NCT05774951) | A Study of Camizestrant in ER+/HER2- Early Breast Cancer After at Least 2 Years of Standard Adjuvant Endocrine Therapy | Phase 3 | Recruiting | 4300 | Research Site | 2023-03-31 – 2036-05-29 |
| [NCT00066703](https://clinicaltrials.gov/study/NCT00066703) | Triptorelin With Either Exemestane or Tamoxifen in Treating Premenopausal Women With Hormone-Responsive Breast Cancer | Phase 3 | Completed | 2672 | Tata Memorial Hospital | 2003-11-03 – 2024-10-23 |
| [NCT02278120](https://clinicaltrials.gov/study/NCT02278120) | Study of Efficacy and Safety in Premenopausal Women With Hormone Receptor Positive, HER2-negative Advanced Breast Cancer | Phase 3 | Completed | 672 | Novartis Investigative Site | 2014-11-20 – 2023-04-20 |
| [NCT01758146](https://clinicaltrials.gov/study/NCT01758146) | Impact of Obesity on the Efficacy of Endocrine Therapy With Aromatase Inhibitors | Phase 3 | Unknown | 412 | Department of Radiotherapy, Post Graduate Institute of Medical Education & Research | 2012-01 – 2020-06 |
| [NCT00896155](https://clinicaltrials.gov/study/NCT00896155) | Trial of Concurrent Versus Sequential Tamoxifen With Radiotherapy in Breast Cancer Patients | Phase 3 | Unknown | 260 | Tata Memorial Center | 2008-12 – 2013-12 |
| [NCT04906395](https://clinicaltrials.gov/study/NCT04906395) | Ovarian Suppression Evaluating Subcutaneous Leuprolide Acetate in Breast Cancer | Phase 3 | Active Not Recruiting | 250 | HCG City Cancer Centre · Apollo Hospitals · HCG Cancer Centre and 11 more | 2021-07-01 – 2027-01-30 |
| [NCT05645536](https://clinicaltrials.gov/study/NCT05645536) | Safety Extension Study for Subjects With HR+, HER2- Breast Cancer for Subjects Who Have Completed the OVELIA Study | Phase 3 | Enrolling By Invitation | 250 | Unique Hospital Multispecialty & Research Institute · SRV AGADI Hospital and Research Centre · Oncoville Cancer Hospital and Research Centre and 5 more | 2022-12-28 – 2030-03 |
| [NCT00293540](https://clinicaltrials.gov/study/NCT00293540) | Luteal vs Follicular Surgical Oophorectomy and Tamoxifen in Premenopausal Women With Metastatic Hormone Receptor Positive Breast Cancer | Phase 3 | Completed | 249 | Nizam's Institute | 2006-02 – 2015-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tamoxifen-1 -->

## India Market Information

The data compiled for this report list oral tablets (strips of 10 tablets, 10 mg and 20 mg strengths); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available for any of them.

<!-- review:begin in-lic-20261201p-tamoxifen-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The data compiled for this report list 20 valid single-ingredient oral tablet registrations (strips of 10 tablets, 10 mg and 20 mg strengths)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-tamoxifen-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 42515 | Camofen 20mg Tablet | Strip of 10 tablets | Valid |
| 44232 | Camofen 10mg Tablet | Strip of 10 tablets | Valid |
| 46415 | Cytofen 10mg Tablet | Strip of 10 tablets | Valid |
| 46661 | Canogen 20mg Tablet | Strip of 10 tablets | Valid |
| 73651 | Entax 20mg Tablet | Strip of 10 tablets | Valid |
| 74923 | Entax 10mg Tablet | Strip of 10 tablets | Valid |
| 78923 | Eldtam 10mg Tablet | Strip of 10 tablets | Valid |
| 79844 | Eldtam 20mg Tablet | Strip of 10 tablets | Valid |
| 136177 | Moxifen 20mg Tablet | Strip of 10 tablets | Valid |
| 156249 | Neotam 10mg Tablet | Strip of 10 tablets | Valid |
| 163786 | Oncomox 10mg Tablet | Strip of 10 tablets | Valid |
| 166053 | Oncotam 20mg Tablet | Strip of 10 tablets | Valid |
| 166904 | Oncotam 10mg Tablet | Strip of 10 tablets | Valid |
| 214870 | Tamodex 20mg Tablet | Strip of 10 tablets | Valid |
| 215201 | Tamodex 10mg Tablet | Strip of 10 tablets | Valid |
| 218852 | Tamoxol 20 Tablet | Strip of 10 tablets | Valid |
| 222125 | Tamglob 20mg Tablet | Strip of 10 tablets | Valid |
| 223791 | Tamglob 10mg Tablet | Strip of 10 tablets | Valid |
| 235225 | Valodex 20mg Tablet | Strip of 10 tablets | Valid |
| 244782 | Xifen 20mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-tamoxifen-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tamoxifen the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Tamoxifen (20mg) | 11 |
| Strength (first ingredient only, as recorded) | Tamoxifen (10mg) | 9 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tamoxifen-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Hormonal (endocrine) therapy, a selective estrogen receptor modulator; not a conventional cytotoxic agent |
| Myelosuppression Risk | Low; the knowledge graph lists thrombocytopenia and leukopenia as contraindication-related conditions, so blood counts should be monitored |
| Emetogenicity Classification | Low |
| Monitoring Items | CBC, liver function, calcium, and endometrial and thromboembolic risk assessment |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: thrombocytopenia, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease, stroke and cerebrovascular disorder, cerebral infarction, pulmonary embolism, leukopenia, vision disorder, blindness.
- **Drug Interactions**: 546 interactions are recorded. Major-level examples include bupropion, lorcaserin, cimetidine, dolasetron, eliglustat, cisapride, dexfenfluramine and fenfluramine. Moderate-level examples include famotidine, loperamide, aprepitant, dexamethasone, clarithromycin, granisetron and levofloxacin.

Package insert warnings and contraindications were not available for this report; please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but no study tests tamoxifen directly in mammary Paget disease. Support is limited to an indirect hormone receptor link, case reports and a trial that does not test tamoxifen as treatment, so the evidence level is L4.

**To proceed, the following is needed:**
- Hormone receptor status data in mammary Paget disease and its underlying breast cancer
- Prospective or retrospective clinical data on tamoxifen use in this disease
- Package insert warnings and contraindications for the India-registered products
- Detailed mechanism of action data

**Other predictions in this analysis (for context):**
- **Breast carcinoma in situ** (L1, Proceed with Guardrails): supported by Phase 3 randomized evidence, including low-dose tamoxifen in the TAM-01 trial (NCT01357772; PMIDs 36917758, 30973790). It is close to the original breast cancer use and is not a novel repurposing finding. Guardrails: restrict to hormone receptor-positive disease, weigh thromboembolic and endometrial risks, and consider low-dose regimens.
- **Estrogen-receptor positive breast cancer** (L1, Proceed with Guardrails): this is the established approved use, not a repurposing opportunity.
- **Hormone-resistant breast carcinoma** (L2, Research Question): only small, partly terminated Phase 2 combination studies; monotherapy efficacy is unsupported.
- **Invasive tubular breast carcinoma** (L4, Research Question): plausible mechanism but no direct tamoxifen evidence.
- **Basal-like breast carcinoma, Ehrlich tumor carcinoma, intraductal cribriform breast adenocarcinoma, sebaceous breast carcinoma, botryoid-type embryonal rhabdomyosarcoma of the vagina**: Hold. Evidence is preclinical or absent, and the rhabdomyosarcoma prediction is likely a false positive.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Soltamox (tamoxifen citrate) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6ff055-590c-41e6-9530-1fdf04cdbd02) |
| 2026-12-01 | "The data compiled for this report list 20 valid single-ingredient oral tablet registration" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

