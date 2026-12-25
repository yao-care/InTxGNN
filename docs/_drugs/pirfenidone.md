---
layout: default
title: Pirfenidone
parent: Model Prediction Only (L5)
nav_order: 678
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Pirfenidone"
predicted_indications: ["extracutaneous mastocytoma", "dermatofibrosarcoma protuberans", "aggressive systemic mastocytosis", "heart fibrosarcoma", "conventional fibrosarcoma", "autosomal recessive familial Mediterranean fever", "kidney fibrosarcoma", "hepatic infarction", "fibroblastic neoplasm", "low grade fibromyxoid sarcoma"]
description: "Pirfenidone: predicted new indication Extracutaneous mastocytoma (evidence level L5). In India: at least 20 listed products"
---

# Pirfenidone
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

## Pirfenidone: Extracutaneous mastocytoma
{: .text-alpha }

## One-Sentence Summary

Pirfenidone is an oral anti-fibrotic drug originally used to treat idiopathic pulmonary fibrosis and related interstitial pneumonias.
The TxGNN model predicts it may be effective for **extracutaneous mastocytoma**,
but **no clinical trials and no publications** currently support this prediction, so it remains a computational hypothesis only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Extracutaneous mastocytoma |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pirfenidone: "The mechanism of action of pirfenidone in the treatment of IPF has not been established." ([DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e), label version 2025-12-05; accessed 2026-11-19.) Based on known information, pirfenidone is an anti-fibrotic agent with an established role in idiopathic pulmonary fibrosis. Its anti-fibrotic and anti-inflammatory activity is generally linked to modulation of the TGF-beta pathway.

A plausible but unverified connection to extracutaneous mastocytoma is this TGF-beta and anti-inflammatory activity. However, mastocytoma is driven mainly by KIT signaling, and the data compiled for this report contain no study showing that pirfenidone acts on this pathway or on mast cell tumours. The high score is therefore best read as a network-based computational signal, not as proof of efficacy.

Other top-ranked predictions show a similar pattern. They include dermatofibrosarcoma protuberans, aggressive systemic mastocytosis, several fibrosarcomas, familial Mediterranean fever, hepatic infarction, fibroblastic neoplasm and low grade fibromyxoid sarcoma. Only fibroblastic neoplasm (rank 9) has any supporting literature, and that is indirect, preclinical, or case-level.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for extracutaneous mastocytoma.

---

## Literature Evidence

Currently no related literature available for extracutaneous mastocytoma.

For context, the only predicted indication in the data with any literature is rank 9, fibroblastic neoplasm (L4, preclinical level). This evidence is indirect:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12907346](https://pubmed.ncbi.nlm.nih.gov/12907346/) | 2003 | Pilot clinical study | Am J Gastroenterol | Pilot project on pirfenidone for desmoid tumours in familial adenomatous polyposis; design details not confirmed from the available text |
| [27835939](https://pubmed.ncbi.nlm.nih.gov/27835939/) | 2016 | In vitro | BMC Musculoskelet Disord | Pirfenidone inhibited TGF-β1-mediated fibrotic activity in Dupuytren's disease-derived fibroblasts |
| [30927912](https://pubmed.ncbi.nlm.nih.gov/30927912/) | 2019 | In vitro | BMC Musculoskelet Disord | Studied pirfenidone effects on TGF-β1-stimulated non-SMAD signalling in Dupuytren's fibroblasts |
| [35129055](https://pubmed.ncbi.nlm.nih.gov/35129055/) | 2022 | Preclinical | Pharm Dev Technol | Explored pirfenidone as a locally injectable anti-fibrotic for Dupuytren's disease |
| [29702057](https://pubmed.ncbi.nlm.nih.gov/29702057/) | 2018 | Case report | Perm J | Undifferentiated pleomorphic sarcoma reported after pirfenidone use (possible safety signal) |
| [32572469](https://pubmed.ncbi.nlm.nih.gov/32572469/) | 2020 | Case report | Rheumatology (Oxford) | Multiple eruptive dermatofibromas aggravated by mycophenolate mofetil and pirfenidone in a patient with systemic sclerosis |

---

<!-- review:begin in-lt-20261225-pirfenidone-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pirfenidone is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04856111](https://clinicaltrials.gov/study/NCT04856111) | Pirfenidone vs. Nintedanib for Fibrotic Lung Disease After Coronavirus Disease-19 Pneumonia | Phase 4 | Unknown | 48 | Postgraduate Institute of Medical Education and Research | 2021-03-17 – 2022-11-30 |
| [NCT05321420](https://clinicaltrials.gov/study/NCT05321420) | LYT-100 in Patients With Idiopathic Pulmonary Fibrosis (IPF) | Phase 2 | Active Not Recruiting | 240 | Rhythm Heart Institute Vadodara · Sparsh Super Specialty Hospital · Mgm Medical College And Hospital, Aurangabad and 7 more | 2022-07-22 – 2025-12-31 |
| [NCT01890265](https://clinicaltrials.gov/study/NCT01890265) | Evaluate the Safety and Efficacy of FG-3019 (Pamrevlumab) in Participants With Idiopathic Pulmonary Fibrosis (IPF) | Phase 2 | Completed | 160 | St Johns Medical College Hospital · Bhatia Hospital · Sri Bala Medical Centre and Hospital and 2 more | 2013-07-30 – 2017-11-16 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-pirfenidone-1 -->

## India Market Information

Pirfenidone is listed in the Indian Medicine Dataset as oral tablets; the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available for these registrations.

<!-- review:begin in-lic-20261201p-pirfenidone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Pirfenidone is marketed in India as single-ingredient oral tablets (20 valid registrations, none cancelled)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-pirfenidone-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 84656 | Fibrodone 801mg Tablet | Strip of 10 tablets | Valid |
| 84944 | Fibrodone 400mg Tablet | Strip of 10 tablets | Valid |
| 173786 | Pirfenex Tablet | Strip of 15 tablets | Valid |
| 173885 | Pirfenex 600mg Tablet | Strip of 15 tablets | Valid |
| 173927 | Pirfenex 400mg Tablet | Strip of 15 tablets | Valid |
| 174618 | Pulmofib 200mg Tablet | Strip of 10 tablets | Valid |
| 174638 | Pirfetab Tablet | Strip of 10 tablets | Valid |
| 174682 | Pirfact 801 Tablet | Strip of 10 tablets | Valid |
| 174925 | Pirfemac 200mg Tablet | Strip of 10 tablets | Valid |
| 174938 | Pirfemac 400 Tablet | Strip of 10 tablets | Valid |
| 175189 | Pulmofib 801mg Tablet | Strip of 10 tablets | Valid |
| 175353 | Pirfetab 801mg Tablet | Strip of 10 tablets | Valid |
| 176763 | Pulmofib 267mg Tablet | Strip of 10 tablets | Valid |
| 177813 | Pirfeheal 200mg Tablet | Strip of 10 tablets | Valid |
| 178901 | Pirfetab 267 Tablet | Strip of 10 tablets | Valid |
| 181340 | Pirmax 200 Tablet | Strip of 10 tablets | Valid |
| 181855 | Pirfedo 200mg Tablet | Strip of 10 tablets | Valid |
| 181983 | Pirfib 400 Tablet | Strip of 10 tablets | Valid |
| 182060 | Pfend 200mg Tablet | Strip of 15 tablets | Valid |
| 203667 | Spiropirf Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-pirfenidone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pirfenidone the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 16 |
| Pack and dosage form | strip of 15 tablets | 4 |
| Strength (first ingredient only, as recorded) | Pirfenidone (200mg) | 9 |
| Strength (first ingredient only, as recorded) | Pirfenidone (400mg) | 4 |
| Strength (first ingredient only, as recorded) | Pirfenidone (801mg) | 4 |
| Strength (first ingredient only, as recorded) | Pirfenidone (267mg) | 2 |
| Strength (first ingredient only, as recorded) | Pirfenidone (600mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pirfenidone-1 -->

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified in the interaction database. The 20 listed in the data are all of Moderate severity. Examples include:
  - Bupropion
  - Omeprazole, esomeprazole and lansoprazole
  - Cimetidine
  - Eliglustat
  - Obeticholic acid
  - Naltrexone
  - Miconazole
  - Disulfiram
  - Ivacaftor
  - Ticlopidine

  Review concomitant medicines carefully before any use.
- **Possible tumour-related signal**: Case reports describe an undifferentiated pleomorphic sarcoma after pirfenidone use and dermatofibromas aggravated by pirfenidone together with mycophenolate. These are isolated reports and do not establish causality, but they warrant evaluation if pirfenidone is considered in neoplastic settings.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score (0.9971), with no clinical trials or publications for extracutaneous mastocytoma. Mastocytoma is driven mainly by KIT signalling, and no mechanistic link to pirfenidone is supported by the available data.

**To proceed, the following is needed:**
- Mechanism of action data for pirfenidone
- Package insert warnings and contraindications from the India regulatory source, which are needed for safety screening
- Preclinical evidence (for example mast cell or tumour models) testing pirfenidone against KIT-driven or TGF-beta-related mechanisms
- Review of the sarcoma and dermatofibroma case reports for any safety signal in neoplastic settings
- Comparison against established treatments, such as KIT-targeted therapy
- Approved indication text for the Indian registrations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Esbriet (pirfenidone) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2e8c3537-36d7-4de5-9b5c-7a624b9a9e6e) |
| 2026-12-01 | "Pirfenidone is marketed in India as single-ingredient oral tablets (20 valid registrations" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

