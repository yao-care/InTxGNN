---
layout: default
title: Levamisole
parent: Model Prediction Only (L5)
nav_order: 482
evidence_level: L5
indication_count: 10
monitor_inn: "Levamisole"
predicted_indications: ["drug-induced osteoporosis", "benign neoplasm of tongue", "cervical neuroblastoma", "epiglottis neoplasm", "benign neoplasm of buccal mucosa", "cystic neoplasm", "benign neoplasm of floor of mouth", "schwannoma of jugular foramen", "benign neoplasm of hypopharynx", "neoplasm of major salivary gland"]
last_modified_at: 2026-11-24
description: "Levamisole: predicted new indication Drug-induced osteoporosis (evidence level L5). Approved use: Ascaridiasis and ancylostomiasis"
---

# Levamisole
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

## Levamisole: From Ascaridiasis and Ancylostomiasis to Drug-Induced Osteoporosis
{: .text-alpha }

## One-Sentence Summary

Levamisole is an anthelmintic and immunomodulator. Its original uses are ascaridiasis and ancylostomiasis.
The TxGNN model predicts it may be useful for **drug-induced osteoporosis**, but this is a computational prediction only, with **0 clinical trials** and **0 publications** directly studying this disease.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Ascaridiasis and ancylostomiasis (relations recorded in the knowledge graph; no approved indication text is available in the licence records) |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of levamisole as: Nicotinic acetylcholine receptor alpha subunit agonist ([ChEMBL CHEMBL1770 (levamisole hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1770), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, levamisole is an anthelmintic with immunomodulatory and cholinergic agonist activity. Its known use is for roundworm and hookworm infections.

No plausible mechanism linking levamisole to bone metabolism is supported by the data compiled for this report. The high TxGNN score (1.0000) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Any connection between the original indications (parasitic infections) and drug-induced osteoporosis remains speculative.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for drug-induced osteoporosis.

For context, other lower-ranked predictions have a small amount of indirect literature, none of which studies drug-induced osteoporosis:

| PMID | Year | Type | Journal | Related Prediction | Key Findings |
|------|-----|------|------|------|---------|
| [11735172](https://pubmed.ncbi.nlm.nih.gov/11735172/) | 2001 | RCT | Eur J Surg Oncol | Benign neoplasm of hypopharynx | Adjuvant levamisole plus UFT chemotherapy in head and neck squamous cell carcinoma (combination regimen, malignant disease) |
| [7003457](https://pubmed.ncbi.nlm.nih.gov/7003457/) | 1980 | Clinical study | Oncology | Benign neoplasm of hypopharynx | Placebo-controlled pilot of levamisole as an adjuvant in localized laryngeal or hypopharyngeal carcinoma (24 patients) |
| [403486](https://pubmed.ncbi.nlm.nih.gov/403486/) | 1977 | Animal study | Oral Surg Oral Med Oral Pathol | Benign neoplasm of buccal mucosa | Effect of levamisole on chemical carcinogenesis in hamster buccal pouch |
| [105023](https://pubmed.ncbi.nlm.nih.gov/105023/) | 1979 | Animal study | J Dent Res | Benign neoplasm of buccal mucosa | Levamisole modified the response to DMBA at six weeks, but not at 12 weeks |

---

## India Market Information

At least 20 single-ingredient registrations were found. No approved indication text is recorded in these licence records.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 15918 | Anthelnil 150mg Tablet | Strip of 10 tablets | Valid |
| 58688 | Dicaris Adults Tablet | Strip of 1 Tablet | Valid |
| 59226 | Deworm Syrup | Bottle of 10 ml Syrup | Valid |
| 75722 | Elseal 150mg Tablet | Strip of 4 tablets | Valid |
| 108422 | I-Caris 150mg Tablet | Strip of 1 Tablet | Valid |
| 109360 | I-Caris Tablet | Strip of 4 tablets | Valid |
| 123312 | Levomol 150mg Tablet | Strip of 1 Tablet | Valid |
| 123339 | Levomol 50mg Tablet | Strip of 1 Tablet | Valid |
| 123531 | Levotab Tablet | Strip of 4 tablets | Valid |
| 123974 | Levazole 150 Tablet | Strip of 1 Tablet | Valid |
| 125215 | Leesol 150mg Tablet | Strip of 10 tablets | Valid |
| 126909 | Lemisol 150mg Tablet | Strip of 6 tablets | Valid |
| 129627 | Leris 150mg Tablet | Strip of 2 tablets | Valid |
| 233323 | Vermisol 150mg Tablet | Strip of 1 Tablet | Valid |
| 233732 | Vitilex 50mg Tablet | Strip of 4 tablets | Valid |
| 234966 | Vapal 150mg Tablet | Strip of 1 Tablet | Valid |
| 235816 | Vitrex 50mg Tablet | Strip of 6 tablets | Valid |
| 236091 | Vizole Suspension | Bottle of 10 ml Suspension | Valid |
| 236621 | Vitcross Children 50 Tablet DT | Strip of 6 tablet dt | Valid |
| 247417 | Zovorm 150mg Tablet | Strip of 1 Tablet | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-levamisole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Levamisole the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 1 Tablet | 8 |
| Pack and dosage form | strip of 4 tablets | 4 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | strip of 6 tablets | 2 |
| Pack and dosage form | bottle of 10 ml Syrup | 1 |
| Pack and dosage form | strip of 2 tablets | 1 |
| Pack and dosage form | bottle of 10 ml Suspension | 1 |
| Pack and dosage form | strip of 6 tablet dt | 1 |
| Strength (first ingredient only, as recorded) | Levamisole (150mg) | 13 |
| Strength (first ingredient only, as recorded) | Levamisole (50mg) | 6 |
| Strength (first ingredient only, as recorded) | Levamisole (40mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-levamisole-1 -->

## Safety Considerations

- **Drug Interactions**: 73 interactions are recorded. Major-level interactions include deferiprone, samarium (153Sm) lexidronam, adalimumab, baricitinib, certolizumab pegol and cladribine. Moderate-level interactions include ethanol, warfarin, zidovudine, azathioprine and chloramphenicol, along with several immunosuppressants and live or inactivated vaccines.
- Levamisole has also been reported to cause a fixed drug eruption (case report, 1994).

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. No trials or publications address drug-induced osteoporosis, and no mechanism links levamisole to bone biology. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data for levamisole and a plausible link to bone metabolism
- Preclinical studies of levamisole in bone loss models, such as glucocorticoid-induced osteoporosis
- Package insert warnings and contraindications from the India regulatory source
- Review of the immunosuppressant and bone-marrow-related interactions before any use in osteoporosis populations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1770 (levamisole hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1770) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

