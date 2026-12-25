---
layout: default
title: Pemetrexed
parent: Model Prediction Only (L5)
nav_order: 655
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Pemetrexed"
predicted_indications: ["pleural adenomatoid tumor", "pericardium cancer", "iminoglycinuria"]
description: "Pemetrexed: predicted new indication Pleural adenomatoid tumor (evidence level L5). In India: at least 20 listed products"
---

# Pemetrexed
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Pemetrexed: Pleural adenomatoid tumor
{: .text-alpha }

## One-Sentence Summary

Pemetrexed is an antifolate chemotherapy drug originally used to treat non-small cell lung cancer and malignant pleural mesothelioma.
This direction currently has **7 clinical trials** and **20 publications** behind it. They are mostly Phase 2 trials, retrospective series and reviews, with no randomized trial specific to the peritoneal disease.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pleural adenomatoid tumor |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

Pemetrexed is a multi-targeted antifolate. It inhibits thymidylate synthase, dihydrofolate reductase (DHFR) and glycinamide ribonucleotide formyltransferase (GARFT). This blocks purine and pyrimidine synthesis in rapidly dividing tumour cells. This description reflects the established pharmacology of the drug. According to the Mechanism of Action section of the US FDA-approved prescribing information for pemetrexed: "Pemetrexed is a folate analog metabolic inhibitor that disrupts folate-dependent metabolic processes essential for cell replication. In vitro studies show that pemetrexed inhibits thymidylate synthase (TS), dihydrofolate reductase (DHFR), and glycinamide ribonucleotide formyltransferase (GARFT), which are folate-dependent enzymes involved in the de novo biosynthesis of thymidine and purine nucleotides." ([DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0), label version 2026-06-18; accessed 2026-11-19.)

Peritoneal and pleural mesothelioma are the same disease in different locations. They share histology and chemosensitivity, and the mechanism is expected to carry over. Pemetrexed plus platinum is already the standard first-line chemotherapy for pleural mesothelioma. It is also used as systemic therapy for peritoneal disease, mostly by extrapolation. The current NCCN review notes that peritoneal mesothelioma is rare, that disease-specific prospective trials are scarce, and that systemic therapy recommendations are mostly borrowed from pleural trials.

The evidence is therefore consistent but indirect. Peritoneal data come from small Phase 2 studies and retrospective series, and the strongest randomized evidence (pemetrexed plus cisplatin versus cisplatin alone) was generated in pleural disease.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00061477](https://clinicaltrials.gov/study/NCT00061477) | Phase 2 | Completed | 48 | Pemetrexed (ALIMTA) plus gemcitabine as front-line therapy in pleural or peritoneal mesothelioma. Directly tests pemetrexed in the peritoneal population. |
| [NCT05001880](https://clinicaltrials.gov/study/NCT05001880) | Phase 2 | Recruiting | 66 | Randomized trial of carboplatin-pemetrexed-bevacizumab with or without atezolizumab in peritoneal mesothelioma |
| [NCT03875144](https://clinicaltrials.gov/study/NCT03875144) | Phase 2 | Suspended | 66 | Randomized trial of PIPAC plus cisplatin-pemetrexed versus systemic chemotherapy alone as first-line treatment (MESOTIP) |
| [NCT06543069](https://clinicaltrials.gov/study/NCT06543069) | Phase 2 | Recruiting | 28 | Single-arm study of sintilimab and bevacizumab with pemetrexed and cisplatin in unresectable peritoneal mesothelioma |
| [NCT02535312](https://clinicaltrials.gov/study/NCT02535312) | Phase 1/2 | Active, not recruiting | 30 | TRC102 with cisplatin and pemetrexed in advanced solid tumours and mesothelioma. Mainly dose-finding and safety. |
| [NCT00402766](https://clinicaltrials.gov/study/NCT00402766) | Phase 1 | Completed | 19 | Cisplatin, pemetrexed and imatinib in metastatic malignant mesothelioma. Early-phase safety study. |
| [NCT06057935](https://clinicaltrials.gov/study/NCT06057935) | Phase 2 | Recruiting | 64 | Intraperitoneal versus intravenous chemotherapy after cytoreductive surgery and HIPEC (ICARuS II). Pemetrexed is not clearly the studied agent. |

---

## Literature Evidence

No randomized controlled trials specific to peritoneal mesothelioma were found. The list below covers the most relevant reviews and clinical series.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39413826](https://pubmed.ncbi.nlm.nih.gov/39413826/) | 2024 | Review | J Natl Compr Canc Netw | Systemic therapy options for peritoneal mesothelioma. Recommendations are largely extrapolated from pleural trials, and first-line options include chemotherapy with pemetrexed and platinum. |
| [31287877](https://pubmed.ncbi.nlm.nih.gov/31287877/) | 2019 | Clinical series | Jpn J Clin Oncol | Efficacy and safety of pemetrexed plus cisplatin as first-line chemotherapy in advanced peritoneal mesothelioma |
| [28594258](https://pubmed.ncbi.nlm.nih.gov/28594258/) | 2017 | Retrospective study | Expert Rev Anticancer Ther | Retrospective evaluation of first-line pemetrexed-cisplatin in peritoneal mesothelioma |
| [21528659](https://pubmed.ncbi.nlm.nih.gov/21528659/) | 2011 | Single-institution study | Tumori | Efficacy and safety of pemetrexed-cisplatin in chemo-naïve peritoneal mesothelioma patients |
| [41133016](https://pubmed.ncbi.nlm.nih.gov/41133016/) | 2025 | Comparative study | Clin Med Insights Oncol | First-line pemetrexed-platinum versus gemcitabine-platinum regimens in peritoneal mesothelioma |
| [38806763](https://pubmed.ncbi.nlm.nih.gov/38806763/) | 2024 | Multi-centre study | Ann Surg Oncol | Treatment strategies and outcomes in peritoneal mesothelioma |
| [36765620](https://pubmed.ncbi.nlm.nih.gov/36765620/) | 2023 | Review | Cancers | Diagnostic and therapeutic pathway. 5-year survival is about 20%, and cytoreductive surgery plus HIPEC gives the best outcomes in selected patients. |
| [35407498](https://pubmed.ncbi.nlm.nih.gov/35407498/) | 2022 | Review | J Clin Med | Treatment of peritoneal mesothelioma. Surgical cytoreduction plus HIPEC is the preferred initial treatment in selected patients. |
| [30450291](https://pubmed.ncbi.nlm.nih.gov/30450291/) | 2018 | Review | Transl Lung Cancer Res | Review of the disease: rare, poor prognosis, weaker asbestos link than pleural disease |
| [26941986](https://pubmed.ncbi.nlm.nih.gov/26941986/) | 2016 | Review | J Gastrointest Oncol | Diagnosis and management of peritoneal mesothelioma |

---

<!-- review:begin in-lt-20261225-pemetrexed-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pemetrexed is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00087711](https://clinicaltrials.gov/study/NCT00087711) | A Randomized Phase 3 Trial of Pemetrexed and Cisplatin Versus Gemcitabine and Cisplatin in Patients With Locally Advanced or Metastatic Non Small Cell… | Phase 3 | Completed | 1713 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Monday-Friday from 9:00 AM to 5:00 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2004-07 – 2008-03 |
| [NCT05687266](https://clinicaltrials.gov/study/NCT05687266) | Phase III, Open-label, First-line Study of Dato-DXd in Combination With Durvalumab and Carboplatin for Advanced NSCLC Without Actionable Genomic Alter… | Phase 3 | Active Not Recruiting | 1350 | Research Site | 2022-12-29 – 2027-11-01 |
| [NCT06119581](https://clinicaltrials.gov/study/NCT06119581) | A Study of First-Line Olomorasib (LY3537982) and Pembrolizumab With or Without Chemotherapy in Patients With Advanced KRAS G12C-Mutant Non-small Cell… | Phase 3 | Recruiting | 1264 | Hemato Oncology Clinic · KLES Dr. Prabhakar Kore Hospital & M.R.C · SRV Hospitals and 15 more | 2023-12-21 – 2031-01 |
| [NCT06627647](https://clinicaltrials.gov/study/NCT06627647) | A Global Phase III Study of Rilvegostomig or Pembrolizumab Plus Chemotherapy for First-Line Treatment of Locally Advanced or Metastatic Non-Squamous N… | Phase 3 | Recruiting | 1160 | Research Site | 2024-11-27 – 2030-11-18 |
| [NCT06561386](https://clinicaltrials.gov/study/NCT06561386) | A Study to Compare the Efficacy of Nivolumab and Relatlimab Plus Chemotherapy vs Pembrolizumab Plus Chemotherapy for Stage IV/Recurrent Non-squamous N… | Phase 3 | Recruiting | 1000 | Local Institution - 0474 · Manipal Hospitals · Regional Cancer Centre - Thiruvananthapuram and 10 more | 2024-10-07 – 2032-08-04 |
| [NCT02542293](https://clinicaltrials.gov/study/NCT02542293) | Study of Durvalumab With Tremelimumab Versus SoC as 1st Line Therapy in Metastatic Non Small-Cell Lung Cancer (NSCLC) (NEPTUNE) | Phase 3 | Active Not Recruiting | 953 | Research Site | 2015-11-03 – 2026-12-31 |
| [NCT00789373](https://clinicaltrials.gov/study/NCT00789373) | A Study of Induction and Maintenance Treatment of Advanced Non-squamous Non-Small Cell Lung Cancer | Phase 3 | Completed | 939 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-11 – 2017-11 |
| [NCT00363415](https://clinicaltrials.gov/study/NCT00363415) | Study of Pemetrexed and Carboplatin Compared With Etoposide Carboplatin to Treat Extensive-Stage Small Cell Lung Cancer | Phase 3 | Completed | 908 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2006-08 – 2008-06 |
| [NCT05984277](https://clinicaltrials.gov/study/NCT05984277) | A Global Study of Volrustomig (MEDI5752) Plus Chemotherapy Versus Pembrolizumab Plus Chemotherapy for Participants With Metastatic Non-small Cell Lung… | Phase 3 | Active Not Recruiting | 895 | Research Site | 2023-10-24 – 2027-11-12 |
| [NCT07680790](https://clinicaltrials.gov/study/NCT07680790) | Study of Izalontamab Brengitecan (BMS-986507) in Combination With Osimertinib Versus Osimertinib Monotherapy or Osimertinib in Combination With Platin… | Phase 3 | Recruiting | 850 | Local Institution - 0225 · Local Institution - 0444 · Local Institution - 0337 and 4 more | 2026-09-08 – 2031-12-30 |
| [NCT03800134](https://clinicaltrials.gov/study/NCT03800134) | A Study of Neoadjuvant/Adjuvant Durvalumab for the Treatment of Patients With Resectable Non-small Cell Lung Cancer | Phase 3 | Active Not Recruiting | 825 | Research Site | 2018-12-06 – 2028-09-11 |
| [NCT00415194](https://clinicaltrials.gov/study/NCT00415194) | A Study for Patients With Head and Neck Cancer | Phase 3 | Completed | 795 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2006-12 – 2010-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 35 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-pemetrexed-1 -->

## India Market Information

The recorded pemetrexed products are injectables. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-pemetrexed-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Pemetrexed has 20 valid single-ingredient injectable registrations in India and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-pemetrexed-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 4159 | Alimta 500mg Injection | Vial of 1 Injection | Valid |
| 19993 | Antifol 100mg Injection | Vial of 10 ml Injection | Valid |
| 81669 | Es Peme 500 Injection | Vial of 1 Injection | Valid |
| 103392 | Giopem 100mg Injection | Vial of 1 Powder for Injection | Valid |
| 118127 | Kabipem 500mg Injection | Vial of 1 Injection | Valid |
| 119392 | Kabipem 100mg Injection | Vial of 1 Injection | Valid |
| 148822 | Medipem 100mg Injection | Vial of 1 Injection | Valid |
| 175406 | Pemnat 500mg Injection | Vial of 1 Injection | Valid |
| 176971 | Pemgem 500mg Injection | Vial of 1 Injection | Valid |
| 179961 | Pexitaz 500mg Injection | Vial of 1 Injection | Valid |
| 180261 | Pemgem 100mg Injection | Vial of 1 Injection | Valid |
| 180606 | Pamiglan 500mg Injection | Bottle of 50 ml Injection | Valid |
| 181162 | Pemzonex 500mg Injection | Vial of 1 Injection | Valid |
| 181559 | Pemcure 100mg Injection | Vial of 1 Injection | Valid |
| 182051 | Pexate 100mg Injection | Vial of 1 Powder for Injection | Valid |
| 182262 | Pempro 100mg Injection | Vial of 1 Injection | Valid |
| 182420 | Pemotide 100mg Injection | Vial of 1 Injection | Valid |
| 191771 | Relitrexed 500mg Injection | Vial of 1 Powder for Injection | Valid |
| 213700 | Symyx 500mg Injection | Vial of 1 Injection | Valid |
| 227660 | Temeran 500mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-pemetrexed-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pemetrexed the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 15 |
| Pack and dosage form | vial of 1 Powder for Injection | 3 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Pack and dosage form | bottle of 50 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Pemetrexed (500mg) | 11 |
| Strength (first ingredient only, as recorded) | Pemetrexed (100mg) | 9 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pemetrexed-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (antifolate, antimetabolite class) |
| Myelosuppression Risk | High. Neutropenia, thrombocytopenia, anaemia and agranulocytosis are all recorded as concerns for this drug. |
| Emetogenicity Classification | Medium (general category-based estimate; confirm against the package insert) |
| Monitoring Items | CBC with differential, renal function (creatinine clearance), liver function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

Please refer to the package insert warnings and precautions for dosing rules, including vitamin supplementation and renal dose considerations.

---

## Safety Considerations

- **Conditions of concern:** Pemetrexed is flagged as problematic in kidney disease and impaired renal function, and in blood-count disorders: thrombocytopenia, neutropenia, agranulocytosis, anaemia and macrocytic anaemia. These come from drug-disease relationship data, not from package insert text.
- **Drug interactions:** 367 interactions were identified. All of those listed below are rated Moderate:
  - Acid suppressants: famotidine, ranitidine, cimetidine.
  - Metformin and aspirin.
  - Aminosalicylates: mesalazine, balsalazide, olsalazine.
  - Amphotericin B, including its lipid and liposomal forms.
  - Antibiotics: vancomycin, kanamycin, neomycin, polymyxin B, levofloxacin, amoxicillin.
  - Sapropterin.

  A full interaction review is advised before use, especially for drugs that are cleared by the kidney or are nephrotoxic.

For label warnings and contraindications, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Pemetrexed plus platinum is already an accepted systemic option in peritoneal mesothelioma. It is supported by a completed Phase 2 trial, several retrospective series, and several ongoing randomized and single-arm Phase 2 trials. It is also marketed widely in India. However, there are no completed randomized trials specific to the peritoneal disease, so the evidence rests mostly on extrapolation from pleural mesothelioma. The drug's high myelosuppression and renal risks require tight controls.

**To proceed, the following is needed:**
- Review of the India package insert for warnings, contraindications and approved indications, which were not available for this report
- Detailed mechanism-of-action data from a drug database
- Results of the ongoing randomized Phase 2 trials in peritoneal mesothelioma (NCT05001880, NCT03875144)
- A safety monitoring plan covering blood counts, renal function, vitamin supplementation and interaction screening
- Clarification of how systemic chemotherapy fits alongside cytoreductive surgery with HIPEC and immunotherapy options

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the data compiled for this report, so this description reflects the established pharmacology of the drug" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Pemfexy (pemetrexed) prescribing information, Acacia Pharma, Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=caef07ce-066b-4c48-98dc-974b05ebbbe0) |
| 2026-12-01 | "Pemetrexed has 20 valid single-ingredient injectable registrations in India and none cance" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

