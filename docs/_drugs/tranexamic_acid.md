---
layout: default
title: Tranexamic Acid
parent: Model Prediction Only (L5)
nav_order: 854
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Tranexamic Acid: predicted new indication amenorrhea (evidence level L5)."
monitor_inn: "Tranexamic acid"
predicted_indications: ["amenorrhea (disease)"]
---

# Tranexamic Acid
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Tranexamic Acid: amenorrhea
{: .text-alpha }

## One-Sentence Summary

Tranexamic acid is an antifibrinolytic agent, and it is listed in the Indian Medicine Dataset.
The TxGNN model predicts it may be effective for **Amenorrhea**, but there are **0 clinical trials** and only **2 review articles** supporting this direction.
The prediction is best read as a computational signal, not a validated therapeutic relationship.

<!-- review:begin in-lic-20261201p-tranexamic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Tranexamic acid is an antifibrinolytic agent, and it is marketed in India with 20 valid licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-tranexamic_acid-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Endometriosis (the marketed-product records compiled for this report contain no approved indication text) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9919 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tranexamic acid: "Tranexamic acid is a synthetic lysine amino acid derivative, which diminishes the dissolution of hemostatic fibrin by plasmin. In the presence of tranexamic acid, the lysine receptor binding sites of plasmin for fibrin are occupied, preventing binding to fibrin monomers, thus preserving and stabilizing fibrin's matrix structure." ([DailyMed: Cyklokapron (tranexamic acid) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e89a7d9-4da4-42aa-b7f8-c602c24eefe5), label version 2025-09-03; accessed 2026-11-19.) Based on general pharmacology, tranexamic acid is an antifibrinolytic (lysine analogue) that blocks plasminogen activation and reduces fibrinolysis, which lowers menstrual blood loss.

That mechanism plausibly supports use in heavy menstrual bleeding and in menses suppression or prophylaxis, for example in premenopausal haematology patients at risk of heavy bleeding. However, amenorrhea is the absence of menses. Tranexamic acid does not treat its underlying causes and does not induce menstruation, so the link to the predicted indication is indirect.

The high TxGNN score (0.9919) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The lack of documented mechanism data further limits confidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21701432](https://pubmed.ncbi.nlm.nih.gov/21701432/) | 2011 | Review | Menopause | Evidence-based review of drug therapy for abnormal uterine bleeding; nonhormonal options reduce bleeding and selection depends on cause, bleeding amount, contraception needs and menopausal status |
| [39043214](https://pubmed.ncbi.nlm.nih.gov/39043214/) | 2024 | Review | J Oncol Pharm Pract | Systematic approach to menses prophylaxis and suppression in premenopausal haematologic cancer patients; notes little comparative data for these therapies |

Both publications address bleeding control or menses suppression, not treatment of amenorrhea itself.

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Five representative entries are shown below; no approved indication text is recorded for these products.

<!-- review:begin in-lic-20261124c-tranexamic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations were found." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-tranexamic_acid-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 16727 | AZITRAX 500MG INJECTION | Vial of 1 Injection | Valid |
| 37700 | Clotawin-T Injection | Vial of 5 ml Injection | Valid |
| 85225 | Fibotran 500mg Tablet | Strip of 10 tablets | Valid |
| 91144 | Franax M 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 140240 | Megmastate T 250mg/250mg Tablet | Strip of 10 tablets | Valid |
| 147012 | Mediclot Injection | Ampoule of 5 ml Injection | Valid |
| 152402 | Nexamic 500mg Tablet | Strip of 10 tablets | Valid |
| 152880 | Nexi M 500 mg/250 mg Tablet | Strip of 10 tablets | Valid |
| 154371 | Nobleed 500mg Tablet | Strip of 10 tablets | Valid |
| 159381 | N Tran MF 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 160047 | Naxic Injection | Ampoule of 5 ml Injection | Valid |
| 160325 | Noblos 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 186185 | Razotran 500 Tablet | Strip of 10 tablets | Valid |
| 204303 | Stopbleed TM Tablet | Strip of 10 tablets | Valid |
| 214856 | Trapic 500mg Tablet | Strip of 10 tablets | Valid |
| 216788 | Tranfib 500mg Tablet | Strip of 10 tablets | Valid |
| 217146 | Tramic 500mg Tablet | Strip of 10 tablets | Valid |
| 221063 | Tenamic MF 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 225913 | Trnxm MF 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 226120 | Tranguard Injection | Ampoule of 5 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available routes are oral (tablets) and injectable (ampoules and vials).

---

## Safety Considerations

Package insert warnings and contraindications were not available. Please refer to the package insert for safety information.

- **Knowledge-graph contraindication signals (not label text)**: associations with hypertension, liver and gallbladder disease, diabetes and hyperglycaemia, hyperlipidaemia, coronary artery disease, stroke and cerebrovascular disorder, thrombophlebitis, migraine, porphyria, breast carcinoma and endometrial cancer. These resemble estrogen-class warnings and should be verified against the actual label.
- **Drug Interactions**: 35 interactions were identified, including 20 listed here. Most are Major, notably with estrogens and hormonal contraceptives (ethinylestradiol, estradiol, conjugated estrogens, norethisterone, drospirenone, etonogestrel, diethylstilbestrol), anti-inhibitor coagulant complex, Factor IX complex and carfilzomib. Moderate interactions include thrombolytics (alteplase, anistreplase). The main concern is additive thrombotic risk with hormonal and procoagulant agents.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no registered trials and only two general reviews that do not address amenorrhea. The mechanism (reducing bleeding) does not fit the disease (absence of menses), so the prediction is likely a network artefact. A more defensible direction would be heavy menstrual bleeding or menses suppression, rather than amenorrhea.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A clinical rationale for whether amenorrhea, rather than heavy menstrual bleeding or menses suppression, is the intended target
- Clinical studies or controlled data in the proposed use
- Assessment of thrombotic risk when combined with hormonal agents, as menses suppression often involves them

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyklokapron (tranexamic acid) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e89a7d9-4da4-42aa-b7f8-c602c24eefe5) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Tranexamic acid is an antifibrinolytic agent, and it is marketed in India with 20 valid li" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

