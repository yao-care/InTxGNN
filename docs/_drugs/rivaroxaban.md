---
layout: default
title: Rivaroxaban
parent: Model Prediction Only (L5)
nav_order: 747
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Rivaroxaban: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Not available"
monitor_inn: "Rivaroxaban"
predicted_indications: ["rheumatoid arthritis", "gout", "HIV infectious disease", "brachydactyly-syndactyly syndrome"]
---

# Rivaroxaban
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

## Rivaroxaban: From Thromboembolic Disease to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Rivaroxaban is an oral Factor Xa inhibitor (anticoagulant) that is widely marketed in India; the data compiled for this report do not list its approved indication text.
The TxGNN model predicts it may be effective for **rheumatoid arthritis**, but **no clinical trials** and **no publications testing rivaroxaban in this disease** currently support the prediction.
The evidence is model-prediction only and should be treated as a hypothesis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (approved indication text is blank in all registrations) |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rivaroxaban: "XARELTO is a selective inhibitor of FXa. It does not require a cofactor (such as Anti-thrombin III) for activity. Rivaroxaban inhibits free FXa and prothrombinase activity. Rivaroxaban has no direct effect on platelet aggregation, but indirectly inhibits platelet aggregation induced by thrombin." ([DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610), label version 2026-09-10; accessed 2026-11-19.) Based on known information, rivaroxaban belongs to the direct oral anticoagulant class that inhibits Factor Xa, and it is used to prevent and treat thrombosis. Mechanistically, it may be applicable to rheumatoid arthritis, but only at the hypothesis level.

A plausible biological rationale exists. Inflammation and autoimmunity are linked to a hypercoagulable state, and Factor Xa and thrombin signalling (for example via PAR-1/PAR-2) may contribute to synovial inflammation. Rheumatoid arthritis also carries an elevated risk of venous thromboembolism, so anticoagulants may be used in these patients for thrombosis. That is a different question from whether the drug modifies the disease itself.

The TxGNN score is very high, but the retrieved literature does not test rivaroxaban in rheumatoid arthritis. The prediction should not be read as evidence of efficacy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | Review of diagnosis and treatment of lower extremity venous thromboembolism; background on thrombosis, not rheumatoid arthritis |
| [34175144](https://pubmed.ncbi.nlm.nih.gov/34175144/) | 2021 | Review | La Revue de medecine interne | Thrombin generation assay in autoimmune disease; conceptually relevant to the rationale, but not evidence of efficacy |
| [29621248](https://pubmed.ncbi.nlm.nih.gov/29621248/) | 2018 | Cohort | PloS one | Adherence to rivaroxaban versus apixaban in non-valvular atrial fibrillation; not related to rheumatoid arthritis |
| [41918541](https://pubmed.ncbi.nlm.nih.gov/41918541/) | 2026 | Case report | Cureus | Perioperative thromboembolic cerebral infarction in an 88-year-old woman with atrial fibrillation on anticoagulation, who also had rheumatoid arthritis and took oral steroids |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 8026 | Aana 2.5mg Tablet | Strip of 10 tablets | Valid |
| 73223 | Exafib 20mg Tablet | Strip of 14 tablets | Valid |
| 84459 | Flovas 10 Tablet | Strip of 14 tablets | Valid |
| 108701 | Ifaxa 10mg Tablet | Strip of 15 tablets | Valid |
| 155933 | Nanotril 10mg Tablet | Strip of 10 tablets | Valid |
| 184510 | Ricosprin 2.5 Tablet | Strip of 15 tablets | Valid |
| 185038 | Rivared 20mg Tablet | Strip of 10 tablets | Valid |
| 185068 | Rivared 2.5mg Tablet | Strip of 10 tablets | Valid |
| 185361 | Rivared 15mg Tablet | Strip of 10 tablets | Valid |
| 185505 | Rivaxon 10mg Tablet | Strip of 7 tablets | Valid |
| 185545 | Rivalto 20mg Tablet | Strip of 14 tablets | Valid |
| 185549 | Rivoxamac 15mg Tablet | Strip of 10 tablets | Valid |
| 185614 | Ricosprin 15 Tablet | Strip of 15 tablets | Valid |
| 186238 | Rivalto 2.5mg Tablet | Strip of 14 tablets | Valid |
| 186643 | Rivatop 15mg Tablet | Strip of 14 tablets | Valid |
| 187074 | Rivaxab 10 Tablet | Strip of 14 tablets | Valid |
| 230762 | Unclot 15 Tablet | Strip of 10 tablets | Valid |
| 243926 | Xarelto 20mg Tablet | Box of 98 tablets | Valid |
| 244514 | Xarocad 20mg Tablet | Strip of 14 tablets | Valid |
| 250306 | Zeroclot 20mg Tablet | Strip of 15 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-rivaroxaban-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The data list 20 valid single-ingredient registrations in total." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-rivaroxaban-1 -->

---

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: liver failure, kidney disease, pyoureter, liver disease, gallbladder disease, blood coagulation disease.
- **Drug Interactions**: 313 interactions were identified. Major-level interactions include:
  - Acetylsalicylic acid
  - Cobicistat
  - Deferasirox
  - Ibritumomab tiuxetan
  - Tositumomab (I-131)

  Moderate-level examples include aprepitant, dexamethasone, cimetidine, clarithromycin, eliglustat, miconazole, clotrimazole and sugammadex.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but there are no clinical trials and no literature testing rivaroxaban in rheumatoid arthritis. The biological rationale is hypothesis-level only, so the evidence is L5.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications for the India registrations
- Detailed mechanism of action data
- Preclinical or mechanistic studies of Factor Xa/thrombin signalling in synovial inflammation
- Evidence of disease-modifying benefit, beyond thrombosis prevention, in rheumatoid arthritis
- A bleeding-risk assessment for the target population, including concomitant steroids, NSAIDs and aspirin

---

## Other Predicted Indications (for reference)

The same analysis also produced the following lower-priority predictions. None is supported by direct efficacy evidence, and all are currently **Hold**.

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|
| Gout | 0.9951 | L5 | No trials; the retrieved papers cover a benzbromarone–CYP interaction and a varicose vein case, neither supporting efficacy |
| HIV infectious disease | 0.9917 | L4 | One Phase 2 trial (NCT00786422) is a DVT/PE study with a CYP3A4 inducer and not an HIV trial; the literature addresses safe co-administration and bleeding risk with antiretrovirals, not treatment of HIV |
| Brachydactyly-syndactyly syndrome | 0.9910 | L5 | No trials or literature; no plausible mechanistic link |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xarelto (rivaroxaban) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10db92f9-2300-4a80-836b-673e1ae91610) |
| 2026-12-01 | "The data list 20 valid single-ingredient registrations in total." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

