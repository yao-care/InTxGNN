---
layout: default
title: Exemestane
parent: Model Prediction Only (L5)
nav_order: 335
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Exemestane: predicted new indication Antithrombin deficiency type 2 (evidence level L5). Approved use: Not available in the registration data compiled for this report"
monitor_inn: "Exemestane"
predicted_indications: ["antithrombin deficiency type 2", "amenorrhea (disease)", "factor 5 excess with spontaneous thrombosis", "heparin cofactor 2 deficiency", "thrombophilia", "migraine disorder", "migraine with brainstem aura"]
---

# Exemestane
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

## Exemestane: From Breast Cancer to Antithrombin Deficiency Type 2
{: .text-alpha }

## One-Sentence Summary

Exemestane is a steroidal, irreversible aromatase inhibitor that lowers estrogen levels. It is marketed in India under several brand names.
The TxGNN model (deep learning) predicts it may be effective for **antithrombin deficiency type 2**, but this is a model prediction only, with **0 clinical trials** and **0 publications** supporting it.
Evidence is therefore at the model-prediction level, and no plausible mechanistic link has been identified.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the registration data compiled for this report (the approved indication text is empty for all licences) |
| Predicted New Indication | Antithrombin deficiency type 2 |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for exemestane: "Breast cancer cell growth may be estrogen-dependent. Aromatase is the principal enzyme that converts androgens to estrogens both in pre- and postmenopausal women. […] Exemestane is an irreversible, steroidal aromatase inactivator, structurally related to the natural substrate androstenedione." ([DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3), label version 2025-12-24; accessed 2026-11-19.) Based on known pharmacology, exemestane is a steroidal irreversible aromatase inhibitor that lowers circulating estrogen. It is generally used in hormone-receptor-positive breast cancer in postmenopausal women.

Antithrombin deficiency type 2 is a hereditary defect in the function of the SERPINC1 gene product. Estrogen lowering is not expected to correct this defect. Any effect on thrombotic risk would be indirect and speculative. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the list show the same pattern:

- **Amenorrhea:** The literature (cohort studies and reviews, mostly in breast cancer) treats amenorrhea as a marker of ovarian function after chemotherapy or ovarian suppression. It is not a condition treated by exemestane, and aromatase inhibition would not be expected to treat it.
- **Thrombophilia-related conditions** (factor 5 excess with spontaneous thrombosis, heparin cofactor 2 deficiency, thrombophilia): There are no trials or literature. Aromatase inhibitors have shown lower venous thromboembolism rates than tamoxifen in breast cancer, but this is a different context and does not address inherited thrombophilia.
- **Migraine disorder and migraine with brainstem aura:** There is no clinical evidence. Estrogen lowering could theoretically influence estrogen-withdrawal-sensitive migraine, but the direction of effect is uncertain.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top predicted indication, antithrombin deficiency type 2.

For the second-ranked prediction (amenorrhea), five indirect publications were retrieved. They are not evidence for a therapeutic indication:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23108951](https://pubmed.ncbi.nlm.nih.gov/23108951/) | 2013 | Cohort | Annals of Oncology | Ovarian function recovery in breast cancer patients with chemotherapy-induced amenorrhea who switched from tamoxifen to exemestane |
| [26178334](https://pubmed.ncbi.nlm.nih.gov/26178334/) | 2015 | Review | Oncology (Williston Park) | Role of ovarian suppression in premenopausal women with hormone-receptor-positive early breast cancer |
| [26951320](https://pubmed.ncbi.nlm.nih.gov/26951320/) | 2016 | Review | Journal of Clinical Oncology | Whether estradiol monitoring is necessary during ovarian suppression for breast cancer |
| [31379370](https://pubmed.ncbi.nlm.nih.gov/31379370/) | 2019 | Review | Recenti Progressi in Medicina | Current role of LHRH analogues in premenopausal breast cancer |
| [28118723](https://pubmed.ncbi.nlm.nih.gov/28118723/) | 2016 | Review | Klinicka Onkologie | Aromatase inhibitor treatment in postmenopausal breast cancer and management of side effects |

<!-- review:begin in-lt-20261225-exemestane-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Exemestane is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05514054](https://clinicaltrials.gov/study/NCT05514054) | A Study of Imlunestrant Versus Standard Endocrine Therapy in Participants With Early Breast Cancer | Phase 3 | Active Not Recruiting | 8000 | Hemato Oncology Clinic · KD Hospital · Medstar Speciality Hospital and 15 more | 2022-10-04 – 2032-03 |
| [NCT05952557](https://clinicaltrials.gov/study/NCT05952557) | An Adjuvant Endocrine-based Therapy Study of Camizestrant (AZD9833) in ER+/HER2- Early Breast Cancer (CAMBRIA-2) | Phase 3 | Active Not Recruiting | 5511 | Research Site | 2023-10-05 – 2037-05-06 |
| [NCT05774951](https://clinicaltrials.gov/study/NCT05774951) | A Study of Camizestrant in ER+/HER2- Early Breast Cancer After at Least 2 Years of Standard Adjuvant Endocrine Therapy | Phase 3 | Recruiting | 4300 | Research Site | 2023-03-31 – 2036-05-29 |
| [NCT00066703](https://clinicaltrials.gov/study/NCT00066703) | Triptorelin With Either Exemestane or Tamoxifen in Treating Premenopausal Women With Hormone-Responsive Breast Cancer | Phase 3 | Completed | 2672 | Tata Memorial Hospital | 2003-11-03 – 2024-10-23 |
| [NCT05827081](https://clinicaltrials.gov/study/NCT05827081) | Phase IIIb Study of Ribociclib + ET in Early Breast Cancer | Phase 3 | Active Not Recruiting | 1466 | Novartis Investigative Site | 2024-02-28 – 2030-09-20 |
| [NCT04975308](https://clinicaltrials.gov/study/NCT04975308) | A Study of Imlunestrant, Investigator's Choice of Endocrine Therapy, and Imlunestrant Plus Abemaciclib in Participants With ER+, HER2- Advanced Breast… | Phase 3 | Active Not Recruiting | 874 | Medstar Speciality Hospital · Regional Cancer Centre - Thiruvananthapuram · HCG Cancer Centre and 6 more | 2021-10-04 – 2027-08 |
| [NCT06380751](https://clinicaltrials.gov/study/NCT06380751) | Saruparib (AZD5305) Plus Camizestrant or Plus Endocrine Therapy, Compared With CDK4/6 Inhibitor Plus Endocrine Therapy or Plus Camizestrant in HR-Posi… | Phase 3 | Recruiting | 788 | Research Site | 2024-08-01 – 2031-12-30 |
| [NCT07062965](https://clinicaltrials.gov/study/NCT07062965) | A Study to Learn About the Study Medicine Called PF-07248144 in Combination With Fulvestrant in People With HR-positive, HER2-negative Advanced or Met… | Phase 3 | Recruiting | 400 | Nirmal Hospital Pvt Ltd. · Artemis hospital · Spandana Oncology Centre (SOC) and 7 more | 2025-08-05 – 2030-11-04 |
| [NCT04906395](https://clinicaltrials.gov/study/NCT04906395) | Ovarian Suppression Evaluating Subcutaneous Leuprolide Acetate in Breast Cancer | Phase 3 | Active Not Recruiting | 250 | HCG City Cancer Centre · Apollo Hospitals · HCG Cancer Centre and 11 more | 2021-07-01 – 2027-01-30 |
| [NCT05645536](https://clinicaltrials.gov/study/NCT05645536) | Safety Extension Study for Subjects With HR+, HER2- Breast Cancer for Subjects Who Have Completed the OVELIA Study | Phase 3 | Enrolling By Invitation | 250 | Unique Hospital Multispecialty & Research Institute · SRV AGADI Hospital and Research Centre · Oncoville Cancer Hospital and Research Centre and 5 more | 2022-12-28 – 2030-03 |
| [NCT03176238](https://clinicaltrials.gov/study/NCT03176238) | Study in Post-menopausal Women With Hormone Receptor Positive, HER2-negative Advanced Breast Cancer | Phase 3 | Completed | 235 | Novartis Investigative Site | 2013-03-29 – 2019-01-29 |
| [NCT06105632](https://clinicaltrials.gov/study/NCT06105632) | A Study to Learn About the Study Medicine Called PF-07220060 in Combination With Fulvestrant in People With HR-positive, HER2-negative Advanced or Met… | Phase 2 | Active Not Recruiting | 333 | Sahyadri Super Speciality Hospital · Rajiv Gandhi Cancer Institute And Research Centre | 2024-01-09 – 2028-01-21 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 15 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-exemestane-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 16628 | Aromasin 25mg Tablet | Strip of 15 tablets | Valid |
| 74595 | Exeget 25mg Tablet | Strip of 10 tablets | Valid |
| 75614 | Exmasin 25mg Tablet | Strip of 5 tablets | Valid |
| 76776 | Exetraz 25mg Tablet | Strip of 10 tablets | Valid |
| 243847 | Xtane Tablet | Bottle of 30 tablets | Valid |
| 244021 | Xemasin 25mg Tablet | Strip of 10 tablets | Valid |
| 244202 | Xmalon 25mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, exemestane is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124b-exemestane-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Two further valid single-ingredient licences (76776 Exetraz, Alkem; 244202 Xmalon, Celon) are not shown. All 7 registrations are valid." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-exemestane-1 -->

<!-- review:begin in-lf-20261225-exemestane-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Exemestane the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | bottle of 30 tablets | 1 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Pack and dosage form | strip of 5 tablets | 1 |
| Strength (first ingredient only, as recorded) | Exemestane (25mg) | 7 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-exemestane-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Hormonal (endocrine) therapy, not a conventional cytotoxic agent |
| Myelosuppression Risk | Low |
| Emetogenicity Classification | Low |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions:** 203 interactions were recorded. Two are rated Moderate: dexamethasone and troglitazone. The rest have no severity rating, and include pantoprazole, omeprazole, metformin, simvastatin, morphine, and aspirin (acetylsalicylic acid).
- **Contraindications:** The literature notes that aromatase inhibitors are contraindicated in women with functional ovaries, so premenopausal use requires concurrent ovarian suppression.

Please also refer to the package insert for full warnings and contraindications, which were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction has only a high model score. There are no clinical trials or literature, and no plausible mechanistic link between estrogen suppression and correcting an antithrombin functional defect. None of the other six predicted indications has direct supporting evidence either.

**To proceed, the following is needed:**
- Package insert warnings, contraindications, and approved indication text from the India regulatory source, which are currently missing and block safety screening
- Mechanism of action data from DrugBank to allow a proper mechanistic-link analysis
- Preclinical or mechanistic evidence connecting aromatase inhibition to antithrombin or other coagulation pathways, if the prediction is to be pursued
- Re-evaluation of the predictions with more plausible biology, since the thrombophilia and migraine predictions are likewise unsupported

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Aromasin (exemestane) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cf066b7a-032a-416c-8d40-15ba581423e3) |
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

