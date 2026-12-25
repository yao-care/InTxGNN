---
layout: default
title: Pembrolizumab
parent: Model Prediction Only (L5)
nav_order: 654
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Pembrolizumab: predicted new indication Fibromatosis, gingival (evidence level L5). Approved use: Non-small cell lung carcinoma, lung cancer, metastatic melanoma"
monitor_inn: "Pembrolizumab"
predicted_indications: ["fibromatosis, gingival", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "fibroma of lung", "lung benign neoplasm", "ovarioleukodystrophy", "pulmonary sulcus neoplasm", "lung germ cell tumor", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome"]
---

# Pembrolizumab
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

## Pembrolizumab: From Non-Small Cell Lung Cancer and Metastatic Melanoma to Fibromatosis, Gingival
{: .text-alpha }

## One-Sentence Summary

Pembrolizumab is a PD-1 immune checkpoint inhibitor, originally used to treat non-small cell lung carcinoma, lung cancer and metastatic melanoma.
The TxGNN model predicts it may be effective for **gingival fibromatosis**, but **no clinical trials and no publications** were found for this indication, so the prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Non-small cell lung carcinoma, lung cancer, metastatic melanoma (the India licence record has no approved-indication text) |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9940 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pembrolizumab: "Binding of the PD-1 ligands, PD-L1 and PD-L2, to the PD-1 receptor found on T cells, inhibits T cell proliferation and cytokine production. Upregulation of PD-1 ligands occurs in some tumors and signaling through this pathway can contribute to inhibition of active T-cell immune surveillance of tumors. […] Pembrolizumab is a monoclonal antibody that binds to the PD-1 receptor and blocks its interaction with PD-L1 and PD-L2, releasing PD-1 pathway-mediated inhibition of the immune response, including the anti-tumor immune response." ([DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287), label version 2026-10-16; accessed 2026-11-19.) Pembrolizumab is a monoclonal antibody that targets programmed cell death protein 1 (PD-1, encoded by PDCD1). Its efficacy in lung cancer and melanoma is well established, and it has been approved for many other cancers.

Gingival fibromatosis is a benign overgrowth of gum tissue. PD-1 blockade works by reactivating T-cell responses against tumours, and there is no established mechanistic rationale for applying it to a benign fibrous overgrowth. The high TxGNN score (0.994) is a model prediction only. It is not supported by any trial or publication.

The other top-ranked predictions show the same pattern. Most have no evidence, and those with literature (such as lung benign neoplasm) are matched on malignant lung cancer studies that do not apply to the predicted disease. The predictions appear to be driven largely by the original lung cancer indications.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-pembrolizumab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pembrolizumab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03715205](https://clinicaltrials.gov/study/NCT03715205) | Study to Evaluate the Safety of Pembrolizumab in Participants With Unresectable or Metastatic Melanoma or Non-small Cell Lung Cancer in India (MK-3475… | Phase 4 | Completed | 150 | Nizam's Institute of Medical Sciences ( Site 0011) · Artemis Health Institute ( Site 0007) · Tata Memorial Hospital [M] ( Site 0005) and 5 more | 2019-01-31 – 2024-08-21 |
| [NCT07801027](https://clinicaltrials.gov/study/NCT07801027) | A Trial of Pembrolizumab With Chemotherapy or Chemoradiotherapy in Participants From India With Different Types of Cancer (MK-3475-G44/KEYNOTE-G44) | Phase 4 | Recruiting | 150 | Artemis Hospital ( Site 1005) | 2026-12-04 – 2030-01-31 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Tata Memorial Hospital [M] ( Site 1400) · Apollo Hospital ( Site 1404) · Ruby Hall Clinic ( Site 1402) and 2 more | 2025-06-30 – 2034-12-29 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT05665595](https://clinicaltrials.gov/study/NCT05665595) | A Study of Adjuvant Pembrolizumab/Vibostolimab (MK-7684A) Versus Pembrolizumab for Resected High-Risk Melanoma in Participants With High-Risk Stage II… | Phase 3 | Terminated | 1594 | Artemis hospital ( Site 1551) · Tata Memorial Hospital-Medical Oncology ( Site 1550) · All India Institute of Medical Sciences-Medical oncology ( Site 1552) | 2023-01-19 – 2025-09-24 |
| [NCT07222566](https://clinicaltrials.gov/study/NCT07222566) | Symbiotic-Lung-01 : A Study to Learn About the Study Medicine Called PF-08634404 in Combination With Chemotherapy in Adult Participants With Locally A… | Phase 3 | Recruiting | 1410 | Nirmal Hospital Pvt Ltd. · Kailash Cancer Hospital & Research Centre · Artemis hospital and 12 more | 2026-01-06 – 2032-08-26 |
| [NCT05687266](https://clinicaltrials.gov/study/NCT05687266) | Phase III, Open-label, First-line Study of Dato-DXd in Combination With Durvalumab and Carboplatin for Advanced NSCLC Without Actionable Genomic Alter… | Phase 3 | Active Not Recruiting | 1350 | Research Site | 2022-12-29 – 2027-11-01 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Tata Memorial Hospital-Medical Oncology ( Site 2053) · Kokilaben Dhirubhai Ambani Hospital & Medical Research Institute-Centre for cancer ( Site 2056) · All India Institute of Medical Sciences ( Site 2051) and 1 more | 2024-04-14 – 2032-06-11 |
| [NCT04738487](https://clinicaltrials.gov/study/NCT04738487) | Coformulation of Pembrolizumab/Vibostolimab (MK-7684A) Versus Pembrolizumab (MK-3475) Monotherapy for Programmed Cell Death 1 Ligand 1 (PD-L1) Positiv… | Phase 3 | Terminated | 1264 | Artemis hospital ( Site 2401) · Tata Memorial Hospital-Medical Oncology ( Site 2404) · All India Institute of Medical Sciences ( Site 2403) and 1 more | 2021-04-07 – 2026-01-27 |
| [NCT06119581](https://clinicaltrials.gov/study/NCT06119581) | A Study of First-Line Olomorasib (LY3537982) and Pembrolizumab With or Without Chemotherapy in Patients With Advanced KRAS G12C-Mutant Non-small Cell… | Phase 3 | Recruiting | 1264 | Hemato Oncology Clinic · KLES Dr. Prabhakar Kore Hospital & M.R.C · SRV Hospitals and 15 more | 2023-12-21 – 2031-01 |
| [NCT06627647](https://clinicaltrials.gov/study/NCT06627647) | A Global Phase III Study of Rilvegostomig or Pembrolizumab Plus Chemotherapy for First-Line Treatment of Locally Advanced or Metastatic Non-Squamous N… | Phase 3 | Recruiting | 1160 | Research Site | 2024-11-27 – 2030-11-18 |
| [NCT06692738](https://clinicaltrials.gov/study/NCT06692738) | A Global Phase III Study of Rilvegostomig or Pembrolizumab Plus Chemotherapy for First-Line Treatment of Locally Advanced or Metastatic Squamous Non-s… | Phase 3 | Recruiting | 1160 | Research Site | 2024-11-18 – 2030-07-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 39 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-pembrolizumab-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 115727 | Keytruda Injection | Vial of 4 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-pembrolizumab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pembrolizumab the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 4 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Pembrolizumab (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pembrolizumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Immunotherapy (anti-PD-1 monoclonal antibody), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions. Literature on pembrolizumab reports immune-related adverse events, including endocrine, thyroid, neurological and myocarditis events, so routine monitoring of endocrine, liver and thyroid function is generally advisable |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

**Drug Interactions** (13 interactions recorded in the interaction databases):
- **Major**: lenalidomide, pomalidomide, thalidomide
- **Moderate**: corticosteroids, namely hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone, methylprednisolone and deflazacort
- Pharmacology data also confirm that the drug's target is PD-1 (CD279).

Package insert warnings and contraindications for the India product were not available. Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for gingival fibromatosis is supported only by a model score. There are no trials or publications, and there is no plausible mechanism linking PD-1 blockade to a benign gingival overgrowth. Evidence is graded L5.

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence linking PD-1 signalling to gingival fibromatosis
- Mechanism of action (MOA) data from DrugBank
- Package insert warnings and contraindications for the India product, which are currently missing
- A safety assessment of immune-related adverse events in a benign, non-oncology population
- Reconsideration of other candidates in the ranking (for example, lung hilum carcinoma or pulmonary sulcus neoplasm), which are anatomical or histological subsets of already-approved lung cancer indications and may be better-founded than this prediction

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Keytruda (pembrolizumab) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9333c79b-d487-4538-a9f0-71b91a02b287) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

