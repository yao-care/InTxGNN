---
layout: default
title: Nicergoline
parent: Model Prediction Only (L5)
nav_order: 591
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Nicergoline"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "benign prostatic hyperplasia (disease)", "isolated genetic hair shaft abnormality", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder"]
description: "Nicergoline: predicted new indication Hypertrichosis (disease) (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Nicergoline
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Nicergoline: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Nicergoline is an ergot-derived vasodilator and alpha-1 adrenergic antagonist marketed in India as tablets. The India license records compiled for this report do not list an approved indication.
Among the eight predicted indications, only **migraine disorder** has supporting literature (**6 publications, 0 registered trials**, mostly preclinical).

<!-- review:begin in-lic-20261124b-nicergoline-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Nicergoline is an ergot-derived vasodilator and alpha-1 adrenergic antagonist marketed in India as single-ingredient tablets." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-nicergoline-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 (hypertrichosis); L4 (migraine disorder) |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold (hypertrichosis); migraine flagged as a research question |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available from the data compiled for this report. Based on known pharmacology, nicergoline is an ergot derivative with vasodilating, alpha-1 adrenergic blocking and serotonin-modulating properties.

**Hypertrichosis (rank 1):** No plausible mechanistic path from nicergoline to hair growth regulation is evident. The same applies to the related predictions (Ambras-type congenital hypertrichosis, isolated genetic hair shaft abnormality), which are genetic conditions that a vasoactive drug is unlikely to correct.

**Other low-plausibility predictions:** Malformation syndromes (odontal/periodontal, Dandy-Walker) are structural developmental conditions, and nephrogenic syndrome of inappropriate antidiuresis arises from vasopressin V2 receptor signalling. None has a link to nicergoline's pharmacology in the data supplied.

**Benign prostatic hyperplasia (rank 5):** Alpha-1 blockade is the mechanism of established BPH drugs such as tamsulosin, so the rationale is plausible. However, no evidence was supplied, and uroselectivity and blood-pressure effects would need to be compared with existing alternatives.

**Migraine (rank 8):** This is the most coherent candidate. Nicergoline's vasoactive, alpha-blocking and serotonergic properties fit migraine pathophysiology. Preclinical work shows effects on cerebrovascular resistance, 5-HT-induced vasoconstriction and serotonin transport in rat brain synaptosomes.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for any of the predicted indications.

---

## Literature Evidence

The literature below relates to migraine disorder, the only predicted indication with publications. No literature was available for the other seven predictions.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [6385484](https://pubmed.ncbi.nlm.nih.gov/6385484/) | 1984 | Clinical report (design unclear) | Wiadomosci Lekarskie | Describes use of nicergoline (Sermion) in migraine treatment; no abstract available, apparently uncontrolled |
| [2622296](https://pubmed.ncbi.nlm.nih.gov/2622296/) | 1989 | Preclinical | Methods Find Exp Clin Pharmacol | Nicergoline reduced cerebrovascular resistance and affected 5-HT-induced vessel constriction and 5-HT transport in rat brain synaptosomes in migraine-related models |
| [2625145](https://pubmed.ncbi.nlm.nih.gov/2625145/) | 1989 | Preclinical (animal) | Farmakol Toksikol | Nicergoline and methysergide competitively inhibited serotonin uptake in rat brain synaptosomes |
| [8374139](https://pubmed.ncbi.nlm.nih.gov/8374139/) | 1993 | Preclinical/mechanistic | Biull Eksp Biol Med | Compared the effect of antimigraine drugs, including nicergoline, on serotonin transport in platelets |
| [12924226](https://pubmed.ncbi.nlm.nih.gov/12924226/) | 2003 | Preclinical/mechanistic | Eksp Klin Farmakol | Compared the antiserotonin cerebrovascular effects of tropoxin with other antimigraine drugs |
| [2684591](https://pubmed.ncbi.nlm.nih.gov/2684591/) | 1989 | Review (flunarizine, not nicergoline-specific) | Drugs | Review of flunarizine as migraine prophylaxis; indirect context only |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35705 | Cholergol Tablet | Strip of 10 tablets | Valid |
| 150520 | Nicerbium Tablet | Strip of 10 tablets | Valid |
| 151877 | Nicer 30mg Tablet | Strip of 10 tablets | Valid |
| 154136 | Nicerwin V Tablet | Strip of 10 tablets | Valid |
| 200864 | Sermion 30mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, nicergoline is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-nicergoline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five licences are valid single-ingredient oral products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-nicergoline-1 -->

---

<!-- review:begin in-lf-20261225-nicergoline-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Nicergoline the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 5 |
| Strength (first ingredient only, as recorded) | Nicergoline (30mg) | 4 |
| Strength (first ingredient only, as recorded) | Nicergoline (5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-nicergoline-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold** (for hypertrichosis and the other six non-migraine predictions). Migraine disorder is flagged as a research question rather than a Go.

**Rationale:**
- The top-ranked prediction has no clinical or literature support and no plausible mechanism, so the score is likely a TxGNN model (deep learning) artefact.
- Migraine has a coherent mechanism, but its evidence is mostly preclinical, with one old, low-grade clinical report. BPH is mechanistically plausible but entirely unsupported by evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator, which are required before any safety screening
- Approved indication text for the India licences, to establish the original indication
- Mechanism of action data for nicergoline (for example, from DrugBank)
- For migraine: a systematic search for controlled clinical trials of nicergoline, and comparison with established prophylaxis options
- For BPH: a literature search and a comparison of alpha-1 selectivity and blood-pressure effects against existing alpha-blockers

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Removed: "single-ingredient" | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

