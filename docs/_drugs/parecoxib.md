---
layout: default
title: Parecoxib
parent: Moderate Evidence (L3-L4)
nav_order: 646
evidence_level: L3
indication_count: 3
last_modified_at: 2026-11-24
description: "Parecoxib: predicted new indication Migraine disorder (evidence level L3). Approved use: Not stated in the Indian licence data"
monitor_inn: "Parecoxib"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "pulmonary hypertension"]
---

# Parecoxib
{: .fs-9 }

Evidence Level: **L3** | Predicted Indications: **3** 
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

## Parecoxib: From Perioperative Pain (Indication Not Recorded) to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Parecoxib is an injectable prodrug of valdecoxib, a selective COX-2 inhibitor. The approved indication text for the Indian licences was not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **migraine disorder**, with **0 registered clinical trials** and **1 clinical publication** (a small pilot-type comparison against triptans) currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Indian licence data |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9955 |
| Evidence Level | L3 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of parecoxib as: Cyclooxygenase-2 inhibitor ([ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, parecoxib is a prodrug of valdecoxib, a selective COX-2 inhibitor with anti-inflammatory and analgesic properties.

COX-2-driven prostaglandin (PGE2) synthesis contributes to neurogenic inflammation, trigeminal sensitization and CGRP release in migraine. Inhibiting COX-2 is therefore mechanistically plausible for treating an acute attack. Preclinical work is consistent with this: parecoxib affected plasma protein extravasation and c-fos expression in a rat model of trigeminovascular activation, and IL-1β was shown to stimulate COX-2-dependent PGE2 synthesis and CGRP release in rat trigeminal ganglia cells.

The TxGNN score is very high, but it is a model prediction only. The single clinical paper is a pilot comparison of intravenous parecoxib 40 mg, oral rizatriptan and subcutaneous sumatriptan. Its design and size cannot be verified from the available information, and it may be small or non-randomized. The data do not support an evidence level above L3.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21996647](https://pubmed.ncbi.nlm.nih.gov/21996647/) | 2011 | Clinical (pilot) study | Clinical Neuropharmacology | Compared intravenous parecoxib 40 mg with rizatriptan and sumatriptan in acute migraine attacks; design not verifiable |
| [16492237](https://pubmed.ncbi.nlm.nih.gov/16492237/) | 2006 | Preclinical (rat) | Headache | Parecoxib effects on meningeal plasma protein extravasation and c-fos expression in a trigeminovascular model |
| [21394197](https://pubmed.ncbi.nlm.nih.gov/21394197/) | 2011 | Preclinical (in vitro) | PLoS One | IL-1β stimulates COX-2-dependent PGE2 synthesis and CGRP release in rat trigeminal ganglia cells |

The two preclinical papers were compiled under related migraine-susceptibility predictions but support the same mechanism.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 181565 | Praxis 40mg Injection | Vial of 1 Injection | Valid |
| 209511 | Superin 40mg Injection | Vial of 1 Injection | Valid |
| 238913 | Valdixx 40mg Injection | Vial of 2 ml Injection | Valid |
| 239256 | Valdin P 40mg Injection | Vial of 1 Injection | Valid |
| 239567 | Valz 40mg Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, parecoxib is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-parecoxib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five licences are valid single-ingredient injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-parecoxib-1 -->

<!-- review:begin in-lf-20261225-parecoxib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Parecoxib the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 3 |
| Pack and dosage form | vial of 2 ml Injection | 2 |
| Strength (first ingredient only, as recorded) | Parecoxib (40mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-parecoxib-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Mechanistically, selective COX-2 inhibitors carry recognised cardiovascular safety concerns, which should be weighed in any new use.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only clinical support is a single pilot-type study of unverified design, with no registered trials. The remaining evidence is preclinical, and the high TxGNN score is a prediction only. The other predicted indications (migraine with brainstem aura, migraine susceptibility, pulmonary hypertension) have weaker evidence, and for pulmonary hypertension potential harm cannot be excluded. Migraine-related predictions should be consolidated under migraine disorder.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications from the Indian licences
- Detailed mechanism of action data
- Full review of the 2011 pilot study's design, sample size and outcomes
- Randomized controlled trial evidence for parecoxib in acute migraine
- A cardiovascular risk assessment and a safety plan for repeated or non-surgical use
- Confirmation of the injectable route's practicality for migraine

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled drug record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1206690 (parecoxib): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1206690) |
| 2026-12-01 | "All five licences are valid single-ingredient injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

