---
layout: default
title: Cisapride
parent: Model Prediction Only (L5)
nav_order: 185
evidence_level: L5
indication_count: 4
monitor_inn: "Cisapride"
predicted_indications: ["gastrojejunal ulcer", "peptic ulcer perforation", "gastric ulcer (disease)", "gastroduodenitis"]
last_modified_at: 2026-11-24
description: "Cisapride: predicted new indication gastrojejunal ulcer (evidence level L5). In India: at least 20 listed products"
---

# Cisapride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Cisapride: 5-HT4 receptor agonist prokinetic → gastrojejunal ulcer
{: .text-alpha }

## One-Sentence Summary

Cisapride is a prokinetic agent that stimulates gut motility through the 5-HT4 receptor and is marketed in India.
The TxGNN model predicts it may be useful for **gastrojejunal ulcer**, but the data compiled for this report contain **no clinical trials** for this disease, and the **20 publications** retrieved are mostly reviews or work on related conditions.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | gastrojejunal ulcer |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of cisapride as: Serotonin 4 (5-HT4) receptor agonist ([ChEMBL CHEMBL1200788 (cisapride monohydrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200788), CC BY-SA 3.0; accessed 2026-12-01.) From the literature, cisapride is a substituted benzamide that enhances acetylcholine release from the enteric nervous system. This stimulates motility along the gastrointestinal tract, improving gastric emptying and oesophageal clearance.

Gastrojejunal (anastomotic or marginal) ulcers occur after gastric surgery. A prokinetic could plausibly reduce acid and bile exposure of the anastomotic mucosa by speeding emptying and limiting reflux. This link is indirect. A rat study (PMID 9304418) found cisapride influenced ulcer formation and gastric secretion, but it was preclinical and did not study this disease.

No cited study directly examines cisapride in gastrojejunal ulcer. Acid suppression with proton pump inhibitors remains the standard approach. The high TxGNN score therefore remains a model-based signal only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of these publications studies gastrojejunal ulcer directly. They address reflux disease, gastric or duodenal ulcer, dysmotility and related topics.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8527013](https://pubmed.ncbi.nlm.nih.gov/8527013/) | 1995 | Review (risk-benefit) | Drug Safety | Reviews cisapride's benefits and risks across GI disorders including reflux disease, dyspepsia and gastroparesis |
| [2690321](https://pubmed.ncbi.nlm.nih.gov/2690321/) | 1989 | Review | Scand J Gastroenterol Suppl | Cisapride relieved reflux symptoms and healed oesophagitis, outperforming placebo and metoclopramide on symptoms |
| [1978403](https://pubmed.ncbi.nlm.nih.gov/1978403/) | 1990 | Review | Scand J Gastroenterol Suppl | Cisapride was described as the only prokinetic with proven benefit in reflux oesophagitis |
| [8409300](https://pubmed.ncbi.nlm.nih.gov/8409300/) | 1993 | Randomized double-blind trial | J Clin Gastroenterol | 60 patients with gastric ulcer compared cisapride, ranitidine and the combination (related condition, not gastrojejunal ulcer) |
| [8174950](https://pubmed.ncbi.nlm.nih.gov/8174950/) | 1993 | Double-blind placebo-controlled study | Gut | In 66 patients, cisapride was compared with placebo for preventing duodenal ulcer relapse (related condition) |
| [9304418](https://pubmed.ncbi.nlm.nih.gov/9304418/) | 1996 | Preclinical (rat) | General Pharmacology | Oral cisapride reduced experimental gastric ulcers and altered gastric secretion, compared with ranitidine and omeprazole |
| [12845759](https://pubmed.ncbi.nlm.nih.gov/12845759/) | 2000 | Clinical study | J Tongji Med Univ | Cisapride relieved symptoms in patients with delayed gastric emptying after gastric ulcer healing |
| [7601011](https://pubmed.ncbi.nlm.nih.gov/7601011/) | 1995 | Review | Drugs | Pharmacological management of reflux disease |

## India Market Information

Cisapride is marketed in India. Licence records are a partial list; the Quick Overview and the product table under India Market Information show the current number and status of the product records. No approved-indication text is recorded in the local data.

<!-- review:begin in-lic-20261124-cisapride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Licence records are a partial list: at least 20 licences exist, all single-ingredient and valid." Removed: it described the products as single-ingredient (or as having no combination products), which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124-cisapride-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 16070 | Alzide 10mg Tablet | Strip of 10 tablets | Valid |
| 37569 | Ciza Mps 10mg/125mg Tablet | Strip of 10 tablets | Valid |
| 39304 | Cisa MPS 10mg/125mg Tablet | Strip of 10 tablets | Valid |
| 47857 | Cisapid 1mg Suspension | Bottle of 60 ml Suspension | Valid |
| 48068 | Cisar 10mg Tablet | Strip of 10 tablets | Valid |
| 52086 | Ceaseall 5mg Tablet | Strip of 10 tablets | Valid |
| 54722 | Cisariv 10mg Tablet | Strip of 10 tablets | Valid |
| 57931 | Cisade 1mg Suspension | Bottle of 30 ml Suspension | Valid |
| 74561 | Esorid 10mg Tablet | Strip of 10 tablets | Valid |
| 83188 | Expracid 10mg Tablet | Strip of 10 tablets | Valid |
| 94815 | Gastro 10mg Tablet | Strip of 10 tablets | Valid |
| 98674 | Gastropen 10mg Tablet | Strip of 10 tablets | Valid |
| 146983 | Mogit Mps Tablet | Strip of 10 tablets | Valid |
| 167115 | Orticid 10mg Tablet | Strip of 10 tablets | Valid |
| 178527 | Prepulsid 10mg Tablet | Strip of 10 tablets | Valid |
| 180786 | Peristil 1mg Suspension | Bottle of 60 ml Suspension | Valid |
| 181058 | Peristil 5mg Tablet | Strip of 10 tablets | Valid |
| 208354 | Syspride Mps 125mg/10mg Tablet | Strip of 10 tablets | Valid |
| 213499 | Siprid MPS 10mg/125mg Tablet | Strip of 10 tablets | Valid |
| 232824 | Ulcipride 10mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-cisapride-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cisapride the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 17 |
| Pack and dosage form | bottle of 60 ml Suspension | 2 |
| Pack and dosage form | bottle of 30 ml Suspension | 1 |
| Strength (first ingredient only, as recorded) | Cisapride (10mg) | 13 |
| Strength (first ingredient only, as recorded) | Cisapride (1mg) | 3 |
| Strength (first ingredient only, as recorded) | Cisapride (5mg) | 2 |
| Strength (first ingredient only, as recorded) | Cisapride (125mg) | 1 |
| Strength (first ingredient only, as recorded) | Cisapride (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cisapride-1 -->

## Safety Considerations

- **Drug Interactions**: 302 interactions are recorded. Major-level ones include tramadol, nifedipine, amiodarone, amisulpride, amitriptyline, abiraterone, acetazolamide, adenosine, alfuzosin, anagrelide, apalutamide and hydrochlorothiazide. Moderate ones include famotidine, formoterol, salbutamol and loperamide.
- **Conditions of concern**: Recorded contraindication relationships include long QT syndrome (including familial), myocardial ischemia, coronary artery disease, epilepsy, kidney disease, liver disease, respiratory failure, active peptic ulcer disease, and electrolyte disturbances (potassium deficiency, hypercalcemia, hypophosphatemia). These are not taken from label text.
- **Cardiac risk**: Cisapride has been withdrawn or restricted in many markets because of QT prolongation and arrhythmia risk, many interactions arise through CYP3A4 inhibition, and this makes the risk-benefit balance unfavourable for a new use.

Please also refer to the package insert, as label warnings are not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies cisapride in gastrojejunal ulcer, so the prediction rests on the model score alone. Together with the cardiac and interaction risks and the availability of effective acid-suppressing treatments, development is not supported at present.

**To proceed, the following is needed:**
- Direct evidence in post-surgical anastomotic or marginal ulcer, such as preclinical models or a pilot study
- Detailed mechanism of action data
- Package insert warnings and contraindications from the Indian licences
- A cardiac safety and QT monitoring plan, including management of CYP3A4-related interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200788 (cisapride monohydrate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200788) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

