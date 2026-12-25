---
layout: default
title: Dexketoprofen
parent: Model Prediction Only (L5)
nav_order: 252
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dexketoprofen: predicted new indication Tendinitis (evidence level L5). Approved use: Not specified in the data compiled for this report"
monitor_inn: "Dexketoprofen"
predicted_indications: ["tendinitis", "fibromyalgia", "myositis fibrosa", "idiopathic granulomatous myositis", "rheumatoid arthritis", "migraine disorder", "headache disorder", "migraine with brainstem aura", "exostosis", "congenital hypotrichosis milia"]
---

# Dexketoprofen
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

## Dexketoprofen: From Pain Relief to Tendinitis
{: .text-alpha }

## One-Sentence Summary

Dexketoprofen is a non-steroidal anti-inflammatory drug (NSAID) that is marketed in India as tablets, injections and a topical gel.
The TxGNN model predicts it may be effective for **migraine disorder** (the top-ranked prediction, tendinitis, has only indirect evidence), with **5 clinical trials** and **more than 20 publications** supporting this direction, including placebo-controlled randomized trials and a meta-analysis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the data compiled for this report (the approved indication text of the India licences is blank) |
| Predicted New Indication | Migraine disorder (the strongest-evidence prediction; the first-ranked prediction by TxGNN is tendinitis) |
| TxGNN Prediction Score | 0.9987 (migraine disorder); 0.9990 (tendinitis) |
| Evidence Level | L5 (with caveats: the trials are Phase 4 or N/A rather than Phase 3, and are mostly emergency department studies) |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Proceed with Guardrails |

Note: The top-ranked prediction, tendinitis (score 0.9990), has only one indirect study (L4, Hold). This report focuses on migraine disorder, the prediction with the strongest supporting evidence.

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of dexketoprofen as: Cyclooxygenase inhibitor ([ChEMBL CHEMBL75435 (dexketoprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL75435), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, dexketoprofen is an NSAID that inhibits cyclo-oxygenase (COX-1 and COX-2), thereby reducing prostaglandin production, inflammation and pain. Its analgesic efficacy is well established, and mechanistically it may be applicable to migraine.

Prostaglandin-mediated neurogenic inflammation and sensitization of pain pathways contribute to migraine attacks, so COX inhibition is biologically plausible. Dexketoprofen has been tested directly in acute migraine, including placebo-controlled trials, a meta-analysis, and combination studies with the triptan frovatriptan.

The same trial set also supports a broader "headache disorder" prediction, but the evidence is strongest for migraine specifically. Migraine with brainstem aura (a migraine subtype) is supported only by extrapolation from general migraine studies.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02159547](https://clinicaltrials.gov/study/NCT02159547) | Phase 4 | Completed | 224 | IV dexketoprofen vs placebo in migraine attack in the emergency department |
| [NCT04252521](https://clinicaltrials.gov/study/NCT04252521) | N/A | Completed | 150 | IV metoclopramide vs dexketoprofen trometamol vs combination in acute migraine; randomized, double-blind |
| [NCT04533568](https://clinicaltrials.gov/study/NCT04533568) | Phase 4 | Completed | 160 | IV ibuprofen vs IV dexketoprofen for migraine headache in the emergency department |
| [NCT01730326](https://clinicaltrials.gov/study/NCT01730326) | Phase 4 | Completed | 200 | IV dexketoprofen vs paracetamol for headache in acute migraine attack |
| [NCT04372264](https://clinicaltrials.gov/study/NCT04372264) | Phase 4 | Unknown | 210 | IV paracetamol vs dexketoprofen vs ibuprofen on pain score (VAS) in acute migraine; double-blind |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31725614](https://pubmed.ncbi.nlm.nih.gov/31725614/) | 2019 | Meta-analysis | Medicine | Meta-analysis of randomized studies of dexketoprofen vs placebo for pain control in migraine attack |
| [25944813](https://pubmed.ncbi.nlm.nih.gov/25944813/) | 2016 | RCT | Cephalalgia | IV dexketoprofen vs placebo for aborting migraine in the emergency department |
| [24412801](https://pubmed.ncbi.nlm.nih.gov/24412801/) | 2014 | RCT (Phase II) | The Journal of Pain | Dexketoprofen trometamol 25 mg and 50 mg vs placebo in 93 patients; crossover dose-optimization study |
| [32359776](https://pubmed.ncbi.nlm.nih.gov/32359776/) | 2020 | RCT | Am J Emerg Med | IV metoclopramide vs dexketoprofen vs combination in acute migraine |
| [24394884](https://pubmed.ncbi.nlm.nih.gov/24394884/) | 2014 | RCT | Emerg Med J | IV paracetamol vs dexketoprofen in acute migraine in the emergency department |
| [24363238](https://pubmed.ncbi.nlm.nih.gov/24363238/) | 2014 | RCT | Cephalalgia | Frovatriptan plus dexketoprofen vs frovatriptan alone in migraine with or without aura |
| [25056381](https://pubmed.ncbi.nlm.nih.gov/25056381/) | 2014 | RCT | Expert Rev Neurother | Efficacy and tolerability of frovatriptan and dexketoprofen in acute migraine |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Guideline | Headache | American Headache Society 2025 update on parenteral treatments for migraine in the emergency department |
| [37291500](https://pubmed.ncbi.nlm.nih.gov/37291500/) | 2023 | Meta-analysis | BMC Neurology | Network meta-analysis of metoclopramide vs other anti-migraine drugs |
| [30744914](https://pubmed.ncbi.nlm.nih.gov/30744914/) | 2019 | RCT | Am J Emerg Med | IV dexketoprofen vs paracetamol in non-traumatic musculoskeletal pain (indirect evidence for the tendinitis prediction) |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 66672 | Deket-P 25mg/325mg Tablet | Strip of 10 tablets | Valid |
| 107911 | Infen P Tablet | Strip of 10 tablets | Valid |
| 108166 | Infen Gel | Tube of 30 gm Gel | Valid |
| 108262 | Infen 25 Tablet | Strip of 10 tablets | Valid |
| 109815 | Infen 50mg Injection | Vial of 2 ml Injection | Valid |
| 180872 | Puron 50mg Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-dexketoprofen-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 6 registrations are single-ingredient products and currently valid." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-dexketoprofen-1 -->

<!-- review:begin in-lic-20261124b-dexketoprofen-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A sixth licence (108166, Infen Gel, 30 g tube, topical) is also valid." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-dexketoprofen-1 -->

---

<!-- review:begin in-lf-20261225-dexketoprofen-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dexketoprofen the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 3 |
| Pack and dosage form | vial of 2 ml Injection | 2 |
| Pack and dosage form | tube of 30 gm Gel | 1 |
| Strength (first ingredient only, as recorded) | Dexketoprofen (25mg) | 3 |
| Strength (first ingredient only, as recorded) | Dexketoprofen (50mg) | 2 |
| Strength (first ingredient only, as recorded) | Dexketoprofen (1.25% w/w) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dexketoprofen-1 -->

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several randomized trials, including placebo-controlled studies, and a meta-analysis support dexketoprofen in acute migraine, and the drug is already marketed in India in oral and injectable forms. However, the trials are Phase 4 or N/A rather than Phase 3, and are mostly emergency department studies, so the L1 level should be read with caution. Other predictions (tendinitis, fibromyalgia, rheumatoid arthritis, and others) have little or no direct evidence and should remain on Hold.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India licences (currently missing, and blocking safety screening)
- Mechanism of action data from DrugBank
- Confirmation of the regulatory status and approved indication text for migraine in India
- Safety precautions for NSAIDs (gastrointestinal, renal and cardiovascular risks) and limits on use frequency to avoid medication-overuse headache
- Evidence in outpatient settings and for oral formulations, since most trials used the IV route in emergency departments

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient products and" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL75435 (dexketoprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL75435) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

