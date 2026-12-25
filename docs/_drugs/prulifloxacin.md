---
layout: default
title: Prulifloxacin
parent: Model Prediction Only (L5)
nav_order: 711
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Prulifloxacin: predicted new indication Heart disease (evidence level L5). Approved use: Not stated in the India licence data compiled for this report (prulif…"
monitor_inn: "Prulifloxacin"
predicted_indications: ["heart disease", "Laubry-Pezzi syndrome", "Pierre Robin syndrome associated with a chromosomal anomaly", "genetic syndromic Pierre Robin syndrome", "partial deletion of the long arm of chromosome 7", "orofacial clefting syndrome", "pulmonary valve disease", "disorder of fucoglycosan synthesis", "mitral valve disease", "Jeune syndrome situs inversus"]
---

# Prulifloxacin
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

## Prulifloxacin: From Bacterial Infection (Fluoroquinolone Antibacterial) to Heart Disease
{: .text-alpha }

## One-Sentence Summary

Prulifloxacin is an oral fluoroquinolone antibacterial (a prodrug of ulifloxacin), marketed in India in 11 single-ingredient tablet products.
The TxGNN model predicts it may be effective for **heart disease**, but this is a model prediction only, with **0 clinical trials** and **1 preclinical publication**, and that publication concerns the drug's cardiac safety risk (proarrhythmia) rather than any benefit.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India licence data compiled for this report (prulifloxacin is a fluoroquinolone antibacterial) |
| Predicted New Indication | Heart disease |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (11 of 11) – CDSCO approval status is not included in this data |
| Number of Listed Products | 11 (valid: 11) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available in the data compiled for this report. Based on known pharmacology, prulifloxacin is a prodrug of ulifloxacin, a fluoroquinolone that inhibits bacterial DNA gyrase and topoisomerase IV. Its established role is treating bacterial infections.

**The prediction is not mechanistically reasonable.** No credible link connects a bacterial topoisomerase inhibitor to the treatment of heart disease. The high TxGNN score (0.9994, rank 1461) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The only retrieved publication on the cardiac question (PMID 15018156, 2004) is a rabbit study comparing the proarrhythmic effects and QT-interval changes of ulifloxacin and other quinolones. It examines a safety liability, not a therapeutic benefit. Fluoroquinolones as a class carry known cardiac warnings (QT prolongation, and aortic aneurysm/dissection), which argue against use in heart disease.

The other nine predictions in the top ten (for example Laubry-Pezzi syndrome, Pierre Robin syndrome, pulmonary and mitral valve disease, orofacial clefting syndrome, Jeune syndrome situs inversus) are mostly congenital or structural conditions. They also have no mechanistic rationale and no supporting trials. They are not evaluated further here.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15018156](https://pubmed.ncbi.nlm.nih.gov/15018156/) | 2004 | Preclinical (rabbit model) | J Toxicol Sci | Compared proarrhythmic effects and QT prolongation of NM394 (ulifloxacin, the active metabolite of prulifloxacin) with sparfloxacin, gatifloxacin and levofloxacin. It addresses cardiac safety risk, not therapeutic benefit. |

---

<!-- review:begin in-lt-20261225-prulifloxacin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Prulifloxacin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00448422](https://clinicaltrials.gov/study/NCT00448422) | Safety and Efficacy of Prulifloxacin vs Placebo in Treatment of Acute Gastroenteritis in Adult Travelers | Phase 3 | Completed | 268 | Goa Medical College | 2006-12 – 2008-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-prulifloxacin-1 -->

## India Market Information

In the Indian Medicine Dataset, prulifloxacin is recorded as oral tablets (strips of 5 tablets). The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved-indication text is not recorded for any of them.

<!-- review:begin in-lic-20261201s-prulifloxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eleven valid single-ingredient licences are registered, all oral tablets (strips of 5 tablets)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-prulifloxacin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 127427 | Lipruflox 600mg Tablet | Strip of 5 tablets | Valid |
| 173748 | Percin Tablet | Strip of 5 tablets | Valid |
| 174477 | Pruflox Tablet | Strip of 5 tablets | Valid |
| 174895 | Prulin Tablet | Strip of 5 tablets | Valid |
| 176121 | Prutis 600mg Tablet | Strip of 5 tablets | Valid |
| 177100 | Prulif 600mg Tablet | Strip of 5 tablets | Valid |
| 179809 | Pruli NS 600mg Tablet | Strip of 5 tablets | Valid |
| 180018 | Puribact 600mg Tablet | Strip of 5 tablets | Valid |
| 180156 | Pruquin 600mg Tablet | Strip of 5 tablets | Valid |
| 180554 | Prulicare 600mg Tablet | Strip of 5 tablets | Valid |
| 186292 | Rulizo Tablet | Strip of 5 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-prulifloxacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Prulifloxacin the data hold 11 product entries; entries not marked as discontinued: 11; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 5 tablets | 11 |
| Strength (first ingredient only, as recorded) | Prulifloxacin (600mg) | 11 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 11 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-prulifloxacin-1 -->

## Safety Considerations

No label-based warnings, contraindications or drug-interaction records were available in the data compiled for this report. Please refer to the package insert for safety information.

As a class concern, fluoroquinolones are associated with QT-interval prolongation and rare ventricular arrhythmias such as torsades de pointes. This is supported by the rabbit study above. This risk is directly relevant to any proposed use in patients with heart disease.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. There are no clinical trials, no mechanistic link, and the only relevant publication points to cardiac safety risk. Fluoroquinolone cardiac warnings argue against this use.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-marketed products, which are required for any safety screening
- Mechanism of action data from DrugBank
- A specific, biologically plausible hypothesis for a cardiac indication (for example, an infective cardiac condition), with supporting preclinical data
- A cardiac safety assessment (QT and arrhythmia risk) before any further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Eleven valid single-ingredient licences are registered, all oral tablets (strips of 5 tabl" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 11 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

