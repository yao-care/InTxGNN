---
layout: default
title: Latanoprost
parent: Model Prediction Only (L5)
nav_order: 473
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Latanoprost"
predicted_indications: ["visceral calciphylaxis", "hypotrichosis simplex of the scalp", "arterial thoracic outlet syndrome", "venous thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "congenital hypotrichosis milia", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis"]
description: "Latanoprost: predicted new indication Visceral calciphylaxis (evidence level L5). In India: 20 listed products (20 not discontinued)"
---

# Latanoprost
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

## Latanoprost: Visceral calciphylaxis
{: .text-alpha }

## One-Sentence Summary

Latanoprost is a prostaglandin eye drop originally used to treat open-angle glaucoma and ocular hypertension.
but currently **no clinical trials** and **no publications** support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Visceral calciphylaxis |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (20 of 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | 20 (valid: 20) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for latanoprost: "Latanoprost is a prostaglandin F 2α analogue that is believed to reduce the intraocular pressure (IOP) by increasing the outflow of aqueous humor. Studies in animals and man suggest that the main mechanism of action is increased uveoscleral outflow." ([DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded), label version 2025-12-18; accessed 2026-11-19.) Based on known pharmacology, latanoprost is a prostaglandin F2-alpha analogue that lowers intraocular pressure by increasing uveoscleral outflow. Its efficacy in open-angle glaucoma is established, so a mechanistic overlap with other glaucomas is plausible.

However, primary hereditary glaucoma (for example, primary congenital glaucoma) is typically driven by developmental abnormalities of the trabecular meshwork and anterior chamber angle, and it often requires surgery.

**Other predicted candidates.** The model also ranked nine other conditions. Most have no clear mechanistic link (for example, visceral calciphylaxis, the three thoracic outlet syndromes, angiodysplasia of the stomach, blue toe syndrome and lymphangiectasis). The most mechanistically credible one is **hypotrichosis simplex of the scalp** (score 0.9981), because prostaglandin F2-alpha analogues are known to prolong the hair growth phase and stimulate eyelash growth. This is class-level reasoning only, and no supporting trials or literature were found. Congenital hypotrichosis milia (0.9971) is a similar but more speculative case.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1814 | Auroprost-RT Eye Drop | Packet of 2.5 ml Eye Drop | Valid |
| 60146 | DavaIndia Latanoprost 0.005% Eye Drop | Bottle of 2.5 ml Eye Drop | Valid |
| 76717 | Eldiprost 0.005% Eye Drop | Bottle of 2.5 ml Eye Drop | Valid |
| 108470 | Ioprost Eye Drop | Packet of 1 ml Eye Drop | Valid |
| 108945 | Ioptame Eye Drop | Packet of 2.5 ml Eye Drop | Valid |
| 120991 | Latoprost RT BKC Free Eye Drop | Packet of 2.5 ml Eye Drop | Valid |
| 121113 | Latoprost Eye Drop | Packet of 2.5 ml Ophthalmic Solution | Valid |
| 121637 | Latina RT Eye Drop | Packet of 2.5 ml Eye Drop | Valid |
| 121650 | Latobest Eye Drop | Bottle of 2.5 ml Ophthalmic Solution | Valid |
| 121652 | Lacoma PF Eye Drop BAK Free | Bottle of 2.5 ml Eye Drop | Valid |
| 122947 | Lacoma Eye Drop | Packet of 1 ml Eye Drop | Valid |
| 123249 | Latodrops 0.005% Eye Drop | Packet of 3 ml Eye Drop | Valid |
| 123447 | Laprost Eye Drop | Packet of 3 ml Ophthalmic Solution | Valid |
| 123959 | Latofix Eye Drop | Bottle of 2.5 ml Ophthalmic Solution | Valid |
| 125768 | Latochek Eye Drop | Packet of 1 ml Eye Drop | Valid |
| 126524 | Last Time Eye Drop | Bottle of 2.5 ml Eye Drop | Valid |
| 126889 | L Prost 0.005% Eye Drop | Bottle of 2.5 ml Eye Drop | Valid |
| 127098 | Latrost 0.005% Eye Drop | Bottle of 2.5 ml Eye Drop | Valid |
| 127735 | Latochek 5mg Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 243783 | Xalatan Eye Drop | Packet of 2.5 ml Eye Drop | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, latanoprost is recorded as eye drops and ophthalmic solutions. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-latanoprost-1 -->

> **Review correction (2026-12-01)**: Originally stated: "A total of 20 valid single-ingredient registrations exist. All are ophthalmic eye drops or ophthalmic solutions." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-latanoprost-1 -->

## Safety Considerations

- **Conditions flagged as contraindication-related in the knowledge graph**: uveitis, iris disease, ciliary body disease, panuveitis, macular retinal edema, cystoid macular edema, iritis, conjunctivitis (including acute contagious conjunctivitis). These come from drug-disease relationship data, not from label text, and should be verified against the package insert.
- **Drug Interactions**: 121 potential interactions are recorded, but none has a severity level assigned. Examples include calcitriol, glimepiride, doxycycline, atropine, triamcinolone, prednisone, simvastatin and metformin. Given the low systemic exposure of topical ophthalmic use, their clinical relevance is unclear.

Please refer to the package insert for warnings and formal contraindications, as label information was not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no clinical trials or literature behind it (Evidence Level L5). The biology of hereditary glaucoma, which is usually developmental and surgical, differs from that of the approved indication.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory source (a blocking gap for safety screening)
- Detailed mechanism of action data (for example, from DrugBank)
- A literature and trial search specific to latanoprost in primary hereditary or congenital glaucoma
- If pursuing a non-glaucoma direction, a focused evaluation of hypotrichosis (hair or lash growth) as the most mechanistically plausible alternative

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xelpros (latanoprost) prescribing information, Sun Pharmaceutical Industries, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34ad5cf6-4df0-4104-bddd-4c7631133ded) |
| 2026-12-01 | "A total of 20 valid single-ingredient registrations exist. All are ophthalmic eye drops or" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

