---
layout: default
title: Ceritinib
parent: Model Prediction Only (L5)
nav_order: 164
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Ceritinib: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Non-small cell lung carcinoma"
monitor_inn: "Ceritinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "hamartoma of lung", "lung benign neoplasm", "lung germ cell tumor", "pulmonary sulcus neoplasm", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "junctional epidermolysis bullosa"]
---

# Ceritinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Ceritinib: From Non-Small Cell Lung Cancer to fibromatosis, gingival
{: .text-alpha }

## One-Sentence Summary

Ceritinib is an oral ALK inhibitor originally used to treat non-small cell lung carcinoma and lung cancer.
The TxGNN model's top-ranked prediction is **gingival fibromatosis**, but there are **no clinical trials and no publications** supporting it.
This is a purely computational signal and should be treated as a hypothesis, not as evidence of benefit.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Non-small cell lung carcinoma; lung cancer (the approved indication text is not available in the India registration record) |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ceritinib: "Ceritinib is a kinase inhibitor. Targets of ceritinib inhibition identified in either biochemical or cellular assays at clinically relevant concentrations include ALK, insulin-like growth factor 1 receptor (IGF-1R), insulin receptor (InsR), and ROS1." ([DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e), label version 2026-10-28; accessed 2026-11-19.) Based on known information, ceritinib is a kinase inhibitor with activity against ALK, ROS1 and IGF-1R. Its efficacy in ALK-rearranged non-small cell lung cancer is established, but it has no established role in gingival fibromatosis.

The relationship between the original and predicted indications is weak. Gingival fibromatosis is a benign overgrowth of gum tissue. There is no known link between ALK/ROS1 signalling and this condition. The high score (0.9986) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other top predictions show the same pattern:
- **Lung-related tumours** (fibroma of lung, hamartoma of lung, lung hilum carcinoma, pulmonary sulcus neoplasm): these are in the same organ as the approved indication. Malignant ALK-positive cases would already fall under the current indication. For benign tumours, there is no evidence that ALK/ROS1 drives them.
- **Lung benign neoplasm** (rank 5): the 20 retrieved publications actually concern ALK/ROS1-rearranged NSCLC, which is malignant and already the approved indication. They do not address benign tumours, so this evidence is indirect at best.
- **Lung germ cell tumour** (rank 6): the literature covers other ALK-altered tumours (neuroblastoma case reports, a glioblastoma Phase 0 trial, an ALK-positive pulmonary carcinoid), not germ cell tumours. It is flagged as a research question only.
- **Genetic disorders** (inclusion body myopathy with Paget disease, junctional epidermolysis bullosa, leukomelanoderma syndrome): no mechanistic link to kinase inhibition.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for the top predicted indication (gingival fibromatosis) or for any of the other nine predictions.

---

## Literature Evidence

Currently no related literature available for the top predicted indication (gingival fibromatosis).

Literature was retrieved for three lower-ranked predictions, but it is indirect. The most informative items are shown below for context. They concern the approved ALK/ROS1 NSCLC use and the ceritinib safety profile, not the predicted new indications.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28126333](https://pubmed.ncbi.nlm.nih.gov/28126333/) | 2017 | RCT (Phase 3, ASCEND-4) | Lancet | First-line ceritinib vs platinum-based chemotherapy in advanced ALK-rearranged NSCLC |
| [28520527](https://pubmed.ncbi.nlm.nih.gov/28520527/) | 2017 | Phase 2 | J Clin Oncol | Ceritinib 750 mg daily in 32 patients with ROS1-rearranged NSCLC |
| [37478263](https://pubmed.ncbi.nlm.nih.gov/37478263/) | 2023 | Cohort | Medicine | Retrospective study of ceritinib in crizotinib-resistant ROS1-rearranged NSCLC |
| [32074131](https://pubmed.ncbi.nlm.nih.gov/32074131/) | 2020 | Systematic review/NMA | PLoS One | Relative effects of individual ALK inhibitors in NSCLC |
| [34702773](https://pubmed.ncbi.nlm.nih.gov/34702773/) | 2022 | Phase 0 trial | Clin Cancer Res | Tumour pharmacokinetics and pharmacodynamics of ceritinib in brain metastases and recurrent glioblastoma |
| [33362184](https://pubmed.ncbi.nlm.nih.gov/33362184/) | 2020 | Case report | Recenti Prog Med | Ceritinib in an adult with advanced neuroblastoma carrying ALK F1174L |
| [29907598](https://pubmed.ncbi.nlm.nih.gov/29907598/) | 2018 | Case report | Cold Spring Harb Mol Case Stud | Clinical response of ALK-I1171T neuroblastoma to ceritinib |
| [32671808](https://pubmed.ncbi.nlm.nih.gov/32671808/) | 2020 | Retrospective analysis | Targeted Oncology | Ceritinib-induced organizing pneumonia, which can be confused with disease progression |
| [35435628](https://pubmed.ncbi.nlm.nih.gov/35435628/) | 2022 | Systematic review/meta-analysis | Investigational New Drugs | Toxicity profile of ALK tyrosine kinase inhibitors in NSCLC |
| [29413968](https://pubmed.ncbi.nlm.nih.gov/29413968/) | 2018 | Review/Commentary | Eur J Cancer | QT prolongation with TKIs including ceritinib; ECG screening advised |

---

<!-- review:begin in-lt-20261225-ceritinib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ceritinib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01828099](https://clinicaltrials.gov/study/NCT01828099) | LDK378 Versus Chemotherapy in Previously Untreated Patients With ALK Rearranged Non-small Cell Lung Cancer | Phase 3 | Completed | 376 | Novartis Investigative Site | 2013-07-09 – 2024-01-07 |
| [NCT02299505](https://clinicaltrials.gov/study/NCT02299505) | Pharmacokinetic and Safety Study of Lower Doses of Ceritinib Taken With a Low-fat Meal Versus 750 mg of Ceritinib in the Fasted State in Adult Patient… | Phase 1 | Completed | 306 | Novartis Investigative Site | 2015-04-09 – 2020-03-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ceritinib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 200719 | Spexib Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-ceritinib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ceritinib the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 1 |
| Strength (first ingredient only, as recorded) | Ceritinib (150mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ceritinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (ALK/ROS1 tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; literature highlights liver function (hepatotoxicity signal in pharmacovigilance data), ECG/QT interval, and pulmonary symptoms (organizing pneumonia) |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: The interaction query returned 629 recorded interactions. Most of those shown are Moderate, and two are Major:
  - **Major**: triamcinolone, budesonide
  - **Moderate (examples)**: acid-reducing agents (famotidine, ranitidine, omeprazole, rabeprazole), other corticosteroids (dexamethasone, hydrocortisone, betamethasone), antidiabetic agents (metformin, pioglitazone, alogliptin, canagliflozin, acarbose, albiglutide), aprepitant, loperamide, and bisacodyl
- **Literature-derived safety signals** (not label text): QT prolongation, hepatotoxicity, organizing pneumonia, and a reported hypersensitivity reaction with infiltrative lung disease.

For warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction has a very high model score but no trials, no literature, and no mechanistic link to ALK/ROS1/IGF-1R inhibition. It is purely computational (L5). None of the ten predicted indications has direct supporting evidence. Lung germ cell tumour is the only one flagged as a research question, and any relevance would depend on demonstrating an ALK alteration in the tumour.

**To proceed, the following is needed:**
- Package insert warnings and contraindications (a blocking gap for safety screening), obtained from the India registration documents
- Mechanism of action data for ceritinib from DrugBank
- A biological hypothesis linking ceritinib targets to gingival fibromatosis, for example expression of ALK, ROS1 or IGF-1R in affected tissue
- Preclinical or case-level evidence before any clinical consideration
- For lung germ cell tumour, molecular testing for ALK alterations to see whether any cases are actionable

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zykadia (ceritinib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fff5d805-4ffd-4e8e-8e63-6f129697563e) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

