---
layout: default
title: Cabozantinib
parent: Model Prediction Only (L5)
nav_order: 129
evidence_level: L5
indication_count: 5
monitor_inn: "Cabozantinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "amyotrophic lateral sclerosis", "bilateral parasagittal parieto-occipital polymicrogyria", "angiolipoma"]
last_modified_at: 2026-11-24
description: "Cabozantinib: predicted new indication liposarcoma (evidence level L5). In India: 8 listed products (8 not discontinued)"
---

# Cabozantinib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Cabozantinib: multikinase inhibitor (VEGFR2, MET, AXL) → liposarcoma
{: .text-alpha }

## One-Sentence Summary

Cabozantinib is an oral multikinase inhibitor that blocks VEGFR2, MET and AXL, and it is marketed in India as single-ingredient tablets.
The TxGNN model predicts it may be effective for **liposarcoma**, but the support is indirect: **1 clinical trial** and **1 publication** are listed, and both study soft tissue sarcoma in general rather than liposarcoma specifically.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | liposarcoma |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cabozantinib: "In vitro biochemical and/or cellular assays have shown that cabozantinib inhibits the tyrosine kinase activity of MET, VEGFR-1, -2 and -3, AXL, RET, ROS1, TYRO3, MER, KIT, TRKB, FLT-3, and TIE-2. These receptor tyrosine kinases are involved in both normal cellular function and pathologic processes such as oncogenesis, metastasis, tumor angiogenesis, drug resistance, and maintenance of the tumor microenvironment." ([DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5), label version 2025-10-19; accessed 2026-11-19.) Based on known pharmacology, cabozantinib inhibits VEGFR2, MET and AXL. These pathways are involved in tumour angiogenesis and progression, including in soft tissue sarcomas.

Liposarcoma is a soft tissue sarcoma, so activity in this group of tumours is biologically plausible. However, liposarcoma-specific data are limited. The listed studies cover mixed sarcoma subtypes, so they do not show that cabozantinib works in liposarcoma itself.

Because no listed study directly addresses liposarcoma, the evidence level is L5 (model prediction with no direct study), even though related sarcoma studies exist.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT05836571](https://clinicaltrials.gov/study/NCT05836571) | Phase 2 | Active, not recruiting | 66 | Randomised trial of ipilimumab + nivolumab with or without cabozantinib in advanced soft tissue sarcoma. It is not liposarcoma-specific and has not reported results. The combination design makes it hard to isolate cabozantinib's own contribution. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41770651](https://pubmed.ncbi.nlm.nih.gov/41770651/) | 2026 | Phase 1 trial | American Journal of Clinical Oncology | Evaluated the safety of neoadjuvant cabozantinib given with radiation therapy in extremity soft tissue sarcoma. Cabozantinib has shown activity in several sarcoma subtypes, and the study addressed concern about fistula or perforation with concurrent radiation. |

<!-- review:begin in-lt-20261225-cabozantinib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Cabozantinib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00704730](https://clinicaltrials.gov/study/NCT00704730) | Efficacy of XL184 (Cabozantinib) in Advanced Medullary Thyroid Cancer | Phase 3 | Completed | 330 | Kidwai Institute of Oncology · Indo-American Cancer Institute and Research Center · SEAROC Cancer Institute, S.K. Soni Hospital and 6 more | 2008-06 – 2020-09 |
| [NCT04211337](https://clinicaltrials.gov/study/NCT04211337) | A Study of Selpercatinib (LY3527723) in Participants With RET-Mutant Medullary Thyroid Cancer | Phase 3 | Active Not Recruiting | 291 | Regional Cancer Centre - Thiruvananthapuram · HCG Manavata Cancer Centre · Grant Medical Foundation - Ruby Hall Clinic and 3 more | 2020-02-11 – 2027-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-cabozantinib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35518 | Cabotres 40 Tablet | Bottle of 30 tablets | Valid |
| 36088 | Cabotres 20 Tablet | Bottle of 30 tablets | Valid |
| 36242 | Cabotib 40 Tablet | Bottle of 30 tablets | Valid |
| 36416 | Cabolong 40mg Tablet | Bottle of 30 tablets | Valid |
| 38313 | Cabolong Tablet | Bottle of 30 tablets | Valid |
| 38388 | Cabdual 40mg Tablet | Bottle of 30 tablets | Valid |
| 40487 | Cabotib 60 Tablet | Bottle of 30 tablets | Valid |
| 40996 | Cabotib 20 Tablet | Bottle of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-cabozantinib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cabozantinib the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 30 tablets | 8 |
| Strength (first ingredient only, as recorded) | Cabozantinib (40mg) | 4 |
| Strength (first ingredient only, as recorded) | Cabozantinib (60mg) | 2 |
| Strength (first ingredient only, as recorded) | Cabozantinib (20mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cabozantinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (multikinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Drug Interactions**: The data compiled for this report list 100 interactions, of which the first 20 are shown here. Major-level interactions include acetylsalicylic acid, cisapride, clarithromycin, dolasetron, granisetron and levofloxacin. Moderate-level interactions include loperamide, aprepitant, dexamethasone, bisacodyl and several laxatives (castor oil, glycerin, lactitol, lactulose, magnesium citrate). Fidaxomicin is Minor.
- **Other safety notes**: A phase 1 study flagged concern about fistula or perforation when cabozantinib is combined with radiation therapy.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score for liposarcoma is high (0.9983), but no listed study directly examines liposarcoma. The only supporting studies are in mixed soft tissue sarcoma, one of them a combination with checkpoint inhibitors.

**To proceed, the following is needed:**
- Liposarcoma-specific clinical data, or sarcoma trials reporting results by subtype
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India licence holders
- A safety plan covering the interaction profile and the fistula/perforation risk seen with radiation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cabometyx (cabozantinib) prescribing information, Exelixis, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3850cce2-6137-42e5-a792-d318c4a4b3b5) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

