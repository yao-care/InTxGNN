---
layout: default
title: Eletriptan
parent: Model Prediction Only (L5)
nav_order: 301
evidence_level: L5
indication_count: 3
monitor_inn: "Eletriptan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis", "sciatic neuropathy"]
last_modified_at: 2026-11-24
description: "Eletriptan: predicted new indication atrophoderma vermiculata (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Eletriptan
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Eletriptan: 5-HT1B/1D receptor agonist (triptan) → atrophoderma vermiculata
{: .text-alpha }

## One-Sentence Summary

Eletriptan is a triptan-class serotonin receptor agonist.
The TxGNN model predicts it may be relevant to **atrophoderma vermiculata**, but **no clinical trials and no publications** currently support this direction, so the prediction is computational only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | atrophoderma vermiculata |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eletriptan: "Eletriptan binds with high affinity to 5-HT 1B, 5-HT 1D and 5-HT 1F receptors, has modest affinity for 5-HT 1A, 5-HT 1E, 5-HT 2B and 5-HT 7 receptors. Migraines are likely due to local cranial vasodilatation and/or to the release of sensory neuropeptides (vasoactive intestinal peptide, substance P and calcitonin gene-related peptide) through nerve endings in the trigeminal system." ([DailyMed: Relpax (eletriptan hydrobromide) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a501dbd-3ea8-47e4-9fcb-07035b8c8c9e), label version 2024-01-15; accessed 2026-11-19.) Eletriptan belongs to the triptan class, which acts as an agonist at 5-HT1B/1D receptors.

Atrophoderma vermiculata is a rare follicular atrophic skin disorder. No identifiable mechanistic link connects serotonin receptor agonism to its pathology. The high model score appears to be an artifact of the computational method rather than a reflection of biological plausibility.

For context, two other predictions were generated for this drug (ulerythema ophryogenesis, score 0.9989, and sciatic neuropathy, score 0.9903). Both also lack trials and literature. The first is likely driven by its similarity to atrophoderma vermiculata, and the second rests only on a speculative link to peripheral pain pathways.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 74429 | Elipran 40 Tablet | Strip of 4 tablets | Valid |
| 75328 | Elipran 20 Tablet | Strip of 4 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The manufacturer is Intas Pharmaceuticals Ltd. The available dosage form is oral.

<!-- review:begin in-lic-20261201s-eletriptan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are single-ingredient products and currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-eletriptan-1 -->

## Safety Considerations

- **Contraindication-related conditions (not label text):** The data compiled for this report flag several conditions where use is of concern, mainly cardiovascular and cerebrovascular: hypertension, coronary artery disease, myocardial infarction, myocardial ischemia, Prinzmetal angina, stroke and transient ischemic attack, peripheral vascular disease, Raynaud disease, ischemic bowel disease, and vertebrobasilar insufficiency. Other flagged conditions include liver disease and liver failure, gallbladder disease, diabetes and diabetic ketoacidosis, obesity, hemoglobinopathy, serotonin syndrome, and hemiplegic migraine.
- **Drug Interactions:** 94 interactions were recorded. Major-level examples include clarithromycin, lorcaserin, fenfluramine, dexfenfluramine, sibutramine, and the 5-HT3 antagonists ondansetron, granisetron, dolasetron and palonosetron. Moderate-level examples include aprepitant, morphine, cimetidine, clotrimazole and miconazole.

Please refer to the package insert for the full warnings, as label text was not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no trials, no literature and no plausible mechanistic link. Evidence is at L5 (model prediction only).

**To proceed, the following is needed:**
- A credible mechanistic hypothesis linking 5-HT1B/1D agonism to atrophoderma vermiculata
- Preclinical or case-level evidence in this condition
- Package insert warnings and contraindications from the Indian licences
- Detailed mechanism of action data
- A cardiovascular risk assessment, given the flagged contraindication-related conditions and the major interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Relpax (eletriptan hydrobromide) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a501dbd-3ea8-47e4-9fcb-07035b8c8c9e) |
| 2026-12-01 | "Both licences are single-ingredient products and currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

