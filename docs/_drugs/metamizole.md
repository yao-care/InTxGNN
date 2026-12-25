---
layout: default
title: Metamizole
parent: Moderate Evidence (L3-L4)
nav_order: 530
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Metamizole"
drugbank_id: DB04817
predicted_indications: ["rheumatoid arthritis", "migraine disorder", "exostosis", "migraine with brainstem aura", "gout", "antithrombin deficiency type 2", "brachydactyly-syndactyly syndrome", "tendinitis", "factor 5 excess with spontaneous thrombosis"]
description: "Metamizole: predicted new indication Rheumatoid arthritis (evidence level L4). In India: 5 listed products (5 not discontinued)"
---

# Metamizole
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **9** 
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

## Metamizole: Rheumatoid arthritis
{: .text-alpha }

## One-Sentence Summary

Metamizole is a non-opioid analgesic and antipyretic that is marketed in India as both tablets and injections.
The TxGNN model predicts it may be effective for **Rheumatoid Arthritis**, but **no clinical trials** are registered and the **9 publications** retrieved mainly address safety and prescribing patterns, not efficacy.
The evidence for this prediction is therefore weak. The only migraine-related prediction with some supportive literature is a stronger research question.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L4 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of metamizole as: Cyclooxygenase inhibitor ([ChEMBL CHEMBL3989803 (dipyrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989803), CC BY-SA 3.0; accessed 2026-12-01.) Based on general knowledge, metamizole is a non-opioid analgesic and antipyretic with weak anti-inflammatory activity. It is thought to act through central COX inhibition and possibly through cannabinoid and opioidergic pathways.

This could plausibly give symptomatic pain relief in rheumatic disease. However, there is no evidence that it modifies the course of rheumatoid arthritis. The retrieved literature is about safety (agranulocytosis when used alongside methotrexate, drug interactions, hypersensitivity) and prescribing patterns, not about efficacy. The high TxGNN score is not supported by clinical data.

**Other predictions reviewed:**
- **Migraine disorder (0.9972)**: The most plausible alternative. The literature includes a small randomized, single-blind comparison of intravenous dipyrone versus lysine clonixinate in severe migraine attacks, plus reviews and clinical surveys. Evidence level L3, a research question. A preclinical study also raises a caution signal for medication-overuse headache.
- **Migraine with brainstem aura (0.9967)**: Only a primary care survey was found; there is no subtype-specific evidence.
- **Exostosis, gout, tendinitis, antithrombin deficiency type 2, brachydactyly-syndactyly syndrome, factor 5 excess with spontaneous thrombosis**: No clinical or literature evidence. For gout and tendinitis, only symptomatic pain relief is conceivable. For the genetic and coagulation disorders, no plausible mechanism exists.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [42604876](https://pubmed.ncbi.nlm.nih.gov/42604876/) | 2026 | Pharmacovigilance analysis | Naunyn-Schmiedeberg's Arch Pharmacol | Analysis of whether agranulocytosis is disproportionately reported when metamizole is used with methotrexate for RA |
| [40188149](https://pubmed.ncbi.nlm.nih.gov/40188149/) | 2025 | Pharmacovigilance analysis | Arthritis Res Ther | Methotrexate-related kidney and liver adverse reactions in RA, and the effect of concomitant analgesics |
| [33825975](https://pubmed.ncbi.nlm.nih.gov/33825975/) | 2021 | Claims data analysis | Z Rheumatol | Analgesic prescription frequency in RA, axSpA, PsA and SLE in Germany |
| [21412604](https://pubmed.ncbi.nlm.nih.gov/21412604/) | 2011 | Observational | Rev Bras Reumatol | Potential drug interactions in RA patients with polypharmacy |
| [18679134](https://pubmed.ncbi.nlm.nih.gov/18679134/) | 2008 | Observational cohort | J Clin Rheumatol | Drug allergy frequency in SLE compared with RA |
| [23238666](https://pubmed.ncbi.nlm.nih.gov/23238666/) | 2013 | Pharmacodynamic review | Thromb Haemost | NSAID interference with the antiplatelet effect of aspirin |

None of these studies tests whether metamizole treats rheumatoid arthritis.

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 844 | ANALGIN 500MG TABLET | Strip of 10 tablets | Valid |
| 17378 | Andep 0.5mg Tablet | Strip of 10 tablets | Valid |
| 26735 | Bral 500mg Tablet | Strip of 10 tablets | Valid |
| 153086 | Novalgin RC 0.5% Injection | Vial of 30 ml Injection | Valid |
| 231303 | Ultragin 500mg Injection | Vial of 30 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, metamizole is recorded as oral tablets and injections. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-metamizole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient products, covering oral and injectable routes." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-metamizole-1 -->

---

<!-- review:begin in-lf-20261225-metamizole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Metamizole the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 3 |
| Pack and dosage form | vial of 30 ml Injection | 2 |
| Strength (first ingredient only, as recorded) | Metamizole (500mg) | 3 |
| Strength (first ingredient only, as recorded) | Metamizole (0.5mg) | 1 |
| Strength (first ingredient only, as recorded) | Metamizole (0.5%) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-metamizole-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

The retrieved literature does flag the following signals:
- **Agranulocytosis**: Metamizole is itself associated with agranulocytosis, and a pharmacovigilance study examined this risk when it is used alongside methotrexate in RA. Several reviews note it is banned in some countries because of life-threatening blood disorders.
- **Hypersensitivity**: A case report describes toxic epidermal necrolysis after metamizole.
- **Medication-overuse headache**: A preclinical rat study suggests repeated exposure may induce latent sensitization.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
For rheumatoid arthritis, there are no registered trials and no efficacy studies, only safety and prescribing-pattern literature. The high model score is not supported by clinical data. Migraine has more supportive literature, but this is a small regional randomized comparison and heterogeneous reviews, and the agranulocytosis risk limits use.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator, including approved indications (a blocking gap for safety screening)
- Mechanism of action data
- For migraine, a focused evidence review of randomized trials, followed by a benefit-risk assessment that accounts for agranulocytosis
- For rheumatoid arthritis, direct efficacy evidence before any further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All five registrations are valid single-ingredient products, covering oral and injectable " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL3989803 (dipyrone): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL3989803) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

