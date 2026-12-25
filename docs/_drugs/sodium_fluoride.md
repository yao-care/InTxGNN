---
layout: default
title: Sodium Fluoride
parent: Model Prediction Only (L5)
nav_order: 780
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Sodium fluoride"
predicted_indications: ["epiglottitis", "urinary tract infection (disease)", "gonococcal urethritis", "Ureaplasma urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "laryngitis"]
description: "Sodium Fluoride: predicted new indication Epiglottitis (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Sodium Fluoride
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

## Sodium Fluoride: Epiglottitis
{: .text-alpha }

## One-Sentence Summary

Sodium fluoride is originally associated with vitamin deficiency disorder, and it is marketed in India in tablet, injectable and dental varnish forms.
The TxGNN model predicts it may be effective for **epiglottitis**, but **no clinical trials and no publications** support this prediction.
The prediction is a model output only and has no mechanistic or clinical backing in the data compiled for this report.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Epiglottitis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for sodium fluoride: "Fluoride delivered from Clinpro 5000 inhibits the demineralization of sound teeth and enhances the remineralization (i.e., repair) of demineralized teeth. During tooth brushing, fluoride is taken up by teeth and dental plaque." ([DailyMed: Clinpro 5000 (sodium fluoride) prescribing information, Solventum US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a20d3cf0-2e1f-4191-971e-9e47936b4580), label version 2024-08-01; accessed 2026-11-19.) Based on known information, sodium fluoride is a fluoride salt used mainly in oral and dental products and as a mineral supplement, and no plausible link to its original indication of vitamin deficiency disorder has been established in the data.

Epiglottitis is an acute infection of the epiglottis, typically caused by bacteria such as *Haemophilus influenzae* type b. It is treated with airway management and systemic antibiotics. Sodium fluoride has no recognised antibacterial role in this setting.

The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Several other top predictions are infections (urinary tract infection, gonococcal urethritis, Ureaplasma urethritis, xanthogranulomatous pyelonephritis), and two of them share an identical score of 0.9990. This pattern suggests a general similarity-based signal rather than a disease-specific one. The prediction should be treated as a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for epiglottitis.

A search for the lower-ranked prediction, laryngitis, returned four publications. None shows therapeutic evidence, and they are keyword-level matches only:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29245332](https://pubmed.ncbi.nlm.nih.gov/29245332/) | 2017 | Case report | Medicine | Elevated 18F-NaF PET-CT uptake in the cricoid cartilage of a patient with laryngeal carcinoma (diagnostic imaging, not treatment) |
| [42721223](https://pubmed.ncbi.nlm.nih.gov/42721223/) | 2026 | Imaging study | Cartilage | [18F]NaF and [18F]FDG PET/CT used to assess calcification and glucose metabolism in thyroid cartilage with age |
| [24178785](https://pubmed.ncbi.nlm.nih.gov/24178785/) | 2013 | Animal toxicology | Biol Trace Elem Res | High dietary fluorine suppressed intestinal development in broilers |
| [235491](https://pubmed.ncbi.nlm.nih.gov/235491/) | 1975 | In vitro | Infect Immun | Ammonium chloride protected cultured cells from diphtheria toxin (not related to fluoride therapy) |

---

<!-- review:begin in-lt-20261225-sodium_fluoride-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Sodium Fluoride is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05791669](https://clinicaltrials.gov/study/NCT05791669) | Arrest of Interproximal Caries Lesion With 38% Silver Diamine Fluoride Solution | Phase 3 | Completed | 45 | Post graduate institute of dental sciences | 2021-08-01 – 2022-11-08 |
| [NCT05560165](https://clinicaltrials.gov/study/NCT05560165) | PET/CT Guided Robotic Arm-assisted Pain Palliation in Chronic Nociceptive Low Backache | N/A | Completed | 85 | Department of Nuclear Medicine, Post Graduate Institute of Medical Education and Research | 2022-01-01 – 2024-12-31 |
| [NCT07907250](https://clinicaltrials.gov/study/NCT07907250) | F-18 Sodium Fluoride PET/CT-Guided Pain Palliation in Chronic Plantar Fasciitis: A Comparative Study of ¹⁷⁷Lutetium-Corticosteroid-Local Anaesthetic I… | N/A | Recruiting | 40 | Postgraduate Institute of Medical Education and Research, Chandigarh | 2026-01-01 – 2027-06-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-sodium_fluoride-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 59448 | D Flour Tablet | Strip of 10 tablets | Valid |
| 84203 | Florocid Injection | Ampoule of 8 injections | Valid |
| 86376 | Fluoritop SR Dental Varnish 1.5 ml | Bottle of 1 Paint | Valid |
| 151622 | Nunaf Tablet | Strip of 10 tablets | Valid |
| 162335 | Otoflour Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-sodium_fluoride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-sodium_fluoride-1 -->

---

<!-- review:begin in-lf-20261225-sodium_fluoride-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Sodium Fluoride the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 3 |
| Pack and dosage form | bottle of 1 Paint | 1 |
| Pack and dosage form | ampoule of 8 injections | 1 |
| Strength (first ingredient only, as recorded) | Sodium Fluoride (20mg) | 3 |
| Strength (first ingredient only, as recorded) | Sodium Fluoride (50mg) | 1 |
| Strength (first ingredient only, as recorded) | Sodium Fluoride (1% w/v) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-sodium_fluoride-1 -->

## Safety Considerations

- **Contraindications (not label text)**: kidney disease, nephrolithiasis, nephrocalcinosis, acute urate nephropathy, nephrolithiasis susceptibility caused by SLC26A1, pyoureter, sarcoidosis, hyperparathyroidism, osteitis fibrosa, hypercalcemia disease, phosphorus metabolism disease, constipation disorder, lytic metastatic bone lesion, and dental fluorosis.

Please refer to the package insert for further safety information, including warnings and drug interactions.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials, no supporting literature and no plausible mechanism. Epiglottitis already has well-established treatment, and the knowledge-graph contraindications (notably renal conditions) add caution.

**To proceed, the following is needed:**
- Detailed mechanism of action data (MOA) and a testable antibacterial or anti-inflammatory rationale
- Package insert warnings and contraindications for the Indian products
- Preclinical or in vitro evidence for activity relevant to epiglottitis
- Confirmation of the approved indications and routes of administration for the registered products
- Review of whether the high-scoring infection predictions reflect similarities the TxGNN model (deep learning) learned between related diseases rather than biological evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Clinpro 5000 (sodium fluoride) prescribing information, Solventum US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a20d3cf0-2e1f-4191-971e-9e47936b4580) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

