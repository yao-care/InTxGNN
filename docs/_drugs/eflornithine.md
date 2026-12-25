---
layout: default
title: Eflornithine
parent: Model Prediction Only (L5)
nav_order: 299
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Eflornithine"
predicted_indications: ["esotropia", "neurotrophic keratopathy"]
description: "Eflornithine: predicted new indication Esotropia (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Eflornithine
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

## Eflornithine: Esotropia
{: .text-alpha }

## One-Sentence Summary

Eflornithine was originally used to treat human African trypanosomiasis (sleeping sickness), and in India it is marketed as a topical cream.
The TxGNN model predicts it may be effective for **esotropia**, but **no clinical trials and no publications** currently support this prediction, so it is a model-only signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Esotropia |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eflornithine: "Eflornithine is an irreversible inhibitor of the enzyme ornithine decarboxylase (ODC), the first and rate-limiting enzyme in the biosynthesis of polyamines and a transcriptional target of MYCN. Polyamines are involved in differentiation and proliferation of mammalian cells and are important for neoplastic transformation." ([DailyMed: Iwilfin (eflornithine hydrochloride) prescribing information, USWM, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6716d8cc-66e6-4cee-935c-ccb85ed984f5), label version 2026-03-26; accessed 2026-11-19.) Based on known information, eflornithine irreversibly inhibits ornithine decarboxylase (ODC), the first step of polyamine biosynthesis. This is how it acts against African trypanosomes, and it is the target the pharmacology data lists for the drug.

The link to esotropia is weak. Esotropia is an ocular alignment disorder tied to neuromuscular and visual-development factors. No established connection exists between polyamine depletion and its pathophysiology. The high score (0.9985) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It has no clinical or literature support, so the prediction should be treated as a hypothesis, not a finding.

Other predicted indications in the same list have better biological grounding. Bovine trypanosomiasis, for example, uses the same ODC-inhibition mechanism as the original indication. It is covered under "Other Predictions Worth Noting" below.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for esotropia.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72374 | Eflora Cream | Tube of 15 gm Cream | Valid |
| 72444 | Elyn Cream | Tube of 15 gm Cream | Valid |
| 73041 | Efnithin 13.9% Cream | Tube of 10 gm Cream | Valid |
| 74174 | Eflocare Cream | Tube of 10 gm Cream | Valid |
| 74214 | Eflite 13.9% Cream | Tube of 15 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, eflornithine is recorded as topical creams. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The available injectable and oral uses of eflornithine are not represented among the Indian registrations in the data. Reference sources describe the topical use as treatment of facial hirsutism.

<!-- review:begin in-lic-20261201s-eflornithine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient topical creams." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-eflornithine-1 -->

<!-- review:begin in-lf-20261225-eflornithine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Eflornithine the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 15 gm Cream | 3 |
| Pack and dosage form | tube of 10 gm Cream | 2 |
| Strength (first ingredient only, as recorded) | Eflornithine (13.9% w/w) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-eflornithine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals**: The knowledge graph links eflornithine to exanthem (rash) and dermatitis as contraindication-type associations. These come from graph relationships, not from label text, and should be verified against the package insert.
- **Drug Interactions**: One pharmacology entry was found: the drug's target, ornithine decarboxylase (ODC1, human). This is a target relationship, not a drug-drug interaction with a graded severity.

Please refer to the package insert for further safety information, including warnings and contraindications.

## Other Predictions Worth Noting

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|
| Neurotrophic keratopathy | 0.9938 | L5 | Speculative. ODC inhibition might impair corneal epithelial repair. |

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The esotropia prediction rests only on a model score, with no trials, no literature, and no plausible mechanistic link to polyamine depletion. The Indian marketed products are topical creams, and route compatibility with an ocular alignment disorder has not been established.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian products, which are currently missing and block safety screening
- Detailed mechanism of action data for eflornithine
- A literature and trial search that targets esotropia specifically, and a mechanistic hypothesis if any signal is found
- A route and formulation assessment against the topical products actually marketed
- If a lead is wanted from this candidate list, evaluate bovine trypanosomiasis (the only candidate with a mechanistic rationale and related literature) as a veterinary research question

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Iwilfin (eflornithine hydrochloride) prescribing information, USWM, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6716d8cc-66e6-4cee-935c-ccb85ed984f5) |
| 2026-12-01 | "All five registrations are valid single-ingredient topical creams." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

