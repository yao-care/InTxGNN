---
layout: default
title: Denosumab
parent: Model Prediction Only (L5)
nav_order: 242
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Denosumab: predicted new indication Severe nonproliferative diabetic retinopathy (evidence level L5). Approved use: Osteoporosis (including postmenopausal and drug-induced osteoporosis)"
monitor_inn: "Denosumab"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
---

# Denosumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Denosumab: From Osteoporosis to Severe Nonproliferative Diabetic Retinopathy
{: .text-alpha }

## One-Sentence Summary

Denosumab is a RANKL inhibitor originally used to treat osteoporosis, including postmenopausal and drug-induced osteoporosis.
The TxGNN model predicts it may be effective for **severe nonproliferative diabetic retinopathy**, but the support is **model prediction only**, with **no clinical trials** and **no directly relevant publications** for this specific indication.
A related prediction, diabetic retinopathy, has 2 publications, but neither addresses retinopathy outcomes directly.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Osteoporosis (including postmenopausal and drug-induced osteoporosis) |
| Predicted New Indication | Severe nonproliferative diabetic retinopathy |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (10 of 10) – CDSCO approval status is not included in this data |
| Number of Listed Products | 10 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for denosumab: "Denosumab products bind to RANKL, a transmembrane or soluble protein essential for the formation, function, and survival of osteoclasts, the cells responsible for bone resorption. Denosumab products prevent RANKL from activating its receptor, RANK, on the surface of osteoclasts and their precursors." ([DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd), label version 2026-11-04; accessed 2026-11-19.) Denosumab is known as a RANKL inhibitor, and its efficacy in osteoporosis is established. Mechanistically, RANKL/RANK signalling has been proposed to play a role in inflammation, vascular calcification and metabolic regulation.

A link to retinal microvascular disease or diabetes-related inflammation is therefore conceivable, but it is speculative. The only support in the data is the very high TxGNN score. No ocular efficacy or ocular safety data are available, and the mechanism cannot be cross-checked against a recorded mechanism of action.

For the broader prediction of **diabetic retinopathy** (score 0.9923), one 2024 cohort analysis suggests denosumab may reduce the incidence of type 2 diabetes and related complications compared with bisphosphonates. This is an indirect, metabolic signal and not evidence of benefit in the retina.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature is available for severe nonproliferative diabetic retinopathy. The following two publications were retrieved for the related prediction of diabetic retinopathy:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38899553](https://pubmed.ncbi.nlm.nih.gov/38899553/) | 2024 | Cohort / observational (inferred from title) | Diabetes, Obesity & Metabolism | Real-world cohort analysis with systematic review and meta-analysis. Denosumab was associated with lower incidence of type 2 diabetes, less foot ulceration and lower all-cause mortality than bisphosphonates. Microvascular outcomes, including retinopathy, were examined, but retinopathy-specific results cannot be confirmed from the available abstract. |
| [36960265](https://pubmed.ncbi.nlm.nih.gov/36960265/) | 2023 | Observational / cross-sectional (inferred from title) | Cureus | Use of the FRAX fracture risk tool in adults with type 2 diabetes. Not relevant to denosumab efficacy in retinopathy. |

<!-- review:begin in-lt-20261225-denosumab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Denosumab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01575834](https://clinicaltrials.gov/study/NCT01575834) | Efficacy and Safety of Romosozumab Treatment in Postmenopausal Women With Osteoporosis | Phase 3 | Completed | 7180 | Research Site | 2012-03-15 – 2016-12-28 |
| [NCT01077154](https://clinicaltrials.gov/study/NCT01077154) | Study of Denosumab as Adjuvant Treatment for Women With High Risk Early Breast Cancer Receiving Neoadjuvant or Adjuvant Therapy (D-CARE) | Phase 3 | Terminated | 4509 | Research Site | 2010-06-02 – 2018-03-26 |
| [NCT00925600](https://clinicaltrials.gov/study/NCT00925600) | Evaluation of New or Worsening Lens Opacifications in Men With Non-metastatic Prostate Cancer Receiving Denosumab for Bone Loss | Phase 3 | Completed | 769 | Research Site | 2009-11-30 – 2016-05-12 |
| [NCT05419427](https://clinicaltrials.gov/study/NCT05419427) | Denosumab Biosimilar Injection in Post Menopausal Women With Osteoporosis | Phase 3 | Unknown | 552 | S. R. Kalla Memorial Gastro & General Hospital | 2021-11-11 – 2024-11-24 |
| [NCT01495000](https://clinicaltrials.gov/study/NCT01495000) | A Study in Indian Postmenopausal Women With Osteoporosis to Evaluate the Efficacy and Safety of Denosumab | Phase 3 | Completed | 250 | GSK Investigational Site | 2012-01 – 2013-02 |
| [NCT03164928](https://clinicaltrials.gov/study/NCT03164928) | Safety and Efficiency of Denosumab in Pediatric Subjects With Glucocorticoid-induced Osteoporosis | Phase 3 | Completed | 24 | Gandhi Medical College · KLES Dr Prabhakar Kore Hospital and Medical Research Centre · Sir Ganga Ram Hospital and 1 more | 2018-05-07 – 2023-12-20 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 6 trials found, 6 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-denosumab-1 -->

## India Market Information

Approved indication text was not recorded for these registrations. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-denosumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Five of the 10 valid registrations are listed." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-denosumab-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 58562 | Denu Injection | Prefilled syringe of 1 ml Injection | Valid |
| 59166 | Denosurel 120mg Injection | Vial of 1 Injection | Valid |
| 60203 | Denolite Injection | Prefilled syringe of 1 ml Injection | Valid |
| 60751 | Denaxa Injection | Prefilled syringe of 1 Injection | Valid |
| 61547 | Denorange Injection | Prefilled syringe of 1 ml Injection | Valid |
| 73057 | Esentra 60mg Injection | Vial of 1 Injection | Valid |
| 161730 | Olimab 60mg Injection | Prefilled syringe of 1 Injection | Valid |
| 173788 | Prolia Solution for Injection | Prefilled syringe of 1 Solution for Injection | Valid |
| 184573 | Rozel Injection | Prefilled syringe of 1 ml Injection | Valid |
| 243842 | Xgeva Solution for Injection | Vial of 1 Solution for Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-denosumab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Denosumab the data hold 10 product entries; entries not marked as discontinued: 10; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | prefilled syringe of 1 ml Injection | 4 |
| Pack and dosage form | prefilled syringe of 1 Injection | 2 |
| Pack and dosage form | vial of 1 Injection | 2 |
| Pack and dosage form | vial of 1 Solution for Injection | 1 |
| Pack and dosage form | prefilled syringe of 1 Solution for Injection | 1 |
| Strength (first ingredient only, as recorded) | Denosumab (60mg) | 5 |
| Strength (first ingredient only, as recorded) | Denosumab (60mg/ml) | 3 |
| Strength (first ingredient only, as recorded) | Denosumab (120mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 10 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-denosumab-1 -->

## Safety Considerations

- **Drug Interactions**: 193 interactions were recorded. The ones listed here are all moderate. They include corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone, methylprednisolone), immunosuppressants and related agents (tacrolimus, mercaptopurine, dupilumab, levamisole, trimetrexate), radiopharmaceuticals (ibritumomab tiuxetan, iobenguane I-131, tositumomab), and corticotropin and tetracosactide.

Please refer to the package insert for warnings and contraindications. No ocular safety data are available for denosumab.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score alone (L5), with no clinical trials and no direct literature on retinopathy. The mechanistic link between RANKL inhibition and retinal microvascular disease is hypothetical.

**To proceed, the following is needed:**
- Full-text review of PMID 38899553 to check whether it contains retinopathy-specific outcomes, which could support an upgrade to L4
- Detailed mechanism of action data and preclinical evidence linking RANKL/RANK signalling to diabetic retinopathy
- Package insert warnings and contraindications for the registered Indian products
- Ocular safety and efficacy data, including whether systemic administration is suitable for a retinal indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd) |
| 2026-12-01 | "Five of the 10 valid registrations are listed." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 10 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 6 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

