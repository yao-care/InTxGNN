---
layout: default
title: Sirolimus
parent: Model Prediction Only (L5)
nav_order: 775
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Sirolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "uterine corpus perivascular epithelioid cell tumor", "benign PEComa", "lung PEComa", "vulva sarcoma"]
description: "Sirolimus: predicted new indication Liposarcoma (evidence level L5). In India: 15 listed products (15 not discontinued)"
---

# Sirolimus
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

## Sirolimus: Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Sirolimus is an mTOR inhibitor that is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The TxGNN model predicts it may be useful for **liposarcoma**. Only **1 completed single-arm Phase 2 trial** (a sirolimus combination) is linked, and it has no posted results. No published study directly tests sirolimus in liposarcoma, so the evidence is classed as model prediction only.

<!-- review:begin in-lic-20261201s-sirolimus-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sirolimus is an mTOR inhibitor that is currently marketed in India under 15 valid licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-sirolimus-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (15 of 15) – CDSCO approval status is not included in this data |
| Number of Listed Products | 15 (valid: 15) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for sirolimus: "Sirolimus in FYARRO is an inhibitor of mechanistic target of rapamycin kinase (mTOR, previously known as mammalian target of rapamycin). mTOR, a serine threonine kinase, is downstream of the PI3K/AKT pathway, controls key cellular processes such as cell survival, growth, and proliferation, and is commonly dysregulated in several human cancers. In cells, sirolimus binds to the immunophilin, FK Binding Protein-12 (FKBP-12), to generate an immunosuppressive complex." ([DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf), label version 2026-09-09; accessed 2026-11-19.) Sirolimus is known to inhibit mTORC1. Activation of the PI3K/AKT/mTOR pathway has been reported in soft tissue sarcomas, including liposarcoma. Blocking mTORC1 could therefore slow tumour growth.

This is a mechanistic hypothesis only. The linked trial tests sirolimus in combination with another drug, so sirolimus's own contribution cannot be separated. The sarcoma literature is limited to reviews. Transplant data showing lower cancer risk under sirolimus are indirect and do not show activity against liposarcoma.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02821507](https://clinicaltrials.gov/study/NCT02821507) | Phase 2 | Completed | 70 | Single-arm, multicentre trial of sirolimus plus cyclophosphamide in metastatic or unresectable myxoid liposarcoma and chondrosarcoma. It was motivated by preclinical data suggesting mTOR inhibition can prevent tumour growth. No results are published or posted, and the combination design cannot isolate sirolimus's effect. |

## Literature Evidence

None of these publications reports a test of sirolimus in liposarcoma. They are background or indirect evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16434506](https://pubmed.ncbi.nlm.nih.gov/16434506/) | 2006 | RCT (indirect) | J Am Soc Nephrol | In renal transplant recipients, switching to sirolimus after early cyclosporine withdrawal reduced the risk of cancer. This is a transplant outcome, not liposarcoma treatment. |
| [39796641](https://pubmed.ncbi.nlm.nih.gov/39796641/) | 2024 | Review | Cancers | Overview of novel therapeutics in soft tissue sarcoma. |
| [37222206](https://pubmed.ncbi.nlm.nih.gov/37222206/) | 2023 | Review | Curr Opin Oncol | Rationale and results of recent trials of molecular-targeted agents in advanced sarcomas. |
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bull Cancer | Targeted treatments for molecular subgroups of rare connective tissue tumours and sarcomas. |
| [26093731](https://pubmed.ncbi.nlm.nih.gov/26093731/) | 2015 | Review | Transplant Proc | Cancer screening in renal transplant patients on long-term immunosuppression (indirect). |

<!-- review:begin in-lt-20261225-sirolimus-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Sirolimus is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00195481](https://clinicaltrials.gov/study/NCT00195481) | Study Evaluating Sirolimus in Kidney Transplant Recipients in India | Phase 4 | Completed | 100 | Bangalore · Sāket · Chennai and 1 more | 2004-04 – 2005-12 |
| [NCT00917163](https://clinicaltrials.gov/study/NCT00917163) | SERIES III RUN-IN Clinical Trial: A Comparison of the Supralimus® Stent With the Xience V™ Stent | Phase 4 | Terminated | 13 | Life Care Institute · Shri.Jayadeva Institute of Cardiology · P.R.S Hospital and 11 more | 2009-07 – 2010-05 |
| [NCT00631371](https://clinicaltrials.gov/study/NCT00631371) | Study Comparing Bevacizumab + Temsirolimus vs. Bevacizumab + Interferon-Alfa In Advanced Renal Cell Carcinoma Subjects | Phase 3 | Completed | 791 | Vedanta Institute of Medical Sciences · Healthcare Global Enterprises Limited · Lakeshore Hospital & Research Center Limited and 7 more | 2008-04 – 2015-04 |
| [NCT03112603](https://clinicaltrials.gov/study/NCT03112603) | A Study of Ruxolitinib vs Best Available Therapy (BAT) in Patients With Steroid-refractory Chronic Graft vs. Host Disease (GvHD) After Bone Marrow Tra… | Phase 3 | Completed | 330 | Novartis Investigative Site | 2017-06-29 – 2022-12-15 |
| [NCT00489164](https://clinicaltrials.gov/study/NCT00489164) | Feasibility Study With the Sirolimus-Eluting BX Velocity Balloon-Expandable Stent in the Treatment of Diabetic Patients With Native Coronary Artery Le… | Phase 1/2 | Terminated | 83 | Batra Hospital & Research Centre · Apollo Hospital · Jaslok Hospital & Research Centre and 1 more | 2002-08 – 2004-05 |
| [NCT04236609](https://clinicaltrials.gov/study/NCT04236609) | Randomized Comparison of Abluminus DES+ Sirolimus-Eluting Stents Versus Everolimus-Eluting Stents in Coronary Artery Disease Patients With Diabetes Me… | N/A | Completed | 3050 | Madras Medical Mission · Krishna Institute of Medical Sciences | 2020-06-15 – 2024-11-30 |
| [NCT01369433](https://clinicaltrials.gov/study/NCT01369433) | A Rollover Protocol to Allow Continued Access to Tivozanib (AV 951) for Subjects Enrolled in Other Tivozanib Protocols | N/A | Terminated | 225 | AVEO Investigational Site | 2010-06 – 2015-10 |
| [NCT00811616](https://clinicaltrials.gov/study/NCT00811616) | A Safety and Efficacy of Supralimus™ Core™ Sirolimus Eluting Stent at MAX DDHV Institute | N/A | Completed | 105 | Max Heart and Vascular Institute | 2006-07 – 2008-03 |
| [NCT02296749](https://clinicaltrials.gov/study/NCT02296749) | Bioavailability Study of Sirolimus Tablets 2 mg Under Fasting Condition | Phase 1 | Completed | 60 | Bioserve Clinical Research Pvt. Ltd | 2010-01 – 2010-02 |
| [NCT02296762](https://clinicaltrials.gov/study/NCT02296762) | Bioavailability Study of Sirolimus Tablets 2 mg Under Fed Condition | Phase 1 | Completed | 36 | Bioserve Clinical Research Pvt. Ltd | 2010-02 – 2010-02 |
| [NCT01507519](https://clinicaltrials.gov/study/NCT01507519) | Study Safety and Performance of the Biomime Stent in Patients With Single, De Novo, Non-Complex Coronary Lesions | N/A | Completed | 30 | Life Care Institute of Medical Sciences & Research | 2009-04 – 2011-03 |
| [NCT01121744](https://clinicaltrials.gov/study/NCT01121744) | Supralimus-Core™ Pharmacokinetic (PK) Study | N/A | Completed | 20 | Life Care Institute of Medical Science & research · Shree B. D. Mahavir Heart Institute · Baroda Heart Institute & Research Center and 1 more | 2010-04 – 2011-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 12 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-sirolimus-1 -->

## India Market Information

In the Indian Medicine Dataset, sirolimus is recorded as oral tablets, a capsule and an injection. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved-indication text is not recorded in the local data.

<!-- review:begin in-lic-20261201s-sirolimus-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Sirolimus has 15 valid licences, all for single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-sirolimus-2 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 77810 | Emtor 1mg Tablet | Strip of 10 tablets | Valid |
| 126694 | Limus 1mg Tablet | Strip of 10 tablets | Valid |
| 185292 | Rapacan 1mg Tablet | Strip of 10 tablets | Valid |
| 185868 | Rapamune 1mg Tablet | Strip of 10 tablets | Valid |
| 188877 | Rocas 1mg Tablet | Strip of 6 tablets | Valid |
| 189703 | Raparen 1mg Tablet | Strip of 10 tablets | Valid |
| 190334 | Rapasim 1 Tablet | Strip of 10 tablets | Valid |
| 190480 | Rapacan 2mg Capsule | Strip of 10 capsules | Valid |
| 191166 | Raparen 1mg Injection | Vial of 1 Injection | Valid |
| 194644 | Rapolax 1mg Tablet | Strip of 10 tablets | Valid |
| 200266 | Siromus 1mg Tablet | Strip of 6 tablets | Valid |
| 202617 | Sirova 1mg Tablet | Strip of 10 tablets | Valid |
| 203491 | Siropan 1mg Tablet | Strip of 10 tablets | Valid |
| 208617 | Sirotrend 1mg Tablet | Strip of 10 tablets | Valid |
| 222768 | Toraft 1mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-sirolimus-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Sirolimus the data hold 15 product entries; entries not marked as discontinued: 15; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 11 |
| Pack and dosage form | strip of 6 tablets | 2 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Strength (first ingredient only, as recorded) | Sirolimus (1mg) | 14 |
| Strength (first ingredient only, as recorded) | Sirolimus (2mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 15 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-sirolimus-1 -->

## Safety Considerations

- **Drug Interactions**: 645 interactions are recorded. Examples classed as Major include amphotericin B (including the lipid complex), mesalazine, balsalazide and clarithromycin. Moderate examples include several corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), antidiabetic agents (metformin, pioglitazone, acarbose, alogliptin, canagliflozin, dapagliflozin), cimetidine and aprepitant.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting study is an unpublished single-arm Phase 2 combination trial. No published study tests sirolimus in liposarcoma, and the remaining literature is indirect. The high model score and the plausible mTOR rationale justify further research, not a decision to advance.

**To proceed, the following is needed:**
- Results of NCT02821507, with the liposarcoma subgroup and the contribution of sirolimus separated from cyclophosphamide
- Published clinical studies of sirolimus in liposarcoma
- Detailed mechanism-of-action data
- Package insert warnings and contraindications for the marketed products
- A plan to manage the large number of drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for sirolimus are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fyarro (sirolimus) prescribing information, Aadi Bioscience, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0f9bb784-53e2-46f9-a65d-1c6c2a230eaf) |
| 2026-12-01 | "Sirolimus is an mTOR inhibitor that is currently marketed in India under 15 valid licences" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Sirolimus has 15 valid licences, all for single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 15 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

