---
layout: default
title: Mitoxantrone
parent: Model Prediction Only (L5)
nav_order: 562
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Mitoxantrone: predicted new indication Upper aerodigestive tract neoplasm (evidence level L5). Approved use: Acute myeloid leukemia and related myeloid leukemias"
monitor_inn: "Mitoxantrone"
predicted_indications: ["upper aerodigestive tract neoplasm", "small cell lung carcinoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "head and neck cancer", "bladder exstrophy-epispadias-cloacal exstrophy complex"]
---

# Mitoxantrone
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

## Mitoxantrone: From Acute Myeloid Leukemia to Upper Aerodigestive Tract Neoplasm
{: .text-alpha }

## One-Sentence Summary

Mitoxantrone is a topoisomerase II-inhibiting anthracenedione chemotherapy, originally used for acute myeloid leukemia.
The TxGNN model's top-ranked prediction is **upper aerodigestive tract neoplasm**, but it has **no registered clinical trials** and only indirect literature support.
A closely related prediction, **head and neck cancer** (rank 7), has the strongest evidence of the eight predictions: **6 mapped trials** and a published 2025 phase Ib study of liposomal mitoxantrone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acute myeloid leukemia and related myeloid leukemias (the product licenses list no indication text) |
| Predicted New Indication | Upper aerodigestive tract neoplasm |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 (preclinical, mechanistic and older phase II literature only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

Note: Other predictions are far better supported. Head and neck cancer is rated L1 in the underlying data, but that rating is provisional (see below). Blast-crisis chronic myeloid leukemia is rated L3. The remaining predictions (small cell lung carcinoma, primary pulmonary lymphoma, fetal adenocarcinoma of the lung, pulmonary blastoma, bladder exstrophy complex) are L4–L5 and rated Hold.

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mitoxantrone: "Mitoxantrone, a DNA-reactive agent that intercalates into deoxyribonucleic acid (DNA) through hydrogen bonding, causes crosslinks and strand breaks. Mitoxantrone also interferes with ribonucleic acid (RNA) and is a potent inhibitor of topoisomerase II, an enzyme responsible for uncoiling and repairing damaged DNA." ([DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae), label version 2026-09-01; accessed 2026-11-19.) Based on the literature, mitoxantrone is an anthraquinone antineoplastic agent with a mechanism similar to the anthracyclines. It acts as a topoisomerase II inhibitor and DNA intercalator, and it is used in acute leukemias.

Upper aerodigestive tract tumors (head, neck, nasopharynx, salivary gland) are chemosensitive solid tumors, so a cytotoxic DNA-damaging agent is mechanistically plausible. Older phase II studies in head and neck cancer (including nasopharyngeal carcinoma, adenoid cystic carcinoma, and salivary gland malignancy with cisplatin) reported limited single-agent activity. A high TxGNN score alone does not substitute for clinical evidence, and no registered trials are mapped to this broad category. Its evidence overlaps with the head and neck cancer entry below.

## Clinical Trial Evidence

No clinical trials are registered for the top-ranked prediction. The trials below are mapped to the closely related **head and neck cancer** prediction.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04902027](https://clinicaltrials.gov/study/NCT04902027) | Phase 1 | Completed | 45 | Single-arm phase Ib of liposomal mitoxantrone in recurrent/metastatic head and neck cancer |
| [NCT05717764](https://clinicaltrials.gov/study/NCT05717764) | Phase 3 | Not yet recruiting | 500 | Liposomal mitoxantrone + capecitabine vs capecitabine alone in platinum-refractory recurrent/metastatic nasopharyngeal carcinoma |
| [NCT06472713](https://clinicaltrials.gov/study/NCT06472713) | Phase 2 | Recruiting | 32 | Single-arm study of liposomal mitoxantrone + PD-1 blockade in previously treated nasopharyngeal carcinoma |
| [NCT06892431](https://clinicaltrials.gov/study/NCT06892431) | Phase 2 | Not yet recruiting | 150 | JMT101 + liposomal mitoxantrone in nasopharyngeal cancer after at least two prior lines (combination, so mitoxantrone's contribution is confounded) |
| [NCT07070479](https://clinicaltrials.gov/study/NCT07070479) | Phase 2 | Recruiting | 208 | Bayesian adaptive trial in PD-1-resistant nasopharyngeal carcinoma; one arm uses liposomal mitoxantrone plus anti-PD-1 |
| [NCT07354698](https://clinicaltrials.gov/study/NCT07354698) | Phase 4 | Not yet recruiting | 114 | Mitoxantrone for lymph node tracing in thyroid surgery (not an antitumor use) |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39952083](https://pubmed.ncbi.nlm.nih.gov/39952083/) | 2025 | Phase 1b clinical study | Oral Oncology | Liposomal mitoxantrone in recurrent/metastatic head and neck squamous cell carcinoma (head and neck cancer prediction) |
| [8418245](https://pubmed.ncbi.nlm.nih.gov/8418245/) | 1993 | Phase II (multicenter) | J Clin Oncol | Mitoxantrone in advanced nasopharyngeal carcinoma in Southeast Asia |
| [12045460](https://pubmed.ncbi.nlm.nih.gov/12045460/) | 2002 | Phase II | Anti-Cancer Drugs | Mitoxantrone + cisplatin in recurrent/metastatic salivary gland malignancies (14 patients) |
| [8922205](https://pubmed.ncbi.nlm.nih.gov/8922205/) | 1996 | Phase II | Ann Oncol | EORTC study of mitoxantrone in adenoid cystic carcinoma of the head and neck |
| [11290867](https://pubmed.ncbi.nlm.nih.gov/11290867/) | 2001 | Phase II | Anti-Cancer Drugs | Ifosfamide + mitoxantrone in recurrent/metastatic head and neck squamous cell carcinoma |
| [1650529](https://pubmed.ncbi.nlm.nih.gov/1650529/) | 1991 | Phase II | Am J Clin Oncol | Mitoxantrone in head and neck carcinoma (19 patients) |
| [6511243](https://pubmed.ncbi.nlm.nih.gov/6511243/) | 1984 | Phase II | Invest New Drugs | Southwest Oncology Group study: no significant antitumor activity in advanced head and neck squamous cell carcinoma |
| [1735075](https://pubmed.ncbi.nlm.nih.gov/1735075/) | 1992 | PK/PD study | Cancer | Pharmacokinetics in 15 patients with advanced nasopharyngeal carcinoma |
| [3512224](https://pubmed.ncbi.nlm.nih.gov/3512224/) | 1986 | Review | Drug Intell Clin Pharm | Mitoxantrone has significant activity in breast cancer, acute leukemias and non-Hodgkin lymphoma, with some activity in head and neck cancer |
| [36070368](https://pubmed.ncbi.nlm.nih.gov/36070368/) | 2022 | Preclinical | Sci Transl Med | Pharmacogenomic screen in head and neck squamous cell carcinoma patient-derived cells |

<!-- review:begin in-lt-20261225-mitoxantrone-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Mitoxantrone is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00417079](https://clinicaltrials.gov/study/NCT00417079) | XRP6258 Plus Prednisone Compared to Mitoxantrone Plus Prednisone in Hormone Refractory Metastatic Prostate Cancer | Phase 3 | Completed | 755 | sanofi-aventis India | 2007-01 – 2009-09 |
| [NCT00562965](https://clinicaltrials.gov/study/NCT00562965) | Study Comparing Inotuzumab Ozogamicin In Combination With Rituximab Versus Defined Investigator's Choice In Follicular Non-Hodgkin's Lymphoma (NHL) | Phase 3 | Terminated | 29 | Jehangir Clinical Development Centre · MMF Joshi Hospital and Ratna Memorial Hospital · B. P. Poddar Hospital and Medical Research Ltd. | 2007-11 – 2011-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-mitoxantrone-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 144939 | Mitozan 2mg Injection | Vial of 10 ml Injection | Valid |
| 152457 | Nitrol 20mg Injection | Vial of 10 ml Injection | Valid |
| 155772 | Netalem 2mg Injection | Vial of 10 ml Injection | Valid |
| 210594 | Scleroxil 2mg Injection | Vial of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, mitoxantrone is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-mitoxantrone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four registrations are valid single-ingredient injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-mitoxantrone-1 -->

<!-- review:begin in-lf-20261225-mitoxantrone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mitoxantrone the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 10 ml Injection | 4 |
| Strength (first ingredient only, as recorded) | Mitoxantrone (2mg) | 2 |
| Strength (first ingredient only, as recorded) | Mitoxantrone (2mg/ml) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mitoxantrone-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (anthracenedione, topoisomerase II inhibitor) |
| Myelosuppression Risk | High. Leukopenia is the dose-limiting toxicity in the head and neck trials; the knowledge-graph contraindications include neutropenia, agranulocytosis, thrombocytopenia, leukopenia and anemia |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential, liver function, cardiac function (cardiotoxicity is reported in the literature) |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Key Warnings and Contraindications**: Label-based data are not available. The knowledge graph links mitoxantrone to the following conditions as contraindications: liver failure, liver disease, gallbladder disease, heart failure, epilepsy, thrombocytopenia, neutropenia, agranulocytosis, leukopenia, anemia, macrocytic anemia, infectious disease, fungal infectious disease and dermatophytosis. These are not taken from label text and must be confirmed against the package insert.
- **Drug Interactions**: 355 interactions were identified. Major: dolasetron. Moderate: clarithromycin, eliglustat, rolapitant. Minor: levofloxacin. Many others are of unknown severity (for example metformin, lansoprazole, amphotericin B, morphine, omeprazole).

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction has no registered trials and only older, mostly negative or modest phase II literature, so evidence stays at L4 despite a 0.9978 model score. The related head and neck cancer entry is rated L1 in the data, but that rests on a phase III trial that is not yet recruiting and has no results. L2 is the more defensible level, and the liposomal formulation is not the same product as the conventional injections registered in India.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian products (currently a blocking gap)
- Mechanism of action data from DrugBank
- Results from the liposomal mitoxantrone nasopharyngeal and head and neck trials, particularly the phase III NCT05717764
- Defined sub-indications (for example nasopharyngeal carcinoma) in place of the broad "upper aerodigestive tract neoplasm" category, with a review of overlap with the head and neck cancer entry
- A decision on whether conventional mitoxantrone injection or a liposomal formulation is the relevant product
- A hematologic and cardiac safety monitoring plan

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: mitoxantrone prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1634528a-30c5-4309-acc8-4c0293ae14ae) |
| 2026-12-01 | "All four registrations are valid single-ingredient injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

