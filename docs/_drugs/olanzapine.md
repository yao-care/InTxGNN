---
layout: default
title: Olanzapine
parent: Model Prediction Only (L5)
nav_order: 615
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Olanzapine"
predicted_indications: ["benign paroxysmal torticollis of infancy", "agoraphobia"]
description: "Olanzapine: predicted new indication Benign paroxysmal torticollis of infancy (evidence level L5). In India: at least 20 listed products"
---

# Olanzapine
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

## Olanzapine: Benign paroxysmal torticollis of infancy
{: .text-alpha }

## One-Sentence Summary

Olanzapine is an antipsychotic originally used to treat schizophrenia, bipolar disorder, and depressive and anxiety disorders.
The TxGNN model predicts it may be effective for **benign paroxysmal torticollis of infancy**,
but **no clinical trials and no publications** currently support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Benign paroxysmal torticollis of infancy |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for olanzapine: "The mechanism of action of olanzapine, in the listed indications, is unclear. However, the efficacy of olanzapine in schizophrenia could be mediated through a combination of dopamine and serotonin type 2 (5HT 2 ) antagonism." ([DailyMed: Weltruza (olanzapine) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a23e99c7-fb76-46d2-95af-e03d5a4d1f2c), label version 2026-10-26; accessed 2026-11-19.) Olanzapine is generally known as a dopamine D2 and serotonin 5-HT2A antagonist, and its efficacy in psychotic and mood disorders is established.

The predicted condition is a rare, self-limiting paroxysmal movement disorder of infancy. It is related to the migraine spectrum and to CACNA1A channelopathy. There is no established link between this condition and olanzapine's receptor pharmacology. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Olanzapine is also poorly suited to infants because of its metabolic and sedative adverse effects, and the condition usually resolves on its own. The prediction should therefore be treated as a weak, hypothesis-only signal.

For context, two other predictions for this drug have more supporting evidence (both L3, "Research Question"):
- **Agoraphobia** (score 0.9947): a 12-week open-label olanzapine augmentation trial in treatment-resistant panic disorder (31 patients), plus case reports.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is blank in the data compiled for this report.

<!-- review:begin in-lic-20261201p-olanzapine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations are on record (no cancelled licences)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-olanzapine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 90970 | Fonola 15mg Tablet | Strip of 10 tablets | Valid |
| 97824 | Genericart Olanzapine 5mg Tablet | Strip of 10 tablets | Valid |
| 115118 | Jpine 5mg Tablet | Strip of 10 tablets | Valid |
| 118576 | Kolzep 20mg Tablet | Strip of 10 tablets | Valid |
| 118871 | Kola 20mg Tablet | Strip of 10 tablets | Valid |
| 128536 | Lanopin 10mg Tablet MD | Strip of 10 tablet md | Valid |
| 129948 | Lanopin 5mg Tablet | Strip of 10 tablets | Valid |
| 134781 | Meltolan 10 Tablet | Strip of 10 tablets | Valid |
| 161840 | Oliza 2.5 Tablet | Strip of 10 tablets | Valid |
| 162819 | Olzic 2.5mg Tablet | Strip of 10 tablets | Valid |
| 163977 | Olipar-MD 5 Tablet | Strip of 10 tablet md | Valid |
| 165570 | Olet 15mg Tablet | Strip of 10 tablets | Valid |
| 167659 | Oliza Pet 10mg Tablet | Strip of 30 tablets | Valid |
| 167725 | Olafast 20mg Tablet | Strip of 10 tablets | Valid |
| 168855 | Olace 20mg Tablet | Strip of 10 tablets | Valid |
| 171744 | Ozatex 7.5mg Tablet | Strip of 10 tablets | Valid |
| 204515 | Spanza 5 Tablet | Strip of 10 tablets | Valid |
| 208361 | Sizlin 10 Tablet MD | Strip of 10 tablet md | Valid |
| 244857 | Xolan 20mg Tablet | Strip of 10 tablets | Valid |
| 252593 | Zoplon 5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All registered products are oral tablets.

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for label safety information.

- **Contraindication and caution signals from the knowledge graph** (these are graph edges, not label text). Conditions flagged include:
  - Cardiovascular and cerebrovascular: orthostatic hypotension, stroke and cerebral infarction, myocardial infarction.
  - Metabolic: diabetes mellitus, diabetic ketoacidosis, hyperglycaemia, hyperlipidaemia, obesity.
  - Haematological: neutropenia, agranulocytosis.
  - Hepatic: liver failure, liver disease, cirrhosis.
  - Neurological and other: epilepsy, benign prostatic hyperplasia.
- **Drug Interactions**: 338 interactions were identified. Major-level interactions include:
  - Bupropion
  - Morphine
  - Potassium citrate

  Moderate-level examples include metformin and other antidiabetic agents, anticholinergics (atropine, hyoscyamine, glycopyrronium), famotidine, clarithromycin, and epinephrine.

The metabolic and sedative effects of olanzapine are especially concerning in infants.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but there are no clinical trials or publications, no plausible mechanistic link, and an unfavourable risk-benefit profile in infants for a usually self-limiting condition.

**To proceed, the following is needed:**
- Any mechanistic or clinical rationale linking olanzapine to this condition (none is currently apparent)
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India regulatory source
- Consider redirecting effort to the better-supported predictions (agoraphobia and dysthymic disorder), which warrant controlled studies and a metabolic risk-benefit assessment against established first-line options

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Weltruza (olanzapine) prescribing information, Teva Pharmaceuticals USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a23e99c7-fb76-46d2-95af-e03d5a4d1f2c) |
| 2026-12-01 | "Twenty valid single-ingredient registrations are on record (no cancelled licences)." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

