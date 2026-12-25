---
layout: default
title: Epirubicin
parent: Model Prediction Only (L5)
nav_order: 315
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Epirubicin"
predicted_indications: ["primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "small cell lung carcinoma", "pulmonary blastoma", "lung mixed small cell and squamous cell carcinoma", "myeloid leukemia", "upper aerodigestive tract neoplasm"]
description: "Epirubicin: predicted new indication Primary pulmonary lymphoma (evidence level L5). In India: at least 20 listed products"
---

# Epirubicin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Epirubicin: Primary pulmonary lymphoma
{: .text-alpha }

## One-Sentence Summary

Epirubicin is an anthracycline chemotherapy drug that damages the DNA of rapidly dividing cancer cells.
The TxGNN model predicts it may be useful for **primary pulmonary lymphoma**, but **no clinical trials** and **no publications that directly study** this use are currently available, so the prediction rests on the model alone (evidence level **L5**).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Primary pulmonary lymphoma |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for epirubicin: "Epirubicin is an anthracycline cytotoxic agent. Although it is known that anthracyclines can interfere with a number of biochemical and biological functions within eukaryotic cells, the precise mechanisms of epirubicin's cytotoxic and/or antiproliferative properties have not been completely elucidated." ([DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42), label version 2026-07-24; accessed 2026-11-19.) Epirubicin is known as an anthracycline, a class that blocks topoisomerase II and inserts itself into DNA, which kills dividing cells. This activity is biologically plausible in lymphoid cancers, and anthracyclines appear in several lymphoma regimens.

However, the studies found do not test epirubicin in primary pulmonary lymphoma. They cover general epirubicin pharmacology, a diffuse large B-cell lymphoma regimen that uses doxorubicin rather than epirubicin, a pleural lymphoma case report, and retrospective or pilot series in other lymphomas. The standard doxorubicin-based regimen (R-CHOP) is already well established, so there is little reason to substitute epirubicin without direct evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of these publications studies epirubicin in primary pulmonary lymphoma. They are listed as background only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7686469](https://pubmed.ncbi.nlm.nih.gov/7686469/) | 1993 | Review | Drugs | General review of epirubicin pharmacology and use in cancer chemotherapy; similar response and survival to doxorubicin regimens in several solid tumours |
| [40728626](https://pubmed.ncbi.nlm.nih.gov/40728626/) | 2025 | Retrospective analysis | Annals of Hematology | Pola-R-CHP (contains doxorubicin) in 117 first-line DLBCL patients, including trial-ineligible and low-risk patients |
| [39192408](https://pubmed.ncbi.nlm.nih.gov/39192408/) | 2024 | Retrospective cohort | Zhongguo Shi Yan Xue Ye Xue Za Zhi | Clinical features and prognostic factors of primary extranodal DLBCL in the rituximab era |
| [10526668](https://pubmed.ncbi.nlm.nih.gov/10526668/) | 1999 | Cohort | The Cancer Journal from Scientific American | VEBEP plus radiotherapy in advanced Hodgkin's disease |
| [36237246](https://pubmed.ncbi.nlm.nih.gov/36237246/) | 2022 | Case report with review | Translational Cancer Research | Misdiagnosed primary MALT lymphoma of the pleura |
| [1866500](https://pubmed.ncbi.nlm.nih.gov/1866500/) | 1991 | Case report | Revista de Investigación Clínica | A single case of non-Hodgkin lymphoma involving the lung |

<!-- review:begin in-lt-20261225-epirubicin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Epirubicin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Tata Memorial Hospital [M] ( Site 1400) · Apollo Hospital ( Site 1404) · Ruby Hall Clinic ( Site 1402) and 2 more | 2025-06-30 – 2034-12-29 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT03556358](https://clinicaltrials.gov/study/NCT03556358) | Trial to Compare the Safety, Efficacy and Immunogenicity of TX05 With Herceptin® in HER2+ Early Breast Cancer | Phase 3 | Completed | 809 | Tanvex Investigational Site 7007 · Tanvex Investigational Site 7015 · Tanvex Investigational Site 7003 and 24 more | 2018-06-28 – 2021-02-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-epirubicin-1 -->

## India Market Information

The recorded products are injectables, and the list may be partial. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-epirubicin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "At least 20 single-ingredient injectable licences are recorded, all valid; the list may be partial." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-epirubicin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 11863 | Alrubicin 150mg Injection | Vial of 1 Injection | Valid |
| 13981 | Adnexa 10mg Injection | Vial of 1 Injection | Valid |
| 15737 | Adricin 10mg Injection | Vial of 5 ml Injection | Valid |
| 55983 | Ceprucin 10mg Injection | Vial of 1 Injection | Valid |
| 76935 | Epichlor 50 Injection | Vial of 1 Injection | Valid |
| 77804 | Epitaz 10mg Injection | Vial of 1 Injection | Valid |
| 77901 | Epialfa 50mg Injection | Vial of 1 Injection | Valid |
| 78770 | Erubin 10mg Injection | Vial of 1 Injection | Valid |
| 79651 | Erubin 50mg Injection | Vial of 1 Injection | Valid |
| 79784 | Epiruba 50mg Injection | Vial of 1 Injection | Valid |
| 79984 | Epitero 10 Injection | Vial of 1 Powder for Injection | Valid |
| 81148 | Epicin RD 50mg Injection | Vial of 1 Injection | Valid |
| 81693 | Epidox 10mg Injection | Vial of 1 Injection | Valid |
| 81937 | Erucin 100mg Injection | Vial of 1 Injection | Valid |
| 82096 | Epricin 10mg Injection | Vial of 1 Injection | Valid |
| 82628 | Episar 10mg Injection | Vial of 1 Injection | Valid |
| 82992 | Epifect 50mg Injection | Vial of 1 Injection | Valid |
| 89381 | Farmorubicin RD 10mg Injection | Vial of 5 ml Injection | Valid |
| 149455 | Mapsepicin 50mg Injection | Vial of 1 Injection | Valid |
| 212879 | Shilepi 50mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-epirubicin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Epirubicin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 17 |
| Pack and dosage form | vial of 5 ml Injection | 2 |
| Pack and dosage form | vial of 1 Powder for Injection | 1 |
| Strength (first ingredient only, as recorded) | Epirubicin (10mg) | 10 |
| Strength (first ingredient only, as recorded) | Epirubicin (50mg) | 8 |
| Strength (first ingredient only, as recorded) | Epirubicin (150mg) | 1 |
| Strength (first ingredient only, as recorded) | Epirubicin (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-epirubicin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (anthracycline) |
| Myelosuppression Risk | High (neutropenia and thrombocytopenia are expected with anthracyclines) |
| Emetogenicity Classification | Moderate to high |
| Monitoring Items | Complete blood count with differential, liver and renal function, cardiac function (cumulative anthracycline dose) |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Safety Considerations

- **Drug Interactions**: 487 interactions were recorded. Major-level examples include cimetidine and dolasetron. Moderate-level examples include clarithromycin, levofloxacin, bupropion, famotidine and loperamide.
- **Conditions of concern with this drug** (from the data compiled for this report, not label text): liver failure and liver disease, kidney disease, thrombocytopenia, neutropenia, agranulocytosis, myocardial infarction, cardiomyopathy and other heart disorders, and stomatitis.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but no trial or publication tests epirubicin in primary pulmonary lymphoma, so the evidence level is L5. Doxorubicin-based R-CHOP is already the standard of care, and epirubicin carries cardiac and bone marrow risks.

**To proceed, the following is needed:**
- Direct clinical or retrospective data on epirubicin in primary pulmonary lymphoma
- Comparison with the standard doxorubicin-based regimen
- Mechanism of action data and package insert warnings and contraindications
- A cardiac and haematological monitoring plan

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ellence (epirubicin hydrochloride) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0a03c798-a652-4895-b29c-3b521a89ba42) |
| 2026-12-01 | "At least 20 single-ingredient injectable licences are recorded, all valid; the list may be" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

