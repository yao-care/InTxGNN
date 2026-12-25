---
layout: default
title: Fosaprepitant
parent: Model Prediction Only (L5)
nav_order: 379
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Fosaprepitant: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not stated in the data compiled for this report"
monitor_inn: "Fosaprepitant"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "pneumocystosis", "leprosy", "Cryptococcal meningitis", "multiple endocrine neoplasia", "intracranial abscess", "retinitis", "Plasmodium falciparum malaria", "echinococcus granulosus infectious disease", "hyperargininemia"]
---

# Fosaprepitant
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

## Fosaprepitant: From Chemotherapy-Associated Nausea and Vomiting to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Fosaprepitant is an injectable prodrug of aprepitant, a substance P/NK1 receptor antagonist. It is marketed in India as an antiemetic. The TxGNN model predicts it may be effective for **nephrogenic syndrome of inappropriate antidiuresis (NSIAD)**, but **no clinical trials and no publications** currently support this prediction, so it is a computational hypothesis only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the data compiled for this report (the approved indication text is blank for all licences) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (15 of 15) – CDSCO approval status is not included in this data |
| Number of Listed Products | 15 (valid: 15) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosaprepitant: "Fosaprepitant is a prodrug of aprepitant and accordingly, its antiemetic effects are attributable to aprepitant. Aprepitant is a selective high-affinity antagonist of human substance P/neurokinin 1 (NK-1) receptors. Aprepitant has little or no affinity for serotonin (5-HT 3 ), dopamine, and corticosteroid receptors, the targets of existing therapies for chemotherapy-induced nausea and vomiting (CINV)." ([DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169), label version 2026-07-29; accessed 2026-11-19.) Based on known information, fosaprepitant is a prodrug of aprepitant and acts as an NK1 receptor antagonist. Substance P/NK1 signalling has been loosely discussed in relation to water balance.

The link to NSIAD is weak. NSIAD is a disorder caused by gain-of-function of the vasopressin V2 receptor, and no direct connection to NK1 antagonism is evident. The high TxGNN score (0.9992) is a model output only and should be treated as speculative. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top-ranked prediction (NSIAD).

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 6281 | Amitant-IV Injection | Vial of 1 Injection | Valid |
| 8168 | Aprifast IV Injection | Vial of 1 Injection | Valid |
| 12804 | Apregen 150mg Injection | Vial of 1 Injection | Valid |
| 17640 | Artepitant 150mg Injection | Vial of 1 Injection | Valid |
| 73877 | Emend 150mg Injection | Vial of 1 Injection | Valid |
| 75173 | Emetant-IV Injection | Vial of 1 Injection | Valid |
| 79825 | ES Pitant 150mg Injection | Vial of 1 Injection | Valid |
| 84981 | Fosup Injection | Vial of 1 Injection | Valid |
| 86155 | Fosa 150mg Injection | Vial of 1 Injection | Valid |
| 86223 | Fosaran 150mg Injection | Vial of 1 ml Injection | Valid |
| 86484 | Fosaport 150mg Injection | Vial of 1 Injection | Valid |
| 86585 | FOSapretero Injection | Vial of 1 Injection | Valid |
| 87292 | Fospritant 150mg Injection | Vial of 1 Injection | Valid |
| 88628 | Fosapp Injection | Vial of 1 Injection | Valid |
| 89524 | Fosalon 150mg Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, fosaprepitant is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available for any licence.

<!-- review:begin in-lic-20261201s-fosaprepitant-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Fifteen valid single-ingredient licences are registered in total. All are injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-fosaprepitant-1 -->

<!-- review:begin in-lf-20261225-fosaprepitant-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fosaprepitant the data hold 15 product entries; entries not marked as discontinued: 15; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 13 |
| Pack and dosage form | vial of 1 ml Injection | 2 |
| Strength (first ingredient only, as recorded) | Fosaprepitant (150mg) | 15 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 15 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fosaprepitant-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signal**: liver failure (from drug-disease contraindication edges in the knowledge graph, not from label text).
- **Drug Interactions**: 158 interactions were identified. Those listed as **Major** include:
  - Eliglustat
  - Naloxegol

  Examples of **Moderate** interactions include:
  - Corticosteroids (dexamethasone, hydrocortisone, betamethasone, budesonide, triamcinolone)
  - Clarithromycin
  - Cimetidine
  - Proton pump inhibitors (rabeprazole, lansoprazole)
  - Pioglitazone
  - Glimepiride
  - Nateglinide
  - Saxagliptin
  - Miconazole
  - Dronabinol
  - Alosetron
  - Naldemedine

Please refer to the package insert for full warnings and contraindications.

## Other Predicted Indications (for Context)

| Rank | Predicted Indication | Score | Evidence Level | Note |
|------|------|------|------|------|
| 2 | Pneumocystosis | 0.9987 | L5 | No supporting data; established antimicrobials exist |
| 3 | Leprosy | 0.9982 | L5 | No clear mechanism |
| 4 | Cryptococcal meningitis | 0.9979 | L5 | Theoretical interest only |
| 5 | Multiple endocrine neoplasia | 0.9976 | L5 | NK1 antiproliferative activity is preclinical only |
| 6 | Intracranial abscess | 0.9975 | L5 | No evident mechanism |
| 7 | Retinitis | 0.9968 | L5 | One preclinical mouse study (see below) |
| 8 | *Plasmodium falciparum* malaria | 0.9964 | L5 | No established mechanism |
| 9 | Echinococcus infection | 0.9950 | L5 | No plausible mechanism |
| 10 | Hyperargininemia | 0.9941 | L5 | Likely a network-proximity artifact |

**Retinitis, the only prediction with any supporting literature:**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [32058829](https://pubmed.ncbi.nlm.nih.gov/32058829/) | 2021 | Preclinical (mouse) | Ocular Immunology and Inflammation | Fosaprepitant blocked UVR-B-induced NK1R expression in exposed and unexposed partner eye tissues |

This is indirect evidence, from a UV-injury cataract model rather than retinitis itself.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The NSIAD prediction rests only on a model score. There are no clinical trials or publications, and no clear mechanistic link between NK1 antagonism and V2 receptor gain-of-function. Of all ten predictions, only retinitis has any supporting evidence, and that is a single preclinical study (L4, a research question rather than a development candidate).

**To proceed, the following is needed:**
- Mechanism of action data for fosaprepitant/aprepitant, to allow a mechanistic-link analysis
- Package insert warnings and contraindications from the India regulator (a blocking gap for safety screening)
- Approved indication text for the Indian licences, to confirm the original indication
- Preclinical or mechanistic studies testing NK1 involvement in NSIAD
- If retinitis is pursued, validation in relevant retinitis models

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Navitrux (fosaprepitant) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a41b7c3a-1376-43a7-b5b9-6ba2eba1e169) |
| 2026-12-01 | "Fifteen valid single-ingredient licences are registered in total. All are injectable produ" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 15 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

