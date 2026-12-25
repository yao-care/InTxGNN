---
layout: default
title: Cetuximab
parent: Model Prediction Only (L5)
nav_order: 168
evidence_level: L5
indication_count: 10
monitor_inn: "Cetuximab"
predicted_indications: ["ductal or ductular proliferation", "non-seminomatous lesion", "chondroid hamartoma", "bronchial adenomas/carcinoids childhood", "tumor of testis and paratestis", "odontogenic cyst", "thyroglossal duct cyst", "epiglottis neoplasm", "cystic neoplasm", "pre-malignant neoplasm"]
last_modified_at: 2026-11-24
description: "Cetuximab: predicted new indication Ductal or ductular proliferation (evidence level L5). Approved use: Colorectal cancer and squamous cell carcinoma, including head and neck"
---

# Cetuximab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Cetuximab: From Colorectal Cancer and Head and Neck Squamous Cell Carcinoma to Ductal or Ductular Proliferation
{: .text-alpha }

## One-Sentence Summary

Cetuximab is an anti-EGFR antibody used for EGFR-expressing metastatic colorectal cancer and squamous cell cancers of the head and neck. The TxGNN model predicts it may be effective for **ductal or ductular proliferation**, a non-specific histological term. **No clinical trials** and **20 publications** were retrieved, but none studies this condition directly: they concern pancreatic ductal adenocarcinoma (PDAC) and related topics.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Colorectal cancer and squamous cell carcinoma, including head and neck (relations recorded in the knowledge graph; the licence records contain no indication text) |
| Predicted New Indication | Ductal or ductular proliferation |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Cetuximab is a monoclonal antibody that targets the epidermal growth factor receptor (EGFR). It is used for EGFR-expressing metastatic colorectal cancer after other chemotherapy has failed. It is also used for squamous cell head and neck cancers, in combination with radiotherapy. This description comes from its pharmacology record. According to the Mechanism of Action section of the US FDA-approved prescribing information for cetuximab: "The epidermal growth factor receptor (EGFR, HER1, c-ErbB-1) is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases including EGFR, HER2, HER3, and HER4. The EGFR is constitutively expressed in many normal epithelial tissues, including the skin and hair follicle. […] Cetuximab binds specifically to the EGFR on both normal and tumor cells, and competitively inhibits the binding of epidermal growth factor (EGF) and other ligands, such as transforming growth factor-alpha." ([DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9), label version 2026-04-16; accessed 2026-11-19.)

The predicted term "ductal or ductular proliferation" is a general histological label. It is not equivalent to pancreatic ductal adenocarcinoma (PDAC). The retrieved literature mostly concerns PDAC, where EGFR is commonly overexpressed and signals through KRAS. That is a loose biological link at best.

Several points weaken the case:
- KRAS mutation, found in most PDAC, is a known negative predictor of benefit from anti-EGFR antibodies.
- Preclinical work describes cetuximab resistance in PDAC cells, for example through integrin β1–Src–Akt bypass signalling.
- Several papers address KRAS inhibitors, other ERBB inhibitors, or imaging and photoimmunotherapy rather than cetuximab treatment itself.

The prediction is therefore a model-generated hypothesis with no direct supporting study.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

None of these publications studies "ductal or ductular proliferation" itself. They address pancreatic ductal adenocarcinoma or related topics.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35300246](https://pubmed.ncbi.nlm.nih.gov/35300246/) | 2022 | Randomized phase II trial | Clin Transl Radiat Oncol | Long-term results of cetuximab, gemcitabine and radiotherapy in locally advanced pancreatic cancer (PARC trial) |
| [21552097](https://pubmed.ncbi.nlm.nih.gov/21552097/) | 2012 | Phase II study | Am J Clin Oncol | Gemcitabine, oxaliplatin and cetuximab in locally advanced or metastatic pancreatic cancer |
| [22571859](https://pubmed.ncbi.nlm.nih.gov/22571859/) | 2012 | Clinical study | Ann Oncol | Neoadjuvant cetuximab, twice-weekly gemcitabine and IMRT in localized or locally advanced pancreatic adenocarcinoma |
| [26862857](https://pubmed.ncbi.nlm.nih.gov/26862857/) | 2016 | Exploratory trial analysis | Oncotarget | miR-21 expression and outcome in locally advanced pancreatic cancer in the PERU trial (chemoradiotherapy with or without cetuximab) |
| [23992319](https://pubmed.ncbi.nlm.nih.gov/23992319/) | 2014 | Review | Curr Med Chem | Targeted therapies in pancreatic carcinoma, including monoclonal antibodies |
| [32699558](https://pubmed.ncbi.nlm.nih.gov/32699558/) | 2020 | Review | Ther Adv Med Oncol | Precision medicine in metastatic PDAC |
| [27797376](https://pubmed.ncbi.nlm.nih.gov/27797376/) | 2017 | Preclinical | Oncogene | Cetuximab resistance in PDAC cells via integrin β1–Src–Akt bypass signalling; co-targeting EGFR and neuropilin-1 overcomes it |
| [30921351](https://pubmed.ncbi.nlm.nih.gov/30921351/) | 2019 | Preclinical | PLoS One | Mesothelin and TGF-α predict PDAC cell sensitivity to EGFR inhibitors, including cetuximab |
| [37844759](https://pubmed.ncbi.nlm.nih.gov/37844759/) | 2024 | Modelling study | J Pharm Sci | PK/PD modelling of cetuximab distribution in pancreatic tumor models with smoothened inhibitor priming |
| [36383067](https://pubmed.ncbi.nlm.nih.gov/36383067/) | 2022 | Review | Mol Oncol | Noncovalent KRASG12D inhibitor in pancreatic and colorectal cancer (not cetuximab-specific) |

---

<!-- review:begin in-lt-20261225-cetuximab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Cetuximab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01001377](https://clinicaltrials.gov/study/NCT01001377) | ASPECCT: A Study of Panitumumab Efficacy and Safety Compared to Cetuximab in Patients With KRAS Wild-Type Metastatic Colorectal Cancer | Phase 3 | Completed | 1010 | Research Site | 2010-02-02 – 2017-03-07 |
| [NCT06662786](https://clinicaltrials.gov/study/NCT06662786) | A Study of Amivantamab and mFOLFOX6 or FOLFIRI Versus Cetuximab and mFOLFOX6 or FOLFIRI as First-line Treatment in Participants With KRAS/NRAS and BRA… | Phase 3 | Recruiting | 1000 | Rajiv Gandhi Cancer Institute and Research Centre · B P Poddar Hospital and Medical research Limited · Tata Memorial Hospital and 2 more | 2024-10-18 – 2032-01-20 |
| [NCT04607421](https://clinicaltrials.gov/study/NCT04607421) | A Study of Encorafenib Plus Cetuximab With or Without Chemotherapy in People With Previously Untreated Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 841 | Tata Memorial Hospital · Deenanath Mangeshkar Hospital & Research Centre · Sahyadri Speciality Hospital and 3 more | 2020-12-21 – 2027-07-29 |
| [NCT02551159](https://clinicaltrials.gov/study/NCT02551159) | Phase III Open Label Study of MEDI 4736 With/Without Tremelimumab Versus Standard of Care (SOC) in Recurrent/Metastatic Head and Neck Cancer | Phase 3 | Completed | 823 | Research Site | 2015-10-15 – 2021-05-21 |
| [NCT06750094](https://clinicaltrials.gov/study/NCT06750094) | A Study of Amivantamab and FOLFIRI Versus Cetuximab/Bevacizumab and FOLFIRI in Participants With KRAS/NRAS and BRAF Wild-type Colorectal Cancer Who Ha… | Phase 3 | Recruiting | 700 | Rajiv Gandhi Cancer Institute and Research Centre · Asian Institute Of Gastroenterology · B P Poddar Hospital and Medical research Limited and 5 more | 2024-12-12 – 2029-04-13 |
| [NCT04892173](https://clinicaltrials.gov/study/NCT04892173) | JNJ-90301900 (NBTXR3) Activated by Radiotherapy With or Without Cetuximab in LA-HNSCC | Phase 3 | Recruiting | 500 | M S Ramaiah Memorial Hospital · Apollo Speciality Hospital, Chennai · Meenakshi Mission Hospital and Research Center and 5 more | 2021-12-10 – 2028-06-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 6 trials found, 6 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-cetuximab-1 -->

## India Market Information

In the Indian Medicine Dataset, cetuximab is recorded as Erbitux products for infusion. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261201s-cetuximab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three records are single-ingredient products from Merck Ltd, currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-cetuximab-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 73420 | Erbitux 500mg Infusion | Bottle of 50 ml Infusion | Valid |
| 73829 | Erbitux 100mg Infusion | Bottle of 50 ml Infusion | Valid |
| 74511 | Erbitux 5mg/ml Solution for Infusion | Bottle of 20 ml Solution for Infusion | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-cetuximab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cetuximab the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 50 ml Infusion | 2 |
| Pack and dosage form | bottle of 20 ml Solution for Infusion | 1 |
| Strength (first ingredient only, as recorded) | Cetuximab (500mg) | 1 |
| Strength (first ingredient only, as recorded) | Cetuximab (100mg) | 1 |
| Strength (first ingredient only, as recorded) | Cetuximab (5mg/ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cetuximab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-EGFR monoclonal antibody), not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 20 interaction records were found.
  - **Major**: aminolevulinic acid and thalidomide.
  - **Moderate**:
    - Proton pump inhibitors (omeprazole, esomeprazole, lansoprazole, dexlansoprazole, pantoprazole, rabeprazole).
    - Chemotherapy agents (capecitabine, fluorouracil, carboplatin, cisplatin, oxaliplatin).
    - Others (idelalisib, omacetaxine mepesuccinate, methoxsalen, verteporfin, topical aminolevulinic acid, topical methyl aminolevulinate).

For warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- The prediction has a very high model score but no direct clinical or preclinical study of the predicted condition.
- The term is non-specific, and the nearest related disease (PDAC) carries KRAS-mediated resistance to anti-EGFR antibodies.

**To proceed, the following is needed:**
- A precise definition of the target condition: benign ductal or ductular proliferation versus a malignant entity such as PDAC.
- Studies that directly address that condition, such as biomarker work (KRAS status, EGFR expression) or early-phase trials.
- The package insert content for warnings, contraindications and approved indications of the Indian Erbitux products.
- Detailed mechanism-of-action data and a safety assessment for any non-oncology or pre-malignant use.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the compiled data, so this description comes from its pharmacology record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Erbitux (cetuximab) prescribing information, ImClone LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bc6397e-4bd8-4d37-a007-a327e4da34d9) |
| 2026-12-01 | "All three records are single-ingredient products from Merck Ltd, currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 6 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

