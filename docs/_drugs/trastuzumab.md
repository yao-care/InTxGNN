---
layout: default
title: Trastuzumab
parent: Model Prediction Only (L5)
nav_order: 856
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Trastuzumab"
predicted_indications: ["malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "kidney pelvis sarcomatoid transitional cell carcinoma", "prostatic urethra urothelial carcinoma"]
description: "Trastuzumab: predicted new indication Malignant cutaneous granular cell skin tumor (evidence level L5). In India: at least 20 listed products"
---

# Trastuzumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Trastuzumab: Malignant cutaneous granular cell skin tumor
{: .text-alpha }

## One-Sentence Summary

Trastuzumab is a HER2-targeted monoclonal antibody, originally used to treat HER2-positive breast carcinoma.
This is largely a subtype of the already established HER2-positive breast cancer indication, so the repurposing novelty is low even though the evidence is strong.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant cutaneous granular cell skin tumor |
| TxGNN Prediction Score | 0.9948 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for trastuzumab: "The HER2 (or c-erbB2) proto-oncogene encodes a transmembrane receptor protein of 185 kDa, which is structurally related to the epidermal growth factor receptor. Trastuzumab products have been shown, in both in vitro assays and in animals, to inhibit the proliferation of human tumor cells that overexpress HER2." ([DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c), label version 2026-06-26; accessed 2026-11-19.) Based on known pharmacology, trastuzumab binds HER2 and blocks its signalling. Its established effects include antibody-dependent cellular cytotoxicity (ADCC) and inhibition of downstream PI3K/AKT signalling.

HER2-positive breast cancer frequently co-occurs with hormone receptor (progesterone/estrogen receptor) positivity. Patients with PR-positive, HER2-positive tumours therefore fall within the population already treated with trastuzumab. Combining HER2 blockade with endocrine therapy is a recognised strategy in this group.

This should be viewed as an approved-indication subtype rather than a truly new indication. Benefit is expected only in confirmed HER2-positive patients. PR-positive tumours that are HER2-negative (for example luminal A) are not expected to respond.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01275677](https://clinicaltrials.gov/study/NCT01275677) | Phase 3 | Completed | 3270 | Adjuvant chemotherapy with vs without trastuzumab in node-positive or high-risk node-negative breast cancer; the most direct Phase 3 evidence |
| [NCT01750073](https://clinicaltrials.gov/study/NCT01750073) | Phase 2 | Completed | 92 | Neoadjuvant paclitaxel and cyclophosphamide with or without trastuzumab |
| [NCT00194779](https://clinicaltrials.gov/study/NCT00194779) | Phase 2 | Completed | 50 | Neoadjuvant chemotherapy regimen followed by a trastuzumab-containing regimen in HER2-positive breast cancer |
| [NCT02260531](https://clinicaltrials.gov/study/NCT02260531) | Phase 2 | Completed | 36 | Cabozantinib alone or with trastuzumab in breast cancer with brain metastases; small and exploratory |
| [NCT00134680](https://clinicaltrials.gov/study/NCT00134680) | Phase 2 | Completed | 33 | Letrozole plus trastuzumab in ErbB2-positive, ER and/or PR-positive metastatic breast cancer |
| [NCT04886531](https://clinicaltrials.gov/study/NCT04886531) | Phase 2 | Recruiting | 30 | Pre-operative neratinib, endocrine therapy and trastuzumab in ER-positive, HER2-positive cancers |
| [NCT04334330](https://clinicaltrials.gov/study/NCT04334330) | Phase 2 | Unknown | 34 | Palbociclib, trastuzumab, pyrotinib and fulvestrant in ER/PR-positive, HER2-positive brain metastases; trastuzumab effect cannot be isolated |
| [NCT02152943](https://clinicaltrials.gov/study/NCT02152943) | Phase 1 | Completed | 37 | Everolimus, letrozole and trastuzumab in hormone receptor-positive, HER2-positive advanced cancers |
| [NCT04629846](https://clinicaltrials.gov/study/NCT04629846) | Phase 3 | Completed | 517 | Pertuzumab biosimilar QL1209 with trastuzumab and docetaxel in HER2-positive, ER/PR-negative breast cancer; limited relevance to PR-positive disease |
| [NCT05868226](https://clinicaltrials.gov/study/NCT05868226) | Phase 1/2 | Recruiting | 280 | Platform trial on response prediction; indirect |

Note: NCT00053339, a Phase 3 trial of trastuzumab with or without tamoxifen, was withdrawn with no participants enrolled and provides no evidence.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27179402](https://pubmed.ncbi.nlm.nih.gov/27179402/) | 2016 | RCT | Lancet Oncol | NeoSphere 5-year analysis: neoadjuvant pertuzumab plus trastuzumab in HER2-positive breast cancer |
| [32353342](https://pubmed.ncbi.nlm.nih.gov/32353342/) | 2020 | RCT | Lancet Oncol | monarcHER: abemaciclib plus trastuzumab with or without fulvestrant in HR-positive, HER2-positive advanced breast cancer |
| [28945833](https://pubmed.ncbi.nlm.nih.gov/28945833/) | 2017 | RCT | Ann Oncol | WSG-ADAPT HER2+/HR-: de-escalation with dual HER2 blockade |
| [26874901](https://pubmed.ncbi.nlm.nih.gov/26874901/) | 2016 | RCT | Lancet Oncol | ExteNET: neratinib after trastuzumab-based adjuvant therapy |
| [29117498](https://pubmed.ncbi.nlm.nih.gov/29117498/) | 2017 | Meta-analysis | N Engl J Med | 20-year recurrence risk after stopping endocrine therapy in ER-positive early breast cancer |
| [15894097](https://pubmed.ncbi.nlm.nih.gov/15894097/) | 2005 | Meta-analysis | Lancet | Overview of randomised trials of chemotherapy and hormonal therapy in early breast cancer |
| [31410192](https://pubmed.ncbi.nlm.nih.gov/31410192/) | 2019 | Multi-cohort analysis | Theranostics | Molecular features and trastuzumab responsiveness of ER+/PR+/HER2+ (triple-positive) breast cancer |
| [21151204](https://pubmed.ncbi.nlm.nih.gov/21151204/) | 2011 | Review | Nat Rev Clin Oncol | HER2 and hormone receptor-positive breast cancer: aromatase inhibitors with anti-HER2 therapy |
| [33726508](https://pubmed.ncbi.nlm.nih.gov/33726508/) | 2021 | Review | Future Oncol | Current trends in HR+/HER2+ treatment, including chemotherapy-free combinations |
| [35640077](https://pubmed.ncbi.nlm.nih.gov/35640077/) | 2022 | Guideline | J Clin Oncol | ASCO guideline update on systemic therapy for advanced HER2-positive breast cancer |

---

<!-- review:begin in-lt-20261225-trastuzumab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Trastuzumab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02419742](https://clinicaltrials.gov/study/NCT02419742) | Safety and Efficacy of Trastuzumab as Part of Breast Cancer Treatment Regimen | Phase 4 | Completed | 110 | Yashoda Hospital · Manipal Hospital; Department of Oncology · Jehangir Clinical Development Centre Pvt. Ltd; Cancer Research Room and 3 more | 2015-08-18 – 2021-06-24 |
| [NCT06429761](https://clinicaltrials.gov/study/NCT06429761) | Phase 4 Study to Assess the Safety of Trastuzumab Deruxtecan, in Indian Patients | Phase 4 | Active Not Recruiting | 100 | Research Site | 2025-01-02 – 2026-10-31 |
| [NCT02658734](https://clinicaltrials.gov/study/NCT02658734) | A Study of Trastuzumab Emtansine in Indian Patients With Human Epidermal Growth Factor Receptor 2 (HER2)-Positive Unresectable Locally Advanced or Met… | Phase 4 | Completed | 70 | Apollo Hospitals International Limited · Manipal Hospital; Department of Oncology · Tata Memorial Hospital; Dept of Medical Oncology and 10 more | 2016-11-01 – 2019-12-14 |
| [NCT02445586](https://clinicaltrials.gov/study/NCT02445586) | Safety Study of Pertuzumab (in Combination With Trastuzumab and Docetaxel) in Indian Participants With Breast Cancer | Phase 4 | Completed | 52 | Tata Memorial Hospital; Dept of Medical Oncology · Kokilaben Dhirubhai Ambani Hospital & Medical Research Institute · Jehangir Clinical Development Centre Pvt. Ltd; Cancer Research Room and 6 more | 2015-08-17 – 2018-09-26 |
| [NCT01260194](https://clinicaltrials.gov/study/NCT01260194) | A Study of Herceptin (Trastuzumab) in Combination With Standard Chemotherapy in Patients With HER Positive Metastatic Gastric Cancer | Phase 4 | Terminated | 4 | Bangalore · New Delhi · Nagpur and 2 more | 2011-06 – 2015-01 |
| [NCT00490139](https://clinicaltrials.gov/study/NCT00490139) | ALTTO (Adjuvant Lapatinib And/Or Trastuzumab Treatment Optimisation) Study; BIG 2-06/N063D | Phase 3 | Completed | 8381 | Novartis Investigative Site | 2007-05-16 – 2021-07-01 |
| [NCT04873362](https://clinicaltrials.gov/study/NCT04873362) | A Study Evaluating the Efficacy and Safety of Adjuvant Atezolizumab or Placebo and Trastuzumab Emtansine for Participants With HER2-Positive Breast Ca… | Phase 3 | Active Not Recruiting | 1188 | Hemato Oncology Clinic Ahmedabad Pvt Ltd · Manipal Hospital · Tata Memorial Hospital and 6 more | 2021-05-04 – 2034-10-02 |
| [NCT04784715](https://clinicaltrials.gov/study/NCT04784715) | Trastuzumab Deruxtecan (T-DXd) With or Without Pertuzumab Versus Taxane, Trastuzumab and Pertuzumab in HER2-positive Metastatic Breast Cancer (DESTINY… | Phase 3 | Active Not Recruiting | 1157 | Research Site | 2021-04-26 – 2029-12-31 |
| [NCT01785420](https://clinicaltrials.gov/study/NCT01785420) | Pre Operative Trastuzumab in Operable Breast Cancer | Phase 3 | Terminated | 1100 | Tata Memorial Centre | 2013-05-08 – 2026-09-11 |
| [NCT00829166](https://clinicaltrials.gov/study/NCT00829166) | A Study of Trastuzumab Emtansine Versus Capecitabine + Lapatinib in Participants With HER2-positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 991 | Bangalore · Gurgaon · Kolkata and 2 more | 2009-02 – 2015-09 |
| [NCT05113251](https://clinicaltrials.gov/study/NCT05113251) | Trastuzumab Deruxtecan (T-DXd) Alone or in Sequence With THP, Versus Standard Treatment (ddAC-THP), in HER2-positive Early Breast Cancer | Phase 3 | Active Not Recruiting | 927 | Research Site | 2021-10-25 – 2027-04-30 |
| [NCT05152147](https://clinicaltrials.gov/study/NCT05152147) | A Study of Zanidatamab in Combination With Chemotherapy Plus or Minus Tislelizumab in Patients With HER2-positive Advanced or Metastatic Gastric and E… | Phase 3 | Active Not Recruiting | 920 | All India Institute of Medical Sciences, Bhubaneswar · Artemis Hospital · MNJ Institute of Oncology and Regional Cancer Centre and 3 more | 2021-12-02 – 2027-09-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 40 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-trastuzumab-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The data compiled for this report did not include approved indication text for any of them.

<!-- review:begin in-lic-20261201p-trastuzumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Trastuzumab has 20 valid single-ingredient registrations in India and no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-trastuzumab-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26760 | Biceltis 440mg Injection | Vial of 1 Injection | Valid |
| 72705 | Eleftha 440mg Injection | Vial of 1 Injection | Valid |
| 73635 | Eleftha 150mg Injection | Vial of 1 Injection | Valid |
| 104052 | Hervycta 440 + Injection | Vial of 1 Injection | Valid |
| 104210 | Herclon Injection | Vial of 1 Injection | Valid |
| 104242 | Hertraz 440mg Injection | Vial of 1 Injection | Valid |
| 104453 | Hersima 440mg Injection | Vial of 1 Injection | Valid |
| 104664 | Hermab 440mg Injection | Vial of 1 Injection | Valid |
| 105410 | Hersima 150mg Injection | Vial of 1 Injection | Valid |
| 105738 | Herticad 440mg Injection | Vial of 1 Injection | Valid |
| 105891 | Hermab 150mg Injection | Vial of 1 Injection | Valid |
| 152465 | Neuzumab 440mg Injection | Vial of 20 ml Injection | Valid |
| 164987 | Ontramab 440mg Injection | Vial of 1 Injection | Valid |
| 167981 | Ontramab 150mg Injection | Vial of 1 Injection | Valid |
| 216654 | Trasturel 440mg Injection | Vial of 1 Injection | Valid |
| 217215 | Trumab Injection | Vial of 1 Powder for infusion | Valid |
| 218932 | Trazumab 440mg Solution for Infusion | Vial of 1 Solution for Infusion | Valid |
| 220906 | Trasturel 150mg Injection | Vial of 1 Injection | Valid |
| 230403 | Ujvira 100mg Injection | Vial of 1 Injection | Valid |
| 234444 | Vivitra 150mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-trastuzumab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Trastuzumab the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 17 |
| Pack and dosage form | vial of 1 Powder for infusion | 1 |
| Pack and dosage form | vial of 20 ml Injection | 1 |
| Pack and dosage form | vial of 1 Solution for Infusion | 1 |
| Strength (first ingredient only, as recorded) | Trastuzumab (440mg) | 13 |
| Strength (first ingredient only, as recorded) | Trastuzumab (150mg) | 6 |
| Strength (first ingredient only, as recorded) | Trastuzumab (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-trastuzumab-1 -->

## Cytotoxicity

Trastuzumab is a targeted antibody therapy used in oncology rather than a conventional cytotoxic chemotherapy.

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (HER2-directed monoclonal antibody) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions (often combined with myelosuppressive chemotherapy) |
| Emetogenicity Classification | Low as a single agent; overall regimen depends on the combined chemotherapy |
| Monitoring Items | Cardiac function (LVEF) before and during treatment; CBC and liver and renal function when combined with chemotherapy |
| Handling Protection | Please refer to the package insert and local institutional policy for handling of antineoplastic agents |

---

## Safety Considerations

- **Drug Interactions**: 94 interactions were identified in the compiled interaction data. Examples of the **Major** level include deferiprone, samarium (153Sm) lexidronam, adalimumab and baricitinib. **Moderate** examples include paclitaxel, warfarin, dicoumarol, alemtuzumab, azathioprine, zidovudine, chloramphenicol and several vaccines (tetanus toxoid, anthrax).
- **Cardiac toxicity**: The literature compiled for this report (PMID 17687157) discusses trastuzumab-related cardiotoxicity and questions whether it is fully reversible. Cardiac monitoring is therefore an important consideration.

Warnings and contraindications from the package insert were not available. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
A completed Phase 3 RCT (NCT01275677, n=3270) and multiple randomised studies support trastuzumab-based treatment in HER2-positive breast cancer, which includes PR-positive patients. Because this is a subtype of an already approved indication, benefit applies only to confirmed HER2-positive disease.

**To proceed, the following is needed:**
- Restrict use to confirmed HER2-positive patients; there is no support for HER2-negative PR-positive disease
- Package insert warnings and contraindications from the Indian regulator (currently missing)
- Detailed mechanism of action data
- A cardiac monitoring plan (baseline and periodic LVEF assessment)
- Review of the Major drug interactions before combination use
- Dedicated evidence for the PR-positive/HER2-positive subgroup, since the Phase 3 trial data mainly cover the broader HER2-positive population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ogivri (trastuzumab-dkst) prescribing information, Biocon Biologics Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b6465b44-a6dd-f99c-d009-6851cf05169c) |
| 2026-12-01 | "Trastuzumab has 20 valid single-ingredient registrations in India and no cancelled ones." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

