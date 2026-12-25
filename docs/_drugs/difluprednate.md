---
layout: default
title: Difluprednate
parent: Model Prediction Only (L5)
nav_order: 267
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Difluprednate: predicted new indication Familial adrenal hypoplasia with absent pituitary luteinizing hormone (evidence level L5). Approved use: Postoperative ocular inflammation and pain, and anteri…"
monitor_inn: "Difluprednate"
predicted_indications: ["familial adrenal hypoplasia with absent pituitary luteinizing hormone", "seborrheic keratosis", "PAGOD syndrome", "vulvar inverted follicular keratosis", "adrenocortical insufficiency", "seborrheic dermatitis", "46,XY disorder of sex development", "necrobiosis lipoidica", "nephrotic syndrome", "iris disease"]
---

# Difluprednate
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

## Difluprednate: From Ocular Inflammation to Familial Adrenal Hypoplasia with Absent Pituitary Luteinizing Hormone
{: .text-alpha }

## One-Sentence Summary

Difluprednate is a topical ophthalmic corticosteroid, used to treat eye inflammation and pain after ocular surgery and anterior uveitis.
The TxGNN model predicts it may be effective for **familial adrenal hypoplasia with absent pituitary luteinizing hormone**, but **no clinical trials and no publications** currently support this prediction.
The prediction is a computational signal only and does not hold up on mechanistic review.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Postoperative ocular inflammation and pain, and anterior uveitis (based on pharmacology data; no approved indication text is recorded in the India licence entries) |
| Predicted New Indication | Familial adrenal hypoplasia with absent pituitary luteinizing hormone |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (19 of 19) – CDSCO approval status is not included in this data |
| Number of Listed Products | 19 (valid: 19) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for difluprednate: "Corticosteroids inhibit the inflammatory response to a variety of inciting agents and may delay or slow healing. They inhibit edema, fibrin deposition, capillary dilation, leukocyte migration, capillary proliferation, fibroblast proliferation, deposition of collagen, and scar formation associated with inflammation. […] Difluprednate is structurally similar to other corticosteroids." ([DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa), label version 2026-08-18; accessed 2026-11-19.) Based on known pharmacology, difluprednate is a synthetic glucocorticoid that acts as an agonist at the glucocorticoid receptor (NR3C1). A receptor binding assay reported a Ki of 0.78 nM. Its efficacy in ocular inflammation is established.

The prediction most likely comes from the link between the glucocorticoid class and adrenal disorders as learned by the TxGNN model (deep learning). However, this condition is a congenital developmental disorder. Its standard of care is hormone replacement, not anti-inflammatory steroid therapy. Difluprednate is a topical ocular product with no evidence of systemic exposure adequate for replacement. **No plausible mechanism supports a benefit**, so the high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

### Other Predicted Indications Reviewed

| Rank | Predicted Indication | Score | Evidence Level | Assessment |
|------|------|------|------|------|
| 2 | Seborrheic keratosis | 0.9996 | L5 | Benign growth, not inflammatory; steroids not an established treatment |
| 3 | PAGOD syndrome | 0.9993 | L5 | Ultra-rare malformation syndrome; no inflammatory target |
| 4 | Vulvar inverted follicular keratosis | 0.9992 | L5 | Benign lesion usually excised; no supporting data |
| 5 | Adrenocortical insufficiency | 0.9967 | L5 | Class link plausible, but ocular product gives no adequate systemic exposure; prolonged use may suppress the HPA axis |
| 6 | Seborrheic dermatitis | 0.9953 | L5 | Research question: topical steroids are established, but no difluprednate data and the emulsion is not made for skin |
| 7 | 46,XY disorder of sex development | 0.9947 | L5 | Genetic/endocrine disorder; glucocorticoid activity not relevant |
| 8 | Necrobiosis lipoidica | 0.9924 | L5 | Research question: class-level rationale only; skin atrophy risk |
| 9 | Nephrotic syndrome | 0.9921 | L5 | Systemic steroids are the appropriate option; topical ocular use would not reach relevant exposure |
| 10 | Iris disease | 0.9916 | L5 | Research question: plausible, but likely overlaps with existing labelled uses (anterior uveitis) |

## Clinical Trial Evidence

Currently no related clinical trials registered for the top predicted indication.

## Literature Evidence

Currently no related literature available for the top predicted indication.

For reference, the only publication found across the top ten predictions relates to iris disease (rank 10):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21182429](https://pubmed.ncbi.nlm.nih.gov/21182429/) | 2011 | Preclinical PK study (rabbit) | J Ocul Pharmacol Ther | Pharmacokinetic and pharmacodynamic features of difluprednate ophthalmic emulsion compared with other ophthalmic agents, using a glucocorticoid receptor-binding bioassay |

<!-- review:begin in-lt-20261225-difluprednate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Difluprednate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01939691](https://clinicaltrials.gov/study/NCT01939691) | Macular Edema Nepafenac vs. Difluprednate Uveitis Trial | Phase 4 | Terminated | 9 | Aravind Eye Hospital | 2018-09-12 – 2020-03-31 |
| [NCT04097730](https://clinicaltrials.gov/study/NCT04097730) | Steroids and Cross-linking for Ulcer Treatment | Phase 3 | Completed | 280 | Aravind Eye Care System | 2020-09-24 – 2024-09-18 |
| [NCT06271772](https://clinicaltrials.gov/study/NCT06271772) | Rose Bengal Electromagnetic Activation With Green Light for Infection Reduction II | Phase 3 | Active Not Recruiting | 60 | Aravind Eye Care System | 2024-07-01 – 2027-02-28 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-difluprednate-1 -->

## India Market Information

In the Indian Medicine Dataset, difluprednate is recorded as ophthalmic products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not recorded for these entries.

<!-- review:begin in-lic-20261106-difluprednate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 19 registrations are valid single-ingredient ophthalmic products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-difluprednate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 32290 | Baklot Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 58873 | Diflucor Eye Drops | Packet of 5 ml Ophthalmic Emulsion | Valid |
| 60262 | Duronet Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 61843 | Diflusap Eye Drop | Bottle of 5 ml Ophthalmic Emulsion | Valid |
| 61872 | Dfrot Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 62966 | Difpru Ophthalmic Emulsion | Bottle of 5 ml Ophthalmic Emulsion | Valid |
| 64561 | Dypred Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 66715 | Diflusenz 0.05% Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 68265 | Diflucare 0.05% Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 73257 | Enpred Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 84886 | Flupred 0.05% Eye Drop | Packet of 5 ml Ophthalmic Emulsion | Valid |
| 89156 | Flurocart 0.05% Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 97527 | Gatilox DF Eye Drop | Bottle of 5 ml Ophthalmic Emulsion | Valid |
| 162749 | Optipred Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 176619 | Prednate Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 231299 | Uvefrost Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 235614 | Visipred 0.05% Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 239222 | Viflunate 0.05% Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 240322 | Visodf 0.05% Eye Drop | Bottle of 5 ml Eye Drop | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-difluprednate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Difluprednate the data hold 19 product entries; entries not marked as discontinued: 19; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | packet of 5 ml Eye Drop | 8 |
| Pack and dosage form | bottle of 5 ml Eye Drop | 6 |
| Pack and dosage form | bottle of 5 ml Ophthalmic Emulsion | 3 |
| Pack and dosage form | packet of 5 ml Ophthalmic Emulsion | 2 |
| Strength (first ingredient only, as recorded) | Difluprednate (0.05% w/v) | 17 |
| Strength (first ingredient only, as recorded) | Difluprednate (0.5mg) | 1 |
| Strength (first ingredient only, as recorded) | Difluprednate (0.05% w/w) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 19 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-difluprednate-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text):** The TxGNN knowledge graph lists contraindication links with ocular hypertension, herpes simplex virus keratitis, ocular tuberculosis and mycotic corneal ulcer. These should be verified against the official package insert.
- **Drug Interactions:** The only interaction record is a pharmacological one: difluprednate acts on the glucocorticoid receptor (NR3C1) as an agonist. No drug-drug interactions are listed.
- **Systemic effects:** Prolonged topical ocular steroid use can suppress the HPA axis. This is a safety concern for adrenal-related indications, not a benefit.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction has no clinical or literature support and no plausible mechanism. It is a congenital developmental disorder treated with replacement therapy, and a topical ocular steroid would not provide adequate systemic exposure. The evidence level is L5 (model prediction only).

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator or manufacturer websites
- Detailed mechanism of action data (for example, via DrugBank)
- Approved indication text for the India registrations
- For any future repurposing work, redirect attention to the lower-ranked "Research Question" candidates (seborrheic dermatitis, necrobiosis lipoidica, iris disease). These would need difluprednate-specific data and a suitable formulation and route, since the current products are ophthalmic only.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled dataset" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Durezol (difluprednate) prescribing information, Sandoz Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea520a27-f569-4b31-8bad-a25ad54b2caa) |
| 2026-12-25 | Registration facts for India (counted over 19 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

