---
layout: default
title: Codeine
parent: Model Prediction Only (L5)
nav_order: 207
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Codeine: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Allergic rhinitis, vasomotor rhinitis, pharyngitis, common cold…"
monitor_inn: "Codeine"
predicted_indications: ["nasal cavity disease", "trigeminal autonomic cephalalgia", "allergic urticaria"]
---

# Codeine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Codeine: From Allergic Rhinitis and Common Cold Symptoms to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Codeine is an opioid medicine originally used for symptom relief in upper respiratory conditions (allergic rhinitis, pharyngitis, common cold) and headache disorders.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but this rests on a very high model score alone: **0 clinical trials** and **1 publication** (a case report describing an adverse event, not a benefit) are available.
The evidence does not currently support a therapeutic repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis, vasomotor rhinitis, pharyngitis, common cold, rhinitis, nasopharyngitis, headache disorder |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

*Note: The original indications come from the TxGNN model (deep learning), because the approved indication text in the India licence records is blank. These scores may reflect similarities the model learned between related diseases, not biological evidence.*

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for codeine: "Codeine sulfate is an opioid agonist relatively selective for the mu-opioid receptor, but with a much weaker affinity than morphine. The analgesic properties of codeine have been speculated to come from its conversion to morphine, although the exact mechanism of analgesic action remains unknown." ([DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293), label version 2026-01-16; accessed 2026-11-19.) Based on known information, codeine is an opioid used mainly for cough suppression and mild pain relief. Its use in upper respiratory symptoms is well established, and mechanistically it acts through mu-opioid receptors in the central nervous system.

The high prediction score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases such as nasal cavity disease and the approved indications (rhinitis, nasopharyngitis), not biological evidence. This is anatomical and symptomatic adjacency, not proof of benefit. Codeine's central antitussive and analgesic actions do not address nasal pathology, and no plausible mechanism for treating nasal cavity disease is supported.

The only publication is a case report of a rhinolith (nasal stone) that formed around a hardened codeine and opium foreign body. This is an incidental or adverse event, not a therapeutic effect.

Other predictions in the ranked list show the same pattern:
- **Acute laryngopharyngitis**: no trials or literature; adjacent to the approved pharyngitis and cold indications. Codeine use in children with upper respiratory conditions is restricted because of ultra-rapid CYP2D6 metabolism risk.
- **Trigeminal autonomic cephalalgia** (score 0.9943): opioids are not recommended for cluster headache, and the retrieved papers show no codeine benefit. Opioids also carry a risk of medication-overuse headache and dependence.
- **Allergic urticaria** (score 0.9937): the literature points in the opposite direction. Codeine directly triggers mast-cell histamine release and is used as a positive control in skin tests, so it can provoke urticaria rather than treat it.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17315836](https://pubmed.ncbi.nlm.nih.gov/17315836/) | 2007 | Case report | Ear, Nose & Throat Journal | A 21-year-old man had a rhinolith formed around a hardened codeine and opium foreign body ("opioma"). It was an unusual cause of nasal obstruction, not a treatment benefit. |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 4433 | Acicod 10mg Tablet | Strip of 10 tablets | Valid |
| 6003 | Avkof Syrup | Bottle of 100 ml Syrup | Valid |
| 34726 | Codeine Phosphate Linctus | Bottle of 60 ml Linctus | Valid |
| 34792 | Codectuss TR Syrup | Bottle of 100 ml Syrup | Valid |
| 36031 | Codine Sulphate 15mg Tablet | Strip of 10 tablets | Valid |
| 36673 | Codicon Syrup | Bottle of 100 ml Syrup | Valid |
| 38088 | Codin T Syrup | Bottle of 100 ml Syrup | Valid |
| 43379 | Cedo T Syrup | Bottle of 100 ml Syrup | Valid |
| 43548 | Codifem Syrup | Bottle of 100 ml Syrup | Valid |
| 44319 | Codisum Syrup | Bottle of 100 ml Syrup | Valid |
| 45038 | Comore Syrup | Bottle of 100 ml Syrup | Valid |
| 52843 | Codybex Syrup | Bottle of 100 ml Syrup | Valid |
| 123412 | Lincotuss 15mg Syrup | Bottle of 120 ml Syrup | Valid |
| 129888 | Lecof-C Syrup | Bottle of 100 ml Syrup | Valid |
| 133815 | Magnatuss T Syrup | Bottle of 100 ml Syrup | Valid |
| 138825 | Montokuf 15mg Syrup | Bottle of 100 ml Syrup | Valid |
| 139609 | Montokuf Plus 15mg Syrup | Bottle of 100 ml Syrup | Valid |
| 153891 | Nyquil Syrup | Bottle of 100 ml Syrup | Valid |
| 186785 | R Codex Syrup | Bottle of 100 ml Syrup | Valid |
| 241974 | Wallrex T Syrup | Bottle of 100 ml Syrup | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Most are syrups, with a few tablet and linctus products.

<!-- review:begin in-lic-20261124c-codeine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty single-ingredient licences are currently valid (none cancelled)." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-codeine-1 -->

---

<!-- review:begin in-lf-20261225-codeine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Codeine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 100 ml Syrup | 16 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | bottle of 120 ml Syrup | 1 |
| Pack and dosage form | bottle of 60 ml Linctus | 1 |
| Strength (first ingredient only, as recorded) | Codeine (10mg) | 13 |
| Strength (first ingredient only, as recorded) | Codeine (15mg) | 4 |
| Strength (first ingredient only, as recorded) | Codeine (100mg) | 1 |
| Strength (first ingredient only, as recorded) | Codeine (NA) | 1 |
| Strength (first ingredient only, as recorded) | Codeine (10mg/5ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-codeine-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (not label text): hypertension, liver failure and liver disease, kidney disease, epilepsy, insomnia, chronic obstructive pulmonary disease, anxiety and other mental disorders (including psychotic disorders), porphyria, pancreatitis, gallbladder disease, thrombocytopenia, hypothyroidism, peptic ulcer disease, inflammatory bowel disease, gastritis, and dermatitis herpetiformis.
- **Drug interactions**: 449 interactions are recorded. The major ones listed are **alvimopan** and **bupropion**. Moderate ones include atropine, cimetidine, dexamethasone, dicyclomine, glycopyrronium, hyoscyamine, loperamide, granisetron, dolasetron and fenfluramine.
- **Paediatric use**: Ultra-rapid CYP2D6 metabolism makes codeine risky in children with upper respiratory conditions.
- **Urticaria**: Codeine can directly provoke mast-cell degranulation and urticaria, which is relevant for patients with urticaria or asthma.
- **Headache**: Opioid use carries a risk of medication-overuse headache and dependence.

Package insert warnings and contraindications were not available, so please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but the evidence is model prediction only (L5), with no clinical trials and a single case report that describes an adverse event. There is no plausible mechanism for benefit in nasal cavity disease, and codeine has meaningful safety concerns.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator, which are required before any safety screening
- Mechanism of action data (for example, from DrugBank)
- Any controlled clinical evidence showing therapeutic benefit in nasal cavity disease, which does not currently exist
- A review of the paediatric and respiratory risks, and the mast-cell and urticaria signal, if the project continues

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: codeine sulfate prescribing information, Lannett Company, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5819bdf7-300e-45b8-8f3a-447b53656293) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

