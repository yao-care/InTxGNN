---
layout: default
title: Chlorpheniramine
parent: Model Prediction Only (L5)
nav_order: 175
evidence_level: L5
indication_count: 1
monitor_inn: "Chlorpheniramine"
predicted_indications: ["nasal cavity disease"]
last_modified_at: 2026-11-24
description: "Chlorpheniramine: predicted new indication nasal cavity disease (evidence level L5). In India: at least 20 listed products"
---

# Chlorpheniramine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Chlorpheniramine: Histamine H1 receptor antagonist → nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Chlorpheniramine is an antihistamine (histamine H1 receptor blocker) that is marketed in India.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but the supporting evidence is limited to **8 preclinical or physiology publications** and **no registered clinical trials**.

<!-- review:begin in-lic-20261124c-chlorpheniramine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Chlorpheniramine is an antihistamine (histamine H1 receptor blocker) that is marketed in India in single-ingredient products." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-chlorpheniramine-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | nasal cavity disease |
| TxGNN Prediction Score | 0.9953 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for codeine phosphate and chlorpheniramine maleate (a combination product containing chlorpheniramine): "Chlorpheniramine Chlorpheniramine is a propylamine derivative antihistamine (H 1 -receptor antagonist) of the alkylamine class that also possesses anticholinergic and sedative activity." ([DailyMed: Tuxarin (codeine phosphate and chlorpheniramine maleate) prescribing information, Mainpointe Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7cfab67-6087-4ab4-b7cd-4f9295413180), label version 2024-01-10; accessed 2026-11-19.) Based on general pharmacology, chlorpheniramine blocks histamine H1 receptors, which reduces histamine-driven sneezing, nasal itching and runny nose.

"Nasal cavity disease" is a broad category. It overlaps heavily with conditions that antihistamines are already used for, so this prediction is not a clearly distinct repurposing signal. The reasoning is plausible mechanistically, but it adds little new information.

The compiled literature does not support human efficacy. One animal study suggests that relieving nasal congestion may require blocking both H1 and H3 receptors, which argues against H1 blockade alone being effective for congestion.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

All of the literature below is preclinical (animal models) or experimental physiology. None of it directly tests chlorpheniramine as a treatment for nasal cavity disease in patients, which is why the evidence level is L5.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10582118](https://pubmed.ncbi.nlm.nih.gov/10582118/) | 1999 | Animal study | American Journal of Rhinology | In a cat model, combining chlorpheniramine (H1 blocker) with an H3 blocker reduced nasal airway resistance caused by mast cell degranulation |
| [10582116](https://pubmed.ncbi.nlm.nih.gov/10582116/) | 1999 | Animal study | American Journal of Rhinology | Describes pressure and acoustic rhinometry in a cat model of nasal congestion |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Animal study | American Journal of Rhinology | A dog model of allergic nasal congestion in ragweed-sensitized animals, measured by acoustic rhinometry |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Animal study | Journal of Pharmacological and Toxicological Methods | Pharmacological characterization of a noninvasive chronic dog model of nasal congestion |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Animal study | American Journal of Rhinology | Developed an acoustic rhinometry dog model of nasal congestion induced by compound 48/80 |
| [10822083](https://pubmed.ncbi.nlm.nih.gov/10822083/) | 2000 | Animal study | Immunopharmacology | New rat model of allergic rhinitis used to evaluate H1-receptor antagonists |
| [1705288](https://pubmed.ncbi.nlm.nih.gov/1705288/) | 1990 | Animal study | Journal of Pharmacobio-Dynamics | Brown Norway rat model of allergic rhinitis used to evaluate antiallergic drugs |
| [2923378](https://pubmed.ncbi.nlm.nih.gov/2923378/) | 1989 | Human physiology study | American Review of Respiratory Disease | Sources of protein in histamine-induced nasal secretions in atopic and nonatopic subjects |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 12652 | Avokold DS Syrup | Bottle of 60 ml Syrup | Valid |
| 35975 | Congestyl Tablet | Strip of 10 tablets | Valid |
| 86270 | Forcold Plus Syrup | Bottle of 60 ml Syrup | Valid |
| 87112 | Fevedot Plus Oral Drops | Bottle of 15 ml Oral Drops | Valid |
| 113616 | Inqtmol-CP Oral Suspension | Bottle of 60 ml Oral Suspension | Valid |
| 116126 | Kodex 4mg/10mg Syrup | Bottle of 100 ml Syrup | Valid |
| 118548 | Kofnics Cold Oral Suspension | Bottle of 60 ml Oral Suspension | Valid |
| 122943 | Litacold Syrup | Bottle of 60 ml Syrup | Valid |
| 138666 | Molmin Tablet | Strip of 10 tablets | Valid |
| 175838 | Phenrex Syrup | Bottle of 100 ml Syrup | Valid |
| 185734 | Respicure P Syrup | Bottle of 100 ml Syrup | Valid |
| 199561 | Sinarest Paediatric Drops | Packet of 15 ml Oral Drops | Valid |
| 206660 | Seip DX Syrup | Bottle of 100 ml Syrup | Valid |
| 214959 | Tossex DMR Syrup Kiwi Sugar Free | Bottle of 100 ml Syrup | Valid |
| 241536 | Wincold Junior Cold Relief Syrup | Bottle of 60 ml Syrup | Valid |
| 241938 | Wentcold Fort Syrup | Bottle of 60 ml Syrup | Valid |
| 243849 | XL 80 4 mg/10 mg Tablet | Strip of 10 tablets | Valid |
| 245142 | Xosal Cold Syrup | Bottle of 60 ml Syrup | Valid |
| 247559 | Zukamin Tablet | Strip of 10 tablets | Valid |
| 251284 | Zeero-Cold Oral Drops | Bottle of 15 ml Oral Drops | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-chlorpheniramine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Chlorpheniramine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 60 ml Syrup | 6 |
| Pack and dosage form | bottle of 100 ml Syrup | 5 |
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | bottle of 15 ml Oral Drops | 2 |
| Pack and dosage form | bottle of 60 ml Oral Suspension | 2 |
| Pack and dosage form | packet of 15 ml Oral Drops | 1 |
| Strength (first ingredient only, as recorded) | Chlorpheniramine Maleate (2mg) | 9 |
| Strength (first ingredient only, as recorded) | Chlorpheniramine Maleate (1mg) | 5 |
| Strength (first ingredient only, as recorded) | Chlorpheniramine Maleate (4mg) | 5 |
| Strength (first ingredient only, as recorded) | Chlorpheniramine Maleate (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-chlorpheniramine-1 -->

## Safety Considerations

- **Contraindications:** Label-based contraindication text is not available in the data compiled for this report.
- **Drug Interactions:** 348 interactions were found in the interaction database. The listed ones include:
  - **Major:** potassium chloride, potassium citrate
  - **Moderate:** atropine, bupropion, dicyclomine, dronabinol, eliglustat, eluxadoline, glycopyrronium, loperamide, lorcaserin, mepenzolate, methscopolamine, metoclopramide, morphine, nabilone, opium

Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only supporting studies are animal models and one physiology study, with no clinical trials. The predicted indication is also very broad and overlaps with existing antihistamine uses. One study suggests H1 blockade alone may not relieve congestion.

**To proceed, the following is needed:**
- Human clinical data for a specific, well-defined nasal condition (rather than the broad "nasal cavity disease" category)
- Mechanism-of-action data for chlorpheniramine
- Package insert warnings and contraindications from the local regulator
- Clarification of how this prediction differs from existing antihistamine uses

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tuxarin (codeine phosphate and chlorpheniramine maleate) prescribing information, Mainpointe Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7cfab67-6087-4ab4-b7cd-4f9295413180) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

