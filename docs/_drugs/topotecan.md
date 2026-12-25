---
layout: default
title: Topotecan
parent: Model Prediction Only (L5)
nav_order: 850
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Topotecan"
predicted_indications: ["female breast carcinoma", "adult germ cell tumor"]
description: "Topotecan: predicted new indication Female breast carcinoma (evidence level L5). In India: 4 listed products (4 not discontinued)"
---

# Topotecan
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

## Topotecan: Female breast carcinoma
{: .text-alpha }

## One-Sentence Summary

Topotecan is a topoisomerase I inhibitor chemotherapy, originally used to treat ovarian cancer and related ovarian tumour types.
The TxGNN model predicts it may be effective for **female breast carcinoma**,
with **3 clinical trials** (all early-phase or terminated, none with usable efficacy results) and **20 publications** (mostly reviews, preclinical work, and small phase 2 or pilot studies) currently touching on this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Female breast carcinoma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for topotecan: "Topoisomerase I relieves torsional strain in DNA by inducing reversible single-strand breaks. Topotecan binds to the topoisomerase I-DNA complex and prevents re-ligation of these single-strand breaks. The cytotoxicity of topotecan is thought to be due to double-strand DNA damage produced during DNA synthesis, when replication enzymes interact with the ternary complex formed by topotecan, topoisomerase I, and DNA." ([DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579), label version 2023-09-18; accessed 2026-11-19.) Based on known pharmacology, topotecan is a topoisomerase I inhibitor. It causes DNA strand breaks and replication-associated cell death in rapidly dividing tumour cells. Its activity in ovarian cancer is established.

Ovarian and breast cancers are both hormone-related gynaecological-type malignancies, and they share familial links through BRCA-related hereditary syndromes. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Mechanistically, topoisomerase I inhibition is plausible in breast cancer. A 2023 preclinical study (PMID 37987734) suggests that topoisomerase 1 inhibition is synthetically lethal in MYC-driven breast cancer cells through aberrant R-loop accumulation.

There are also cautionary signals. Topotecan is a substrate of the BCRP/ABCG2 efflux transporter, which was first identified in a multidrug-resistant breast cancer cell line and may reduce drug accumulation and cause resistance. A phase 2 study of continuous infusional topotecan in advanced breast cancer also found no evidence of increased efficacy. The very high TxGNN score is a computational prediction and is not clinical evidence.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | Terminated | Not reported | Intensive-dose topotecan, ifosfamide/mesna and etoposide followed by autologous stem cell rescue in metastatic breast cancer; no efficacy data available |
| [NCT02419495](https://clinicaltrials.gov/study/NCT02419495) | Phase 1 | Terminated | 221 | Safety study of selinexor with several standard chemotherapies (topotecan among the options) in advanced cancers; breast-specific topotecan signal cannot be isolated |
| [NCT06840886](https://clinicaltrials.gov/study/NCT06840886) | Phase 1 | Recruiting | 426 | First-in-human study of PHST001 alone or with anticancer therapies in advanced solid tumours; topotecan's role in breast cancer is unclear and no results are available |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9413954](https://pubmed.ncbi.nlm.nih.gov/9413954/) | 1997 | Phase 2 trial | British Journal of Cancer | Continuous infusional topotecan in advanced breast and non-small-cell lung cancer showed no evidence of increased efficacy |
| [11455218](https://pubmed.ncbi.nlm.nih.gov/11455218/) | 2001 | Pilot study | Onkologie | Topotecan as primary chemotherapy for brain metastases in metastatic breast cancer |
| [9425961](https://pubmed.ncbi.nlm.nih.gov/9425961/) | 1997 | Review | Seminars in Oncology | Discusses the potential role of topotecan in advanced breast cancer |
| [37987734](https://pubmed.ncbi.nlm.nih.gov/37987734/) | 2023 | Preclinical | Cancer Research | Topoisomerase 1 inhibition is synthetically lethal in MYC-driven cancer via R-loop accumulation |
| [25236865](https://pubmed.ncbi.nlm.nih.gov/25236865/) | 2015 | Review | The AAPS Journal | BCRP/ABCG2 efflux transporter and its role in topotecan transport and resistance |
| [10930538](https://pubmed.ncbi.nlm.nih.gov/10930538/) | 2000 | Preclinical | Biochemical Pharmacology | BCRP expression in topotecan-resistant human breast carcinoma cells |
| [10472342](https://pubmed.ncbi.nlm.nih.gov/10472342/) | 1999 | Preclinical | Anticancer Research | Xenograft comparison of doxorubicin, cisplatin, irinotecan and topotecan in colon, lung and breast carcinomas |
| [39657238](https://pubmed.ncbi.nlm.nih.gov/39657238/) | 2024 | Preclinical | ACS Applied Materials & Interfaces | Topotecan-loaded drug-gene nanoparticles for metastatic breast cancer |
| [7910993](https://pubmed.ncbi.nlm.nih.gov/7910993/) | 1994 | Review | World Journal of Surgery | General management of metastatic breast cancer |
| [27084985](https://pubmed.ncbi.nlm.nih.gov/27084985/) | 2016 | Review | Aging | Metronomic chemotherapy for triple-negative breast cancer |

<!-- review:begin in-lt-20261225-topotecan-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Topotecan is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07218809](https://clinicaltrials.gov/study/NCT07218809) | AZD5335 vs. Mirvetuximab Soravtansine in FRα-high and AZD5335 vs. Chemotherapy in FRα-low Platinum-resistant Ovarian Cancer | Phase 3 | Recruiting | 1100 | Research Site | 2025-12-29 – 2029-12-27 |
| [NCT03098030](https://clinicaltrials.gov/study/NCT03098030) | Dinutuximab and Irinotecan Versus Irinotecan to Treat Subjects With Relapsed or Refractory Small Cell Lung Cancer | Phase 2/3 | Completed | 483 | Sri Venkateshwara Hospitals · KLES Dr Prabhakar Kore Hospital & MRC · Jaslok Hospital & Research Center and 5 more | 2017-06-01 – 2020-03-26 |
| [NCT03709680](https://clinicaltrials.gov/study/NCT03709680) | Study Of Palbociclib Combined With Chemotherapy In Pediatric Patients With Recurrent/Refractory Solid Tumors | Phase 2 | Completed | 128 | Artemis hospital · All India Institute of Medical Sciences · Rajiv Gandhi Cancer Institute And Research Centre | 2019-05-24 – 2025-08-06 |
| [NCT05083000](https://clinicaltrials.gov/study/NCT05083000) | Reducing Hypoxia in Patients With Coronavirus Disease (COVID-19) Using Topotecan With Standard of Care | Phase 1 | Unknown | 24 | Christian Medical College | 2021-08-16 – 2022-03-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-topotecan-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 46400 | Cantop 2.5mg Injection | Vial of 1 Injection | Valid |
| 217920 | Topotec 2.5mg Injection | Vial of 2.5 ml Injection | Valid |
| 224022 | Topocan 4mg Injection | Vial of 10 ml Injection | Valid |
| 224632 | Topotel 4mg Injection | Vial of 4 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-topotecan-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Topotecan the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 4 ml Injection | 1 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | vial of 2.5 ml Injection | 1 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Topotecan (4mg) | 2 |
| Strength (first ingredient only, as recorded) | Topotecan (2.5mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-topotecan-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (topoisomerase I inhibitor, camptothecin class) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, renal function, and monitoring for diarrhoea and respiratory symptoms |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Disease-level contraindication signals (knowledge graph, not label text)**: thrombocytopenia, neutropenia, agranulocytosis, anaemia, interstitial lung disease, pulmonary fibrosis, diarrhoeal disease, and impaired renal function.
- **Drug Interactions**: 296 interactions were recorded. The main ones are:
  - **Major**: deferiprone and samarium (153Sm) lexidronam, both of which carry additive myelosuppression concerns.
  - **Moderate**: eliglustat, rolapitant, iobenguane (I-131), palifermin, strontium chloride Sr-89, and ibritumomab tiuxetan.
  - **Minor**: levofloxacin and caffeine.

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for the full safety profile.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but the supporting clinical evidence for breast cancer is weak. The three listed trials are early-phase or terminated with no efficacy results, and the literature consists mainly of reviews and preclinical work. The one directly relevant phase 2 study found no evidence of increased efficacy. Topotecan is already marketed in India as an injectable (4 registrations), but its approved indication text is not available, and the label safety review cannot proceed without package insert data.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian marketed products, plus their approved indication text
- Detailed mechanism of action data
- Controlled clinical data for topotecan in breast cancer, such as phase 2 or 3 trials with efficacy results
- A comparison against current standard-of-care breast cancer regimens, including consideration of BCRP-mediated resistance

**Other predicted indications (for reference):** Adult germ cell tumour (TxGNN 0.9957, evidence level L2) is the next most supported candidate, with a completed phase 2 trial of paclitaxel and topotecan (n=20), although most retrieved evidence concerns paediatric solid tumours. Topotecan is already labelled for ovarian yolk sac tumour, so extrapolation is biologically plausible.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Hycamtin (topotecan) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b23b46f5-c276-47f5-8bbd-940680b3f579) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

