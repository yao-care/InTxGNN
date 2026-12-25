---
layout: default
title: Epinastine
parent: Model Prediction Only (L5)
nav_order: 313
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Epinastine: predicted new indication Rosacea conjunctivitis (evidence level L5). Approved use: Atopic conjunctivitis, papillary conjunctivitis, vernal conjunctivitis"
monitor_inn: "Epinastine"
predicted_indications: ["rosacea conjunctivitis", "allergic urticaria"]
---

# Epinastine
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

## Epinastine: From Allergic Conjunctivitis to Rosacea Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Epinastine is a topical antihistamine originally used to treat allergic conjunctivitis (atopic, papillary and vernal forms).
The TxGNN model predicts it may be effective for **Rosacea Conjunctivitis**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Atopic conjunctivitis, papillary conjunctivitis, vernal conjunctivitis |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for epinastine: "Epinastine is a topically active, direct H 1 -receptor antagonist and an inhibitor of the release of histamine from the mast cell. Epinastine is selective for the histamine H 1 -receptor and has affinity for the histamine H 2 -receptor." ([DailyMed: epinastine hydrochloride prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4ee45c-e58f-4b7c-b389-898f5c27f54d), label version 2025-03-22; accessed 2026-11-19.) Based on known information, epinastine is a topical H1 receptor antagonist with mast cell stabilising activity. Its efficacy in allergic conjunctivitis is established, and it may be mechanistically applicable to other inflammatory conditions of the ocular surface.

The link to rosacea conjunctivitis is only a partial fit. Epinastine could relieve itching and surface inflammation. However, ocular disease in rosacea is driven mainly by meibomian gland dysfunction, eyelid inflammation, and microbial or Demodex factors, rather than classic IgE-mediated histamine release. The very high model score (0.9957) therefore cannot be confirmed mechanistically at this stage.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for rosacea conjunctivitis.

For reference, the second-ranked prediction, allergic urticaria, has indirect literature on epinastine's antihistamine pharmacology (for example, [PMID 10442525](https://pubmed.ncbi.nlm.nih.gov/10442525/), a 1999 double-blind crossover study of histamine-induced wheal and flare suppression in healthy volunteers). This does not support the rosacea conjunctivitis prediction.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 73608 | Epitane Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 74323 | Estina Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 80560 | Eparto Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 189485 | Relestat Ophthalmic Solution | Packet of 5 ml Ophthalmic Solution | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, epinastine is recorded as ophthalmic products, so the route of administration is already suited to an ocular indication. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-epinastine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All four registrations are valid single-ingredient ophthalmic products, so the route of administration is already suited to an ocular indication." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-epinastine-1 -->

<!-- review:begin in-lf-20261225-epinastine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Epinastine the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | packet of 5 ml Eye Drop | 2 |
| Pack and dosage form | packet of 5 ml Ophthalmic Solution | 1 |
| Pack and dosage form | bottle of 5 ml Eye Drop | 1 |
| Strength (first ingredient only, as recorded) | Epinastine (0.05% w/v) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-epinastine-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score. No trials or literature were found, and the antihistamine mechanism fits rosacea-related ocular disease only partly. The drug is already marketed in India as an eye drop, which would ease any future study.

**To proceed, the following is needed:**
- A targeted literature and trial search on antihistamines or mast cell stabilisers in ocular rosacea and meibomian gland dysfunction
- Mechanism of action data to assess the biological link
- Package insert warnings and contraindications for the marketed Indian products, to complete safety screening
- Approved indication text for the Indian registrations
- If the hypothesis still looks credible, a small exploratory study that measures symptoms such as itching and eyelid inflammation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: epinastine hydrochloride prescribing information, Somerset Therapeutics, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4ee45c-e58f-4b7c-b389-898f5c27f54d) |
| 2026-12-01 | "All four registrations are valid single-ingredient ophthalmic products, so the route of ad" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

