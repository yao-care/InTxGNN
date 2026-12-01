---
layout: default
title: Heparin
parent: Model Prediction Only (L5)
nav_order: 408
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Heparin: predicted new indication Thrombophilia due to protein C deficiency, autosomal recessive (evidence level L5). Approved use: Pulmonary embolism, disseminated intravascular coagulation…"
monitor_inn: "Heparin"
predicted_indications: ["thrombophilia due to protein C deficiency, autosomal recessive", "primary release disorder of platelets"]
---

# Heparin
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

## Heparin: From Pulmonary Embolism to Thrombophilia due to Protein C Deficiency, Autosomal Recessive
{: .text-alpha }

## One-Sentence Summary

Heparin is an anticoagulant originally used for pulmonary embolism, disseminated intravascular coagulation and purpura fulminans.
The TxGNN model predicts it may be useful for **thrombophilia due to protein C deficiency, autosomal recessive**,
but **no clinical trials and no publications** specific to this indication were found, so the support is **model prediction only**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pulmonary embolism, disseminated intravascular coagulation, purpura fulminans, acquired purpura fulminans |
| Predicted New Indication | Thrombophilia due to protein C deficiency, autosomal recessive |
| TxGNN Prediction Score | 0.9929 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for heparin: "Heparin interacts with the naturally occurring plasma protein, antithrombin III, to induce a conformational change, which markedly enhances the serine protease activity of antithrombin III, thereby inhibiting the activated coagulation factors involved in the closing sequence, particularly Xa and IIa. Small amounts of heparin inhibit Factor Xa, and larger amounts inhibit thrombin (Factor IIa)." ([DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e), label version 2026-05-25; accessed 2026-11-19.) Based on known pharmacology, heparin enhances antithrombin activity and thereby inhibits thrombin and factor Xa. This can offset the hypercoagulable state seen when protein C, a natural anticoagulant, is deficient.

The new indication is closely linked to one of heparin's existing indications. Purpura fulminans is a severe manifestation of homozygous or compound heterozygous protein C deficiency. The high TxGNN score is probably driven largely by this overlap and is a computational prediction only.

In practice, this condition is managed mainly with protein C concentrate and other anticoagulation, with heparin as an adjunct. This comes from general knowledge and is not supported by the data compiled for this report.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for this indication.

## India Market Information

Approved indication text is not available for any of the registrations. The recorded products include injectable vials (1 ml, 5 ml and 10 ml presentations) and a topical ointment; the Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-heparin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The 20 valid single-ingredient registrations include injectable vials (1 ml, 5 ml and 10 ml presentations) and one topical ointment." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-heparin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 3328 | Adhestop 25000IU Injection | Vial of 5 ml Injection | Valid |
| 45938 | Celparin 25000IU Injection | Vial of 5 ml Injection | Valid |
| 101581 | Geohep 25000IU Injection | Vial of 5 ml Injection | Valid |
| 103797 | Heparin Sodium 5000IU Injection | Vial of 5 ml Injection | Valid |
| 103909 | Hep Lock Solution | Vial of 10 ml Injection | Valid |
| 104120 | Heparin 25000IU Injection | Vial of 5 ml Injection | Valid |
| 104449 | Hepgel 250IU Ointment | Tube of 15 gm Ointment | Valid |
| 104451 | Hepaglan 25000IU Injection | Vial of 5 ml Injection | Valid |
| 105298 | Heprin 5000IU Injection | Vial of 1 Injection | Valid |
| 106281 | Hepatag 25000IU Injection | Vial of 5 ml Injection | Valid |
| 106392 | Hepcin Injection | Vial of 1 Injection | Valid |
| 107301 | Hepaswiss 25000IU Injection | Vial of 5 ml Injection | Valid |
| 109664 | Inflorin 5000IU Injection | Vial of 5 ml Injection | Valid |
| 117625 | Keparin 5000IU Injection | Vial of 5 ml Injection | Valid |
| 123423 | Lofh 5000IU Injection | Vial of 5 ml Injection | Valid |
| 123469 | Lofh 25000IU Injection | Vial of 5 ml Injection | Valid |
| 156106 | Neporin 25000IU Injection | Vial of 1 Injection | Valid |
| 188189 | Reniparin 25000IU Injection | Vial of 1 Injection | Valid |
| 233069 | Usehep 5000IU Injection | Vial of 1 Injection | Valid |
| 236134 | Verilac 5000IU Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications (from knowledge-graph drug-disease links, not label text)**: liver failure, thrombocytopenia, heparin-induced thrombocytopenia, blood coagulation disease, hemophilia, antithrombin III deficiency, Glanzmann thrombasthenia and qualitative platelet defects, intracranial and intracerebral hemorrhage, placental abruption, active peptic ulcer disease, ulcerative colitis and inflammatory bowel disease, infective endocarditis, retinal diseases (including diabetic and hypertensive retinopathy), biliary tract disease, obstructive jaundice, osteoporosis.
- **Drug Interactions**: 614 interactions were identified. Moderate-level interactions include acetylsalicylic acid and several antidiabetic agents (chlorpropamide, glimepiride, glipizide, glyburide, tolbutamide, tolazamide, acetohexamide, repaglinide, nateglinide), as well as fenfluramine, dexfenfluramine and sibutramine.

Please also refer to the package insert for label-based warnings and contraindications, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is biologically plausible and fits with heparin's existing use in purpura fulminans. However, there are no trials or publications for this indication, and the evidence is model prediction only (L5). Label-based safety information is also missing.

**To proceed, the following is needed:**
- Targeted literature review of heparin use in severe congenital protein C deficiency and purpura fulminans, including comparison with protein C concentrate
- Mechanism of action data from DrugBank
- Package insert warnings and contraindications from the India registrations
- Confirmation of approved indications on the Indian labels
- Clinical expert review of bleeding risk and the role of heparin as an adjunct

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Heparin Sodium And Dextrose (heparin sodium) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=eede8a0c-5ae6-4166-84b3-12081405f08e) |
| 2026-12-01 | "The 20 valid single-ingredient registrations include injectable vials (1 ml, 5 ml and 10 m" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

