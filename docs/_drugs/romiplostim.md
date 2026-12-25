---
layout: default
title: Romiplostim
parent: Model Prediction Only (L5)
nav_order: 752
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Romiplostim"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "Scott syndrome", "hemorrhagic disorder due to a constitutional thrombocytopenia", "bleeding diathesis due to a collagen receptor defect", "platelet-type bleeding disorder", "autosomal dominant macrothrombocytopenia", "Ehlers-Danlos syndrome, fibronectinemic type"]
description: "Romiplostim: predicted new indication Primary release disorder of platelets (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Romiplostim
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

## Romiplostim: Primary release disorder of platelets
{: .text-alpha }

## One-Sentence Summary

Romiplostim is a thrombopoietin receptor (MPL) agonist, originally used for autoimmune thrombocytopenia (immune thrombocytopenic purpura, ITP).
The TxGNN model predicts it may be effective for **primary release disorder of platelets**, but there are currently **0 clinical trials** and **1 publication** (basic in vitro research on ITP, not directly on this condition), so this prediction rests on the model alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Primary release disorder of platelets |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for romiplostim: "Nplate increases platelet production through binding and activation of the TPO receptor, a mechanism analogous to endogenous TPO." ([DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037), label version 2026-06-23; accessed 2026-11-19.) From known pharmacology, romiplostim is a peptide that binds the thrombopoietin receptor (MPL) and stimulates megakaryocyte proliferation and platelet production. It is used to raise platelet counts in chronic ITP, a disease in which platelets are destroyed by autoantibodies.

The predicted indication is a platelet *function* disorder, in which the defect lies in platelet release or activity rather than in low production. Raising platelet count would therefore be unlikely to correct the underlying defect. The single retrieved paper (PMID 25682608) shows that ITP autoantibodies inhibit proplatelet formation, which is relevant to ITP, not to this condition. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

### Other Top-Ranked Predictions (for context)

| Rank | Predicted Indication | Score | Evidence Level | Assessment |
|---|---|---|---|---|
| 2 | Pseudo-von Willebrand disease | 1.0000 | L5 | No data; benefit-risk uncertain with hyper-reactive platelets |
| 3 | Glanzmann thrombasthenia | 1.0000 | L5 | Qualitative defect with normal counts; weak rationale |
| 4 | Fetal and neonatal alloimmune thrombocytopenia | 0.9999 | L5 | Only indirect evidence from ITP; Research Question |
| 5 | Scott syndrome | 0.9997 | L5 | Procoagulant defect with normal counts; weak rationale |
| 6 | Hemorrhagic disorder due to constitutional thrombocytopenia | 0.9995 | L5 | Plausible but subtype-dependent; Research Question |
| 7 | Bleeding diathesis due to a collagen receptor defect | 0.9995 | L5 | Function defect; weak rationale |
| 8 | Platelet-type bleeding disorder | 0.9993 | L5 | Too non-specific to assess |
| 9 | Autosomal dominant macrothrombocytopenia | 0.9988 | L5 | Plausible in selected patients; Research Question |
| 10 | Ehlers-Danlos syndrome, fibronectinemic type | 0.9985 | L5 | No plausible link; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence |

Among these, the constitutional thrombocytopenias, autosomal dominant macrothrombocytopenia, and fetal/neonatal alloimmune thrombocytopenia are mechanistically more plausible than the top-ranked prediction, but none has direct supporting studies.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

For the top-ranked prediction (primary release disorder of platelets):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25682608](https://pubmed.ncbi.nlm.nih.gov/25682608/) | 2015 | Basic research (in vitro) | Haematologica | Antiplatelet autoantibodies from ITP patients inhibit proplatelet formation by megakaryocytes and impair platelet production; relevant to ITP, not to platelet release disorders |

For the fourth-ranked prediction (fetal and neonatal alloimmune thrombocytopenia), only indirect evidence from related immune thrombocytopenias is available:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31239245](https://pubmed.ncbi.nlm.nih.gov/31239245/) | 2019 | Review | Blood Advances | Romiplostim in pediatric ITP: drug development and current practice; FDA approved use in children ≥1 year in December 2018 |
| [34711622](https://pubmed.ncbi.nlm.nih.gov/34711622/) | 2021 | Case report | BMJ Case Reports | Management of refractory ITP in pregnancy |
| [20410910](https://pubmed.ncbi.nlm.nih.gov/20410910/) | 2010 | Review | J Perinatol | Whether novel thrombopoietic agents could reduce platelet transfusions in neonates |
| [23257464](https://pubmed.ncbi.nlm.nih.gov/23257464/) | 2012 | Review | Zhongguo Shi Yan Xue Ye Xue Za Zhi | Advances in thrombopoietic drugs for childhood immune thrombocytopenia |
| [23822831](https://pubmed.ncbi.nlm.nih.gov/23822831/) | 2013 | Case report | Eur J Haematol | Complete remission of refractory ITP after a short course of romiplostim |
| [27605856](https://pubmed.ncbi.nlm.nih.gov/27605856/) | 2016 | Case report | Asian J Transfus Sci | Refractory ITP in pregnancy managed with eltrombopag (a different TPO-RA) |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 836 | Augplat 250mcg Injection | Vial of 1 Injection | Valid |
| 184222 | Romy Injection | Vial of 0.5 ml Injection | Valid |
| 184776 | Romiset Injection | Vial of 1 Injection | Valid |
| 185051 | Romiset 500mcg Injection | Vial of 1 Injection | Valid |
| 185412 | Romiset 125mcg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, romiplostim is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-romiplostim-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-romiplostim-1 -->

---

<!-- review:begin in-lf-20261225-romiplostim-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Romiplostim the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 4 |
| Pack and dosage form | vial of 0.5 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Romiplostim (250mcg) | 3 |
| Strength (first ingredient only, as recorded) | Romiplostim (125mcg) | 1 |
| Strength (first ingredient only, as recorded) | Romiplostim (500mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-romiplostim-1 -->

## Safety Considerations

- **Drug Interactions**: Carfilzomib (Major severity, per DDInter). Romiplostim also acts on its pharmacological target, the thrombopoietin receptor (MPL).

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication, primary release disorder of platelets, has no clinical trials and no directly relevant literature. A drug that increases platelet number is unlikely to fix a platelet function defect. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Mechanism of action data to support a mechanistic-link analysis
- Package insert warnings and contraindications from the Indian regulatory sources (a blocking gap for safety screening)
- Approved indication text for the Indian registrations
- If pursuing the area, prioritize subtype-specific investigation of constitutional thrombocytopenias, autosomal dominant macrothrombocytopenia, and fetal/neonatal alloimmune thrombocytopenia (all flagged as Research Questions), rather than platelet function disorders

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nplate (romiplostim) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c45f9a58-37c1-4f76-8e36-97d38c577037) |
| 2026-12-01 | "All five registrations are valid single-ingredient injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

