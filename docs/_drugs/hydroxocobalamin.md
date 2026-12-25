---
layout: default
title: Hydroxocobalamin
parent: Model Prediction Only (L5)
nav_order: 414
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Hydroxocobalamin"
predicted_indications: ["esophageal varices without bleeding", "esophageal varices with bleeding"]
description: "Hydroxocobalamin: predicted new indication Esophageal varices without bleeding (evidence level L5). In India: 4 listed products (4 not discontinued)"
---

# Hydroxocobalamin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Hydroxocobalamin: Esophageal varices without bleeding
{: .text-alpha }

## One-Sentence Summary

Hydroxocobalamin is a form of vitamin B12, originally used to treat vitamin B12 deficiency, pernicious anemia and cyanide poisoning.
The TxGNN model predicts it may be effective for **esophageal varices without bleeding**, but **no clinical trials and no publications** currently support this prediction, so it is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Esophageal varices without bleeding |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for hydroxocobalamin: "Cyanide is an extremely toxic poison. In the absence of rapid and adequate treatment, exposure to a high dose of cyanide can result in death within minutes due to the inhibition of cytochrome oxidase resulting in arrest of cellular respiration. […] Each hydroxocobalamin molecule can bind one cyanide ion by substituting it for the hydroxo ligand linked to the trivalent cobalt ion, to form cyanocobalamin, which is then excreted in the urine." ([DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b), label version 2023-04-27; accessed 2026-11-19.) Based on known information, hydroxocobalamin is a vitamin B12 form whose efficacy in B12 deficiency and cyanide poisoning is established. It can scavenge cyanide and bind nitric oxide.

A link to portal hypertension through nitric oxide modulation is conceivable, but nothing in the data compiled for this report supports it. No trial or publication tests this idea.

The model gives the same score (0.9923) to both the non-bleeding and bleeding varices indications. This suggests the prediction reflects a shared disease-ontology relationship rather than biology specific to either indication. The high score should not be read as clinical evidence.

A related prediction, **esophageal varices with bleeding**, has the same score, the same L5 evidence level and the same Hold recommendation. Acute variceal bleeding is managed with vasoactive agents, endoscopic band ligation and antibiotic prophylaxis. Nothing in the data suggests hydroxocobalamin has a role there.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 44607 | Cox 1mg Injection | Vial of 1 ml Injection | Valid |
| 215018 | Trineurosol HP Injection | Vial of 5 ml Injection | Valid |
| 216200 | Trineurosol HP 1000mg Injection | Vial of 1 ml Injection | Valid |
| 216332 | Trineurosol HV Injection | Vial of 5 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, hydroxocobalamin is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. No oral or other non-injectable forms are registered.

<!-- review:begin in-lic-20261106-hydroxocobalamin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four licences are valid single-ingredient injectables." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-hydroxocobalamin-1 -->

<!-- review:begin in-lf-20261225-hydroxocobalamin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Hydroxocobalamin the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 2 |
| Pack and dosage form | vial of 5 ml Injection | 2 |
| Strength (first ingredient only, as recorded) | Hydroxocobalamin (1mg) | 1 |
| Strength (first ingredient only, as recorded) | Hydroxocobalamin (1000mcg) | 1 |
| Strength (first ingredient only, as recorded) | Hydroxocobalamin (1000mg) | 1 |
| Strength (first ingredient only, as recorded) | Hydroxocobalamin (1000mcg/ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-hydroxocobalamin-1 -->

## Safety Considerations

- **Knowledge-graph contraindications**: Hypertensive disorder and hypertension are listed as contraindications. These come from drug-disease relationships in the knowledge graph, not from label text. This is relevant because hydroxocobalamin can cause transient hypertension, which matters in portal hypertension and bleeding settings.
- **Other known effects**: Hydroxocobalamin can cause red discoloration of skin and urine.
- **Drug Interactions**: 32 interactions were identified. Most are of unknown severity. Those graded **Moderate** are:
  - Arsenic trioxide
  - Chloramphenicol
  - Iodide I-131
  - Iodide I-123

  Other listed interacting drugs include omeprazole, lansoprazole, ranitidine, simvastatin, prednisolone, budesonide, acetylsalicylic acid, valsartan, ramipril, lorazepam, citalopram, mirtazapine, levothyroxine, folic acid, loperamide and acetaminophen.

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (L5). There are no clinical trials and no publications, and the proposed mechanism is speculative. Hydroxocobalamin's potential to raise blood pressure is also a concern in portal hypertension.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-marketed products (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- Preclinical or clinical evidence on hydroxocobalamin in portal hypertension or varices
- A literature and trial search specific to varices to confirm whether any evidence exists
- Route and dosing compatibility assessment for the new indication
- An assessment of blood pressure effects in patients with portal hypertension or variceal bleeding

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyanokit (hydroxocobalamin) prescribing information, BTG INTERNATIONAL INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d56fcc8d-bd64-46ab-b0c0-2124bd745a6b) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

