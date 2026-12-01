---
layout: default
title: Leflunomide
parent: Model Prediction Only (L5)
nav_order: 475
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Leflunomide"
predicted_indications: ["brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome"]
description: "Leflunomide: predicted new indication Brachydactyly-syndactyly syndrome (evidence level L5). In India: at least 20 listed products"
---

# Leflunomide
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

## Leflunomide: Brachydactyly-syndactyly syndrome
{: .text-alpha }

## One-Sentence Summary

Leflunomide is an oral immunomodulatory drug originally used to treat rheumatoid arthritis and psoriatic arthritis.
The TxGNN model predicts it may be effective for **brachydactyly-syndactyly syndrome**, a rare congenital limb malformation.
However, there are currently **0 clinical trials** and **0 publications** supporting this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Brachydactyly-syndactyly syndrome |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for leflunomide: "Leflunomide is an isoxazole immunomodulatory agent that inhibits dihydroorotate dehydrogenase (a mitochondrial enzyme involved in de novo pyrimidine synthesis) and has antiproliferative activity. Several in vivo and in vitro experimental models have demonstrated an anti-inflammatory effect." ([DailyMed: Arava (leflunomide) prescribing information, sanofi-aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=320f63f2-fac3-4aee-aff8-85724e00ef52), label version 2025-06-04; accessed 2026-11-19.) Based on generally known pharmacology, leflunomide inhibits dihydroorotate dehydrogenase (DHODH). This blocks de novo pyrimidine synthesis and limits the proliferation of activated lymphocytes, which explains its benefit in rheumatoid and psoriatic arthritis.

A mechanistic link between these autoimmune joint diseases and a congenital limb malformation is not evident. A speculative route could run through shared developmental pathways, such as pyrimidine metabolism, cell proliferation, or limb-bud signalling. Nothing in the available data supports this. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

There is also a safety concern. DHODH inhibition is associated with teratogenicity, and leflunomide is contraindicated in pregnancy. This makes use in a developmental disorder counterintuitive. The prediction should be treated as a hypothesis-generating signal only.

A second prediction, colobomatous microphthalmia-rhizomelic dysplasia syndrome (score 0.9993), is in the same position. It has no trials or literature and no clear mechanistic rationale, and the same teratogenicity caution applies.

## India Market Information

Leflunomide is widely marketed in India as a single-ingredient oral tablet. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available for any of them.

<!-- review:begin in-lic-20261201p-leflunomide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid registrations and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-leflunomide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 18018 | Albumide 10mg Tablet | Strip of 10 tablets | Valid |
| 36008 | Cleft 20 Tablet | Strip of 10 tablets | Valid |
| 59648 | DM Lef 10mg Tablet | Strip of 10 tablets | Valid |
| 67246 | DavaIndia Leflunomide 10mg Tablet | Strip of 10 tablets | Valid |
| 101102 | Gatolef 10mg Tablet | Strip of 10 tablets | Valid |
| 110466 | Immulef 20 Tablet | Strip of 10 tablets | Valid |
| 122183 | Lefuma 10mg Tablet | Strip of 10 tablets | Valid |
| 124036 | Lefron 10 Tablet | Strip of 10 tablets | Valid |
| 124048 | Lefnol 20mg Tablet | Strip of 10 tablets | Valid |
| 124705 | Leflu 20mg Tablet | Strip of 10 tablets | Valid |
| 125008 | Lefnol 10mg Tablet | Strip of 10 tablets | Valid |
| 125771 | Lefno 5mg Tablet | Strip of 10 tablets | Valid |
| 126680 | Leflunova 20mg Tablet | Strip of 10 tablets | Valid |
| 127131 | Lefumax 20mg Tablet | Strip of 10 tablets | Valid |
| 127594 | Lefmed 10mg Tablet | Strip of 10 tablets | Valid |
| 129188 | Lefunid 10mg Tablet | Strip of 10 tablets | Valid |
| 129264 | Lefunid 20mg Tablet | Strip of 10 tablets | Valid |
| 130117 | Lefde 20mg Tablet | Strip of 10 tablets | Valid |
| 131085 | Leflodol 100mg Tablet | Strip of 10 tablets | Valid |
| 131549 | Lefrhum 20 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: The drug-disease contraindication links in the knowledge graph include:
  - Liver: liver failure, liver disease, gallbladder disease, chronic hepatitis B and C virus infection.
  - Kidney: kidney disease.
  - Blood: neutropenia (including congenital forms), agranulocytosis, thrombocytopenia, anaemia, pancytopenia.
  - Lung: interstitial lung disease.
  - Nerves: peripheral neuropathy.
  - Infection: pneumocystosis, aspergillosis.
- **Pregnancy**: Leflunomide is known to be teratogenic and contraindicated in pregnancy. This is especially relevant for the predicted developmental-disorder indications.
- **Drug Interactions**: 677 interactions were recorded. Major-level examples include:
  - Corticosteroids: hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide.
  - Antidiabetics: pioglitazone, acarbose.
  - Antibiotics: clarithromycin, minocycline.
  - Others: acetylsalicylic acid, bupropion, naltrexone, oxandrolone, oxymetholone, chenodeoxycholic acid.

  Moderate-level examples include metronidazole, chlorpropamide and acetohexamide.

Package insert warnings were not available for this report. Please refer to the package insert for the full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score (L5). No clinical trials or literature support it, and the mechanistic link to a congenital limb malformation is unclear. The drug's teratogenic risk adds a serious safety concern for a developmental-disorder indication.

**To proceed, the following is needed:**
- Independent mechanistic validation, such as the genes or pathways that might link the drug to the prediction and any preclinical model evidence
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India licence documents
- A literature and trial search specific to the predicted rare syndromes
- A teratogenicity risk assessment for any developmental-disorder indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Arava (leflunomide) prescribing information, sanofi-aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=320f63f2-fac3-4aee-aff8-85724e00ef52) |
| 2026-12-01 | "There are 20 valid registrations and none cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

