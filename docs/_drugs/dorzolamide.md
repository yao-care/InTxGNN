---
layout: default
title: Dorzolamide
parent: Model Prediction Only (L5)
nav_order: 285
evidence_level: L5
indication_count: 7
monitor_inn: "Dorzolamide"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "congestive heart failure", "acute pulmonary heart disease", "respiratory failure"]
last_modified_at: 2026-11-24
description: "Dorzolamide: predicted new indication hypotrichosis simplex of the scalp (evidence level L5). In India: at least 20 listed products"
---

# Dorzolamide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Dorzolamide: topical carbonic anhydrase inhibitor → hypotrichosis simplex of the scalp
{: .text-alpha }

## One-Sentence Summary

Dorzolamide is a topical carbonic anhydrase inhibitor sold as an eye drop. The TxGNN model predicts it may be relevant to **hypotrichosis simplex of the scalp**, a genetic hair-loss disorder. This prediction has **no clinical trials and no publications** behind it, so it rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dorzolamide: "Carbonic anhydrase (CA) is an enzyme found in many tissues of the body including the eye. It catalyzes the reversible reaction involving the hydration of carbon dioxide and the dehydration of carbonic acid. […] Dorzolamide hydrochloride ophthalmic solution contains dorzolamide hydrochloride, an inhibitor of human carbonic anhydrase II." ([DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea), label version 2026-11-14; accessed 2026-11-19.) Pharmacology records show that dorzolamide acts on carbonic anhydrase isoforms CA1, CA7, CA12 and CA14. As an eye drop, it is applied locally and has low systemic exposure.

No plausible link was identified between carbonic anhydrase inhibition and hypotrichosis simplex of the scalp. This is an inherited disorder of the hair follicle. The high score is most likely a pattern-matching artifact of the model, with no clinical or literature support. In its current form, the prediction is a hypothesis only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

Dorzolamide is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261201p-dorzolamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Dorzolamide is marketed in India, and the licences reviewed are all valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-dorzolamide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35284 | Cosopt Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 58413 | Dorzox Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 58797 | Dorsun Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 60834 | Dorzox T PF Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 60936 | Dorsenz Eye Drop | Packet of 5 ml Ophthalmic Solution | Valid |
| 61426 | Dorsenz-T Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 62272 | Dormide T Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 63099 | Dorz Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 63937 | Dorzoeye T Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 64940 | Doreye Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 65293 | Dorzina T Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 65793 | Dorzone-T Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 66394 | Doreye-T Eye Drop | Bottle of 5 ml Ophthalmic Solution | Valid |
| 73760 | Endor Plus Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 73821 | Endor Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 135248 | Monosopt Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 153024 | Nimtas T Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 189143 | Right Angle Eye Drop | Bottle of 3 ml Eye Drop | Valid |
| 222856 | Timovis-D Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 236858 | Vidroz T Eye Drop | Bottle of 5 ml Eye Drop | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All registered forms are ophthalmic (eye drops or ophthalmic solution). None is intended for scalp application.

---

<!-- review:begin in-lf-20261225-dorzolamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dorzolamide the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 5 ml Eye Drop | 9 |
| Pack and dosage form | packet of 5 ml Eye Drop | 7 |
| Pack and dosage form | bottle of 5 ml Ophthalmic Solution | 1 |
| Pack and dosage form | packet of 5 ml Ophthalmic Solution | 1 |
| Pack and dosage form | bottle of 3 ml Eye Drop | 1 |
| Pack and dosage form | bottle of 10 ml Eye Drop | 1 |
| Strength (first ingredient only, as recorded) | Dorzolamide (2% w/v) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dorzolamide-1 -->

## Safety Considerations

Package-insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for these.

The data does flag the following conditions for caution. This is not label text:
- Diabetes mellitus, diabetic ketoacidosis and hypoglycemia
- Myasthenia gravis and other neuromuscular junction diseases
- Hyperthyroidism, Graves disease and thyrotoxicosis
- Atrioventricular block
- Pulmonary emphysema and bronchial disease
- Anaphylaxis

Any move to scalp or other non-ophthalmic use would need a new safety assessment, including the extent of systemic absorption.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score (0.9995) but no supporting trials or publications, and no plausible mechanism links carbonic anhydrase inhibition to this inherited hair disorder. The evidence level is L5.

**To proceed, the following is needed:**
- Any preclinical or clinical study of dorzolamide in hair-follicle biology or hair-loss disorders
- A defined mechanistic hypothesis connecting carbonic anhydrase isoforms to hair follicle function
- Detailed mechanism-of-action data
- Package-insert warnings and contraindications
- A formulation and route assessment, since all current products are eye drops

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for dorzolamide is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |
| 2026-12-01 | "Dorzolamide is marketed in India, and the licences reviewed are all valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

