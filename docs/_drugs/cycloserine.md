---
layout: default
title: Cycloserine
parent: Model Prediction Only (L5)
nav_order: 219
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Cycloserine: predicted new indication Irritable bowel syndrome (evidence level L5). Approved use: Pulmonary tuberculosis"
monitor_inn: "Cycloserine"
predicted_indications: ["irritable bowel syndrome", "acne (disease)", "gastroparesis (disease)", "conjunctivitis", "insomnia (disease)", "pharyngitis", "nasal cavity disease"]
---

# Cycloserine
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

## Cycloserine: From Pulmonary Tuberculosis to Irritable Bowel Syndrome
{: .text-alpha }

## One-Sentence Summary

Cycloserine is a second-line antibiotic originally used to treat pulmonary tuberculosis.
The TxGNN model predicts it may be effective for **irritable bowel syndrome**, but **no clinical trials and no supporting publications** are currently available for this indication.
This is a computational prediction only and should be treated as a hypothesis.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary tuberculosis |
| Predicted New Indication | Irritable bowel syndrome |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (10 of 10) – CDSCO approval status is not included in this data |
| Number of Listed Products | 10 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cycloserine: "The antibacterial activity of Cycloserine results from inhibition of cell-wall synthesis in susceptible strains of gram-positive and gram-negative bacteria." ([DailyMed: cycloserine prescribing information, Dr. Reddys Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e7e2665-7a3d-3f54-9f92-5fe845f02ef9), label version 2024-07-30; accessed 2026-11-19.) Based on known information, cycloserine is a D-alanine analogue that inhibits bacterial cell wall synthesis, and its efficacy in drug-resistant tuberculosis is established. It is also known to act as a partial agonist at the glycine site of the NMDA receptor.

A link between this pharmacology and irritable bowel syndrome (for example through the gut-brain axis or visceral hypersensitivity) is speculative. No data compiled for this report supports it. The high TxGNN score (rank 1382) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or demonstrated efficacy.

Other predicted indications were also reviewed (acne, gastroparesis, conjunctivitis, insomnia, pharyngitis, nasal cavity disease). None has clinical trial support. For insomnia, the available literature points to cycloserine **causing** insomnia and psychosis, which is a safety signal against that use.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for irritable bowel syndrome.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35423 | Coxerin Capsule | Strip of 10 capsules | Valid |
| 35765 | Cyclorin Capsule | Strip of 6 capsules | Valid |
| 38907 | Cyclotec 250mg Capsule | Strip of 10 capsules | Valid |
| 39619 | Cyclorine Capsule | Strip of 6 capsules | Valid |
| 45795 | CYCLOKOX 250MG CAPSULE | Strip of 10 capsules | Valid |
| 47910 | Cyserin 250mg Capsule | Strip of 10 capsules | Valid |
| 141144 | Myser 250mg Capsule | Strip of 10 capsules | Valid |
| 142006 | Mycotuf C 250mg Tablet | Strip of 10 tablets | Valid |
| 142498 | MD Serine 250mg Tablet | Strip of 4 tablets | Valid |
| 158000 | Novaserine 250mg Capsule | Strip of 6 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, cycloserine is recorded as oral capsules and tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-cycloserine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 10 registrations are valid single-ingredient oral products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-cycloserine-1 -->

<!-- review:begin in-lf-20261225-cycloserine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cycloserine the data hold 10 product entries; entries not marked as discontinued: 10; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 5 |
| Pack and dosage form | strip of 6 capsules | 3 |
| Pack and dosage form | strip of 4 tablets | 1 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Strength (first ingredient only, as recorded) | Cycloserine (250mg) | 10 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 10 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cycloserine-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: epilepsy, anxiety disorder, neurotic disorder, dysthymic disorder, kidney disease, pyoureter, psychotic disorder, schizophreniform disorder, mental disorder, schizoaffective disorder, substance abuse/dependence, vitamin B12 deficiency, megaloblastic anemia, sideroblastic anemia.
- **Neuropsychiatric effects**: A published case report describes cycloserine-induced insomnia and psychosis in a patient with multidrug-resistant tuberculosis.
- **Drug Interactions** (11 recorded):
  - Major: bupropion, ethanol, iohexol, iopamidol.
  - Moderate: picosulfuric acid, polyethylene glycol (3350 with electrolytes), sodium sulfate, caffeine, dicoumarol, warfarin, lindane.

Please refer to the package insert for the full warnings, as label-level information was not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials or relevant publications for irritable bowel syndrome. Cycloserine also carries significant neuropsychiatric and other contraindication concerns, which are hard to justify for a non-life-threatening functional bowel disorder.

**To proceed, the following is needed:**
- Mechanism of action data and a plausible biological link to irritable bowel syndrome
- Preclinical or early clinical evidence in irritable bowel syndrome
- Package insert warnings and contraindications from the India regulatory source
- A risk-benefit assessment of the neuropsychiatric and renal safety concerns in this population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: cycloserine prescribing information, Dr. Reddys Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8e7e2665-7a3d-3f54-9f92-5fe845f02ef9) |
| 2026-12-01 | "All 10 registrations are valid single-ingredient oral products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 10 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

