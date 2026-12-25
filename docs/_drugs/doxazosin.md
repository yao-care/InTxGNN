---
layout: default
title: Doxazosin
parent: Moderate Evidence (L3-L4)
nav_order: 287
evidence_level: L4
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Doxazosin"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
description: "Doxazosin: predicted new indication Migraine disorder (evidence level L4). In India: 8 listed products (8 not discontinued)"
---

# Doxazosin
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **2** 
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

## Doxazosin: Migraine disorder
{: .text-alpha }

## One-Sentence Summary

Doxazosin is an alpha-1 adrenergic blocker originally used to treat hypertension and benign prostatic hyperplasia.
The TxGNN model predicts it may be effective for **migraine disorder**, but the supporting evidence is thin: **no registered clinical trials** and only **1 publication** (a small case series from 1997).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L4 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for doxazosin: "Benign Prostatic Hyperplasia (BPH) The symptoms associated with benign prostatic hyperplasia (BPH), such as urinary frequency, nocturia, weak stream, hesitancy, and incomplete emptying are related to two components, anatomical (static) and functional (dynamic). The static component is related to an increase in prostate size caused, in part, by a proliferation of smooth muscle cells in the prostatic stroma. […] Studies in normal human subjects have shown that doxazosin competitively antagonized the pressor effects of phenylephrine (an alpha 1 agonist) and the systolic pressor effect of norepinephrine." ([DailyMed: Cardura (doxazosin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5e1f5e49-2da1-43ab-9795-228a8bcc5a82), label version 2023-10-15; accessed 2026-11-19.) Based on general knowledge of the drug class, doxazosin is an alpha-1 adrenergic antagonist. Its efficacy in hypertension and benign prostatic hyperplasia is established, and it acts by relaxing vascular and prostatic smooth muscle.

Adrenergic signaling influences cerebrovascular tone and sympathetic activity, both plausibly involved in migraine. Other adrenergic-modulating drugs, such as propranolol and clonidine, have been used for migraine prophylaxis. This gives a plausible but indirect rationale for the prediction.

The very high TxGNN score is a computational prediction only and is not clinical evidence. The mechanistic link here rests on general class knowledge rather than on supplied mechanism data.

A second predicted indication, **migraine with brainstem aura** (score 0.9919), has no direct clinical or literature support. Its score likely reflects its close relationship to migraine disorder rather than independent evidence, so it remains prediction-only (L5, Hold).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9074296](https://pubmed.ncbi.nlm.nih.gov/9074296/) | 1997 | Review (small case series) | Headache | Ten migraine patients in a general neurology practice received terazosin or doxazosin. Migraine frequency and/or severity decreased in all but one patient, but five discontinued because of side effects. No serious adverse reactions were reported. |

This is a very small, uncontrolled report and cannot establish efficacy.

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 59845 | Doxacard 4 Tablet | Strip of 10 tablets | Valid |
| 60620 | Doxacard 2 Tablet | Strip of 10 tablets | Valid |
| 61252 | Doxacard 1 Tablet | Strip of 10 tablets | Valid |
| 61421 | Duracard 2mg Tablet | Strip of 10 tablets | Valid |
| 64626 | Doxapress 2mg Tablet | Strip of 10 tablets | Valid |
| 64744 | Duracard 4mg Tablet | Strip of 10 tablets | Valid |
| 66014 | Doxapress 1mg Tablet | Strip of 10 tablets | Valid |
| 217969 | Tendura Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, doxazosin is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-doxazosin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight valid single-ingredient registrations exist in total, all oral tablets, with none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-doxazosin-1 -->

---

<!-- review:begin in-lf-20261225-doxazosin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Doxazosin the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Strength (first ingredient only, as recorded) | Doxazosin (2mg) | 4 |
| Strength (first ingredient only, as recorded) | Doxazosin (4mg) | 2 |
| Strength (first ingredient only, as recorded) | Doxazosin (1mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-doxazosin-1 -->

## Safety Considerations

- **Disease-level contraindication signals (knowledge graph, not label text):** multiple system atrophy, postural orthostatic tachycardia syndrome, orthostatic hypotension, hypotensive disorder, liver failure, liver disease, gallbladder disease, pyloric stenosis, intestinal obstruction, priapism, and intraoperative floppy iris syndrome.
- **Drug Interactions:** 185 interactions were identified in total. Moderate-level interactions include:
  - Corticosteroids: hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone
  - SGLT2 inhibitors: canagliflozin, dapagliflozin, empagliflozin, ertugliflozin
  - Opioids: morphine, opium
  - Cannabinoids: dronabinol, nabilone
  - Others: bupropion, clarithromycin

  Interactions with calcitriol, clotrimazole, and cimetidine are of unknown severity.

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for full safety information.

The orthostatic hypotension and hypotension signals are especially relevant for a migraine population. The 1997 case series also reported that half of the patients stopped treatment because of side effects.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible but rests on a very high model score, a single small uncontrolled case series, and no registered clinical trials. This is not enough to justify moving forward.

**To proceed, the following is needed:**
- Mechanism of action data for doxazosin, to strengthen the link to migraine
- Package insert warnings and contraindications from the India regulator, to complete safety screening
- Controlled clinical evidence (at least a well-designed Phase 2 trial) of doxazosin for migraine prophylaxis
- A tolerability and hypotension risk assessment in migraine patients, given the side-effect discontinuations in the early report
- Independent evidence for migraine with brainstem aura, if that subtype is to be pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cardura (doxazosin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5e1f5e49-2da1-43ab-9795-228a8bcc5a82) |
| 2026-12-01 | "Eight valid single-ingredient registrations exist in total, all oral tablets, with none ca" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

