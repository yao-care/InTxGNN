---
layout: default
title: Atezolizumab
parent: Model Prediction Only (L5)
nav_order: 78
evidence_level: L5
indication_count: 6
monitor_inn: "Atezolizumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-24
description: "Atezolizumab: predicted new indication Uterine ligament adenocarcinoma (evidence level L5). Approved use: Transitional cell carcinoma"
---

# Atezolizumab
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

## Atezolizumab: From Transitional Cell Carcinoma to Uterine Ligament Adenocarcinoma
{: .text-alpha }

## One-Sentence Summary

Atezolizumab is an injectable antibody-based cancer immunotherapy.
The TxGNN model predicts it may be effective for **uterine ligament adenocarcinoma**, but **no clinical trials and no publications** currently support this specific prediction. It is a computational signal only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Transitional cell carcinoma (relation recorded in the knowledge graph; the local licence records give no indication text) |
| Predicted New Indication | Uterine ligament adenocarcinoma |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for atezolizumab: "PD L1 may be expressed on tumor cells and/or tumor infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD L1 to the PD 1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation and cytokine production. […] Atezolizumab is a monoclonal antibody that binds to PD L1 and blocks its interactions with both PD 1 and B7.1 receptors." ([DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee), label version 2026-10-13; accessed 2026-11-19.) Atezolizumab is generally known as an antibody that blocks PD-L1, which may restore T-cell activity against tumour cells. A plausible rationale is that gynaecological adenocarcinomas can express PD-L1 and may respond to this approach.

Nothing in the compiled data confirms this for uterine ligament adenocarcinoma. The score (0.9993) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The high score should not be read as clinical evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for uterine ligament adenocarcinoma.

---

## Literature Evidence

Currently no related literature available for uterine ligament adenocarcinoma.

---

## Closest Supported Alternative: Endocervical Carcinoma

The second-ranked prediction, **endocervical carcinoma** (score 0.9992), is the only prediction in this candidate with registered trials. These are early-phase studies, and no results were provided in the data.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02921269](https://clinicaltrials.gov/study/NCT02921269) | Phase 2 | Completed | 11 | Atezolizumab plus bevacizumab in recurrent, persistent or metastatic cervical cancer. The sample is very small and no results were provided. |
| [NCT03738228](https://clinicaltrials.gov/study/NCT03738228) | Phase 1 | Completed | 40 | Atezolizumab as an immune primer and with extended-field chemoradiotherapy in node-positive locally advanced cervical cancer. It gives feasibility and safety signals only. |

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37467967](https://pubmed.ncbi.nlm.nih.gov/37467967/) | 2023 | Review | Biomedical Journal | Small cell neuroendocrine carcinoma of the cervix. It notes limited data, mostly case series, and discusses emerging therapies. It is not specific to atezolizumab. |

The other predictions (adenoid cystic carcinoma of the cervix uteri, uterine ligament serous adenocarcinoma, and signet ring cell and intestinal variants of cervical mucinous adenocarcinoma) have no trials or literature in the compiled data.

---

<!-- review:begin in-lt-20261225-atezolizumab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Atezolizumab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT04873362](https://clinicaltrials.gov/study/NCT04873362) | A Study Evaluating the Efficacy and Safety of Adjuvant Atezolizumab or Placebo and Trastuzumab Emtansine for Participants With HER2-Positive Breast Ca… | Phase 3 | Active Not Recruiting | 1188 | Hemato Oncology Clinic Ahmedabad Pvt Ltd · Manipal Hospital · Tata Memorial Hospital and 6 more | 2021-05-04 – 2034-10-02 |
| [NCT02928406](https://clinicaltrials.gov/study/NCT02928406) | A Study of Atezolizumab in Locally Advanced or Metastatic Urothelial or Non-Urothelial Carcinoma of the Urinary Tract | Phase 3 | Completed | 1004 | HealthCare Global Cancer Centre; Medical Oncology · Artemis Health Institute · Max Super Speciality Hospital and 1 more | 2016-11-30 – 2022-12-12 |
| [NCT03125902](https://clinicaltrials.gov/study/NCT03125902) | A Study of Atezolizumab and Paclitaxel Versus Placebo and Paclitaxel in Participants With Previously Untreated Locally Advanced or Metastatic Triple N… | Phase 3 | Completed | 653 | Yashoda Hospital · Manipal Hospital; Department of Oncology · Tata Memorial Hospital; Dept of Medical Oncology and 9 more | 2017-08-25 – 2023-01-17 |
| [NCT07625644](https://clinicaltrials.gov/study/NCT07625644) | BL-M14D1 Plus Atezolizumab vs Standard of Care in First-Line Extensive-Stage Small Cell Lung Cancer (BrenDeLL-Lung01) | Phase 3 | Recruiting | 550 | Fortis Hospital Bangalore · Erode Cancer Center · Sarvodaya Hospital and Research Institute and 6 more | 2026-08-04 – 2031-06 |
| [NCT06646276](https://clinicaltrials.gov/study/NCT06646276) | A Study to Compare the Efficacy and Safety of BMS-986489 (Atigotatug+ Nivolumab Fixed Dose Combination) in Combination With Carboplatin Plus Etoposide… | Phase 3 | Recruiting | 530 | Local Institution - 0274 · Local Institution - 0278 · Local Institution - 0271 and 2 more | 2025-02-25 – 2031-07-14 |
| [NCT03191786](https://clinicaltrials.gov/study/NCT03191786) | A Study of Atezolizumab Compared With a Single-Agent Chemotherapy in Treatment Naïve Participants With Locally Advanced or Recurrent or Metastatic Non… | Phase 3 | Completed | 453 | HealthCare Global Cancer Centre; Medical Oncology · Kailash Cancer Hospital and Research Center · P.D. Hinduja Nat. Hospital & Med. Research Centre and 10 more | 2017-09-11 – 2023-10-25 |
| [NCT03452137](https://clinicaltrials.gov/study/NCT03452137) | A Study of Atezolizumab (Anti-PD-L1 Antibody) as Adjuvant Therapy After Definitive Local Therapy in Patients With High-Risk Locally Advanced Squamous… | Phase 3 | Terminated | 406 | Medanta-The Medicity · Tata Memorial Hospital; Dept of Medical Oncology | 2018-04-03 – 2024-03-06 |
| [NCT04177108](https://clinicaltrials.gov/study/NCT04177108) | A Study of Ipatasertib in Combination With Atezolizumab and Paclitaxel as a Treatment for Participants With Locally Advanced or Metastatic Triple-Nega… | Phase 3 | Completed | 242 | Sahyadri Super Specialty Hospital Hadapsar | 2019-11-25 – 2023-02-28 |
| [NCT05878691](https://clinicaltrials.gov/study/NCT05878691) | A Study of GRC 54276 in Participants With Advanced Solid Tumors and Lymphomas. | Phase 1 | Active Not Recruiting | 320 | Hcg City Cancer Centre · Mahatma Gandhi Cancer Hospital and Research Institute · Artemis Hospital and 13 more | 2022-06-28 – 2027-07-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-atezolizumab-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 217022 | Tecentriq 1200mg Injection | Vial of 20 ml Solution for Infusion | Valid |
| 219483 | Tecentriq Injection | Vial of 14 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, atezolizumab is recorded as Tecentriq injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text, so the approved uses cannot be confirmed from the compiled data.

<!-- review:begin in-lic-20261201s-atezolizumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are valid single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-atezolizumab-1 -->

---

<!-- review:begin in-lf-20261225-atezolizumab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Atezolizumab the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 14 ml Injection | 1 |
| Pack and dosage form | vial of 20 ml Solution for Infusion | 1 |
| Strength (first ingredient only, as recorded) | Atezolizumab (840mg) | 1 |
| Strength (first ingredient only, as recorded) | Atezolizumab (60mg/ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-atezolizumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (PD-L1 checkpoint inhibitor), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 75 interactions in total. The first 20 reviewed include:
  - **Major**: adalimumab, baricitinib, and live BCG vaccine (Tice substrain).
  - **Moderate**: corticosteroids (hydrocortisone, prednisone, prednisolone, methylprednisolone, dexamethasone, betamethasone, budesonide, triamcinolone, deflazacort), roflumilast, azathioprine, alemtuzumab, anakinra, alefacept, and several vaccines (tetanus toxoid, anthrax, adenovirus type 4).
  - Most of these involve immunosuppressants or live or inactivated vaccines, so combination use needs review.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
There are no trials or publications for uterine ligament adenocarcinoma, so the evidence level is L5 and the prediction rests on the model score alone. Endocervical carcinoma is the better-supported direction, but its evidence is limited to one small Phase 2 trial (n=11) and one Phase 1 trial.

**To proceed, the following is needed:**
- Mechanism of action data and PD-L1 expression data for uterine ligament adenocarcinoma
- Trial results or published outcomes for the cervical cancer studies (NCT02921269, NCT03738228)
- Package insert warnings and contraindications for the Indian products, and the approved indication text
- A decision on whether to prioritise endocervical carcinoma over the top-ranked prediction

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee) |
| 2026-12-01 | "Both licences are valid single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

