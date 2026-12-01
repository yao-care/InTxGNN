---
layout: default
title: Tipiracil
parent: Model Prediction Only (L5)
nav_order: 840
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Tipiracil"
predicted_indications: ["cecum villous adenoma", "lipoma of colon", "cecum neuroendocrine tumor G1", "colonic lymphangioma", "cecal disease", "colon leiomyoma", "benign neoplasm of cecum", "cavernous hemangioma of colon", "colorectal gastrointestinal stromal tumor"]
description: "Tipiracil: predicted new indication Cecum villous adenoma (evidence level L5). In India: 1 listed product (1 not discontinued)"
---

# Tipiracil
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Tipiracil: Cecum villous adenoma
{: .text-alpha }

## One-Sentence Summary

Tipiracil is a thymidine phosphorylase inhibitor that is used in combination with trifluridine to protect trifluridine from breakdown.
The TxGNN model predicts it may be relevant to **cecum villous adenoma**, with a score of 0.9999, but **no clinical trials and no publications** currently support this direction.

<!-- review:begin in-lic-20261201s-tipiracil-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Tipiracil is a thymidine phosphorylase inhibitor that is marketed in combination with trifluridine to protect trifluridine from breakdown." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-tipiracil-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cecum villous adenoma |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Tipiracil inhibits thymidine phosphorylase, the enzyme that rapidly degrades trifluridine. In the trifluridine/tipiracil combination, this raises trifluridine exposure and supports its cytotoxic effect. Tipiracil has no known direct antitumour effect on its own. According to the Mechanism of Action section of the US FDA-approved prescribing information for trifluridine and tipiracil (a combination product containing tipiracil): "LONSURF consists of a thymidine-based nucleoside analog, trifluridine, and the thymidine phosphorylase inhibitor, tipiracil, at a molar ratio 1:0.5 (weight ratio, 1:0.471). Inclusion of tipiracil increases trifluridine exposure by inhibiting its metabolism by thymidine phosphorylase." ([DailyMed: Lonsurf (trifluridine and tipiracil) prescribing information, Taiho Pharmaceutical Co., Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f5beed22-d71d-4c0d-8dca-2c7317d65d85), label version 2025-11-05; accessed 2026-11-20.)

The predicted link is mainly anatomical: a villous adenoma of the cecum is a benign precursor lesion in the same organ as the colorectal cancers treated with the combination. No clinical, preclinical or literature evidence supports a benefit. There is also little rationale for cytotoxic therapy in a benign lesion that can usually be removed endoscopically. The prediction should therefore be seen as a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for cecum villous adenoma.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 228143 | Tipanat 8.19mg/20mg Tablet | Bottle of 20 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Drug Interactions**: 14 interaction records were compiled. Thirteen are rated Moderate, including cimetidine, tafenoquine, ketoconazole, brigatinib, crizotinib, encorafenib, ethinylestradiol, lenvatinib, medroxyprogesterone acetate, megestrol acetate, ribociclib, rucaparib and vandetanib. One further record links tipiracil to the SARS-CoV-2 non-structural protein 15 target in a pharmacology database; it has no severity rating and is not a clinical interaction.

Package insert warnings and contraindications are not available in the data compiled for this report. Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on the model score alone. There are no trials or publications on this disease, so the evidence level is L5. A benign, resectable lesion also gives little reason to expose patients to a cytotoxic combination.

**To proceed, the following is needed:**
- Preclinical or clinical data showing activity of tipiracil-containing therapy in cecal villous adenoma
- Detailed mechanism-of-action data
- Package insert warnings and contraindications for the Indian product
- A risk-benefit assessment against standard endoscopic management

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data are not otherwise available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lonsurf (trifluridine and tipiracil) prescribing information, Taiho Pharmaceutical Co., Ltd.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f5beed22-d71d-4c0d-8dca-2c7317d65d85) |
| 2026-12-01 | "Tipiracil is a thymidine phosphorylase inhibitor that is marketed in combination with trif" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

