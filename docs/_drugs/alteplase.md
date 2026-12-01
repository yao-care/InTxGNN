---
layout: default
title: Alteplase
parent: Model Prediction Only (L5)
nav_order: 41
evidence_level: L5
indication_count: 6
monitor_inn: "Alteplase"
predicted_indications: ["heparin cofactor 2 deficiency", "congenital coronary artery anomaly", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "coronary stenosis"]
last_modified_at: 2026-11-24
description: "Alteplase: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Alteplase
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Alteplase: recombinant tissue plasminogen activator (thrombolytic) → Heparin cofactor 2 deficiency
{: .text-alpha }

## One-Sentence Summary

Alteplase is a clot-dissolving (thrombolytic) injectable that is listed in the Indian Medicine Dataset (Actilyse); the Quick Overview and the product table under India Market Information show the current number and status of the product records.
The TxGNN model predicts it may be useful for **heparin cofactor 2 deficiency**, but **no clinical trials and no publications** were found for this indication, so the prediction rests on the model score alone.

<!-- review:begin in-lic-20261201s-alteplase-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Alteplase is a clot-dissolving (thrombolytic) injectable that is currently marketed in India under two valid licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-alteplase-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9972 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for alteplase: "Alteplase is an enzyme (serine protease) that has the property of fibrin-enhanced conversion of plasminogen to plasmin. It produces limited conversion of plasminogen in the absence of fibrin. Alteplase binds to fibrin in a thrombus and converts the entrapped plasminogen to plasmin, thereby initiating local fibrinolysis." ([DailyMed: Cathflo Activase (alteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91ecdef2-95ff-42dd-a31c-c8a09cab3ad9), label version 2026-01-20; accessed 2026-11-19.) Alteplase belongs to the tissue plasminogen activator class. As a class, these drugs convert plasminogen to plasmin, which breaks down fibrin clots.

Heparin cofactor II deficiency is a hereditary thrombophilia, a condition that raises the risk of blood clots. In principle, alteplase could be used as a symptomatic treatment to dissolve an acute clot in such a patient. It would not correct the underlying deficiency, so it would not be disease-modifying.

No trials or literature were available for this specific condition. The case for this prediction therefore rests on mechanistic reasoning and the model score only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 393 | Actilyse 50mg Injection | Vial of 1 Injection | Valid |
| 1276 | Actilyse 20mg Injection | Bottle of 20 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, alteplase is recorded as Actilyse injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-alteplase-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are for the single-ingredient product, are currently valid, and are held by Boehringer Ingelheim." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-alteplase-2 -->

## Safety Considerations

- **Drug Interactions**: The data compiled for this report list 140 interacting drugs. The entries shown include several rated Major, mostly agents that affect clotting or bleeding:
  - Abciximab
  - Fondaparinux
  - Apixaban
  - Anisindione
  - Acalabrutinib
  - Deferasirox
  - Ibritumomab tiuxetan
  - Tositumomab
- Moderate-level interactions include acetylsalicylic acid, ibuprofen, ketorolac, fluvoxamine, fosinopril, aminocaproic acid and aprotinin.

Please refer to the package insert for warnings and contraindications, as no label-based safety text was available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications (Evidence Level L5). Even if it were valid, alteplase would only treat acute clots symptomatically and would not address the underlying deficiency. Bleeding risk and the many anticoagulant and antiplatelet interactions are further concerns.

**To proceed, the following is needed:**
- Clinical or case-level evidence of alteplase use in patients with this deficiency
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India licence holder
- A bleeding-risk and concomitant-anticoagulant management plan

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cathflo Activase (alteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=91ecdef2-95ff-42dd-a31c-c8a09cab3ad9) |
| 2026-12-01 | "Alteplase is a clot-dissolving (thrombolytic) injectable that is currently marketed in Ind" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Both licences are for the single-ingredient product, are currently valid, and are held by " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

