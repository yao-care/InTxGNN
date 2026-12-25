---
layout: default
title: Mitomycin
parent: Model Prediction Only (L5)
nav_order: 561
evidence_level: L5
indication_count: 7
monitor_inn: "Mitomycin"
predicted_indications: ["osteoclastic giant cell tumor of pancreas", "solid pseudopapillary carcinoma of pancreas", "pancreatic carcinoma with mixed differentiation", "mixed ductal-endocrine carcinoma of pancreas", "undifferentiated pancreatic carcinoma", "pancreatic intraductal papillary-mucinous neoplasm", "pancreatic acinar cell cystadenocarcinoma"]
last_modified_at: 2026-11-24
description: "Mitomycin: predicted new indication Osteoclastic giant cell tumor of pancreas (evidence level L5). In India: 16 listed products (16 not discontinued)"
---

# Mitomycin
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

## Mitomycin: Osteoclastic giant cell tumor of pancreas
{: .text-alpha }

## One-Sentence Summary

Mitomycin is a cytotoxic anticancer injection whose original indication, as recorded in the knowledge graph, is pancreatic adenocarcinoma.
The TxGNN model predicts it may be effective for **osteoclastic giant cell tumor of the pancreas**, but there are **0 clinical trials** and **0 publications** directly studying this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Osteoclastic giant cell tumor of pancreas |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (16 of 16) – CDSCO approval status is not included in this data |
| Number of Listed Products | 16 (valid: 16) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for mitomycin: "Mitomycin selectively inhibits the synthesis of deoxyribonucleic acid (DNA). The guanine and cytosine content correlates with the degree of mitomycin-induced cross-linking. At high concentrations of the drug, cellular RNA and protein synthesis are also suppressed." ([DailyMed: Mutamycin (mitomycin) prescribing information, Accord BioPharma Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbf0f6ba-3a53-4791-9a85-5c6b271eeb8e), label version 2025-03-12; accessed 2026-11-19.) Based on general knowledge, mitomycin is a DNA cross-linking cytotoxic agent. Its use in pancreatic adenocarcinoma is recorded in the knowledge graph, and mechanistically it may be applicable to other pancreatic exocrine tumours.

The predicted disease is a rare pancreatic tumour variant. The model's link appears to come from shared pancreatic tumour biology and from the recorded adenocarcinoma relation. No trial or publication addresses this tumour directly, so the link remains unverified.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the predicted disease.

Some other pancreatic tumour terms in the prediction list have only indirect papers, such as a 2005 case report of pseudomyxoma peritonei with an intraductal papillary mucinous neoplasm (PMID 15983445). None of them studies osteoclastic giant cell tumor of the pancreas, so they do not raise its evidence level.

<!-- review:begin in-lt-20261225-mitomycin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Mitomycin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02805257](https://clinicaltrials.gov/study/NCT02805257) | Ahmed Glaucoma Valve Surgery With Mitomycin-C | Phase 2 | Completed | 119 | Shri Ganesh Vinayak Eye Hospital | 2016-06 – 2020-03 |
| [NCT04172675](https://clinicaltrials.gov/study/NCT04172675) | A Study of Erdafitinib Versus Investigator Choice of Intravesical Chemotherapy in Participants Who Received Bacillus Calmette-Guérin (BCG) and Recurre… | Phase 2 | Completed | 107 | Health Care Global Enterprises pvt Ltd · Rajiv Gandhi Cancer Institute & Research Centre · King Georges Medical University and 3 more | 2020-02-28 – 2025-02-27 |
| [NCT00966056](https://clinicaltrials.gov/study/NCT00966056) | Study of Mitomycin C and Nasal Splint to Treat Nasal Synechiae | Phase 2 | Completed | 60 | Karnataka Institute of Medical Sciences | 2007-10 – 2009-09 |
| [NCT03548805](https://clinicaltrials.gov/study/NCT03548805) | Ologen® Collagen Matrix Versus Mitomycin-C in Patients With Juvenile-onset Open Angle Glaucoma | N/A | Completed | 30 | L V Prasad Eye Institute | 2018-08-16 – 2023-05-19 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-mitomycin-1 -->

## India Market Information

In the Indian Medicine Dataset, mitomycin is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records contain no approved-indication text.

<!-- review:begin in-lic-20261201s-mitomycin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 16 valid single-ingredient registrations, all injections." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-mitomycin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 49707 | Citomycin 2mg Injection | Vial of 1 Injection | Valid |
| 126302 | Lyomit 10mg Injection | Vial of 1 Injection | Valid |
| 134700 | Mitomycin C 40mg Injection | Vial of 1 Injection | Valid |
| 134842 | Mitomycin C 10mg Injection | Vial of 10 ml Injection | Valid |
| 135703 | Mitomycin C 2mg Injection | Vial of 2 ml Injection | Valid |
| 135810 | Mitomycin 40mg Injection | Vial of 1 Injection | Valid |
| 135815 | Mitomycin 10mg Injection | Vial of 1 Injection | Valid |
| 138509 | Mito 10mg Injection | Vial of 1 Injection | Valid |
| 139435 | Mitomycin 2 Injection | Vial of 1 Injection | Valid |
| 140054 | Mitocin 10mg Injection | Vial of 1 Injection | Valid |
| 142920 | Mito 2mg Injection | Vial of 1 Injection | Valid |
| 145541 | Mitodus 10mg Injection | Vial of 1 Injection | Valid |
| 168193 | Oncocin 10mg Injection | Vial of 1 Injection | Valid |
| 169619 | Oncocin 2mg Injection | Vial of 1 Injection | Valid |
| 238035 | Vesimycin 10mg Injection | Vial of 1 Injection | Valid |
| 238739 | Vesimycin 2mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-mitomycin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mitomycin the data hold 16 product entries; entries not marked as discontinued: 16; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 14 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Mitomycin (10mg) | 8 |
| Strength (first ingredient only, as recorded) | Mitomycin (2mg) | 6 |
| Strength (first ingredient only, as recorded) | Mitomycin (40mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 16 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mitomycin-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (DNA cross-linking agent) |
| Myelosuppression Risk | High (the knowledge graph records thrombocytopenia, leukopenia and anaemia as contraindication-related conditions) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with platelets, renal function, signs of haemolytic-uremic syndrome, cardiac status |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindication-related conditions (knowledge graph, not label text):** kidney disease, thrombocytopenia, blood coagulation disease, anaemia, leukopenia, hemolytic-uremic syndrome, congestive heart failure, heart failure, stomatitis, and pyoureter.
- **Drug Interactions:** 193 interactions are recorded. Major-level ones among those listed include deferiprone and samarium (153Sm) lexidronam. Moderate-level ones include palifermin, strontium chloride Sr-89 and fostamatinib. Many others have an unclassified severity, including warfarin, dexamethasone and prednisone.

Please refer to the package insert for full warnings and contraindications, as label text was not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no trial or publication that studies this disease. That puts it at evidence level L5. The drug is a toxic cytotoxic agent, and label warnings were not available for review.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications for the Indian registrations
- Mechanism of action data
- Disease-specific literature or trial data on mitomycin in this rare tumour
- Clinical review of whether cytotoxic therapy is appropriate for this tumour type
- Route and dosing compatibility assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mutamycin (mitomycin) prescribing information, Accord BioPharma Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbf0f6ba-3a53-4791-9a85-5c6b271eeb8e) |
| 2026-12-01 | "There are 16 valid single-ingredient registrations, all injections." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 16 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

