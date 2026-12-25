---
layout: default
title: Oxymetazoline
parent: Model Prediction Only (L5)
nav_order: 631
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Oxymetazoline: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Pharyngitis, common cold"
monitor_inn: "Oxymetazoline"
predicted_indications: ["nasal cavity disease", "headache disorder"]
---

# Oxymetazoline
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

## Oxymetazoline: From Pharyngitis and Common Cold to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Oxymetazoline is a topical alpha-adrenergic decongestant, originally used for pharyngitis and the common cold.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but the data compiled for this report show **no registered clinical trials** and only **5 loosely related publications**, none of which is a controlled efficacy study in humans.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Pharyngitis, common cold |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for oxymetazoline: "Oxymetazoline is an alpha 1A adrenoceptor agonist. Oxymetazoline acts as a vasoconstrictor." ([DailyMed: Rhofade (oxymetazoline hydrochloride) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34298db6-647d-480d-88a8-dc53258a5164), label version 2026-07-13; accessed 2026-11-19.) Based on general pharmacology, oxymetazoline is a topical alpha-adrenergic agonist. It acts on alpha-1 and alpha-2 receptors, and it also binds several serotonin receptors (5-HT1B, 5-HT1D, 5-HT2C). Its main effect is constriction of blood vessels in the nasal lining, which reduces swelling and congestion and improves airflow.

Nasal cavity disease is a broad category, and the drug's original uses (common cold, pharyngitis) already involve nasal congestion. The prediction is therefore mechanistically coherent. However, the very high score probably reflects how close the new indication is to the existing one, rather than a genuinely new repurposing signal.

Two other predicted indications were also reviewed:
- **Headache disorder** (score 0.9904): a small body of literature explores intranasal tetracaine plus oxymetazoline for status migrainosus. The effect cannot be attributed to oxymetazoline alone because it was given in combination (evidence level L4).

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9929658](https://pubmed.ncbi.nlm.nih.gov/9929658/) | 1998 | Clinical study | Ann N Y Acad Sci | Olfactory function and nasal volume measured in 36 subjects during acute rhinitis (common cold) |
| [8615587](https://pubmed.ncbi.nlm.nih.gov/8615587/) | 1996 | Animal study | Ann Otol Rhinol Laryngol | Oxymetazoline nose drops tested in a rabbit model of acute bacterial sinusitis, assessing effects on local tissue defence |
| [25496205](https://pubmed.ncbi.nlm.nih.gov/25496205/) | 2015 | Cohort | J Plast Surg Hand Surg | Nasal patency measured by acoustic rhinometry in children after cleft lip and palate repair (indirectly related) |
| [28490409](https://pubmed.ncbi.nlm.nih.gov/28490409/) | 2017 | Case series | Am J Rhinol Allergy | Endoscopic coblation for nasal telangiectasias in hereditary hemorrhagic telangiectasia (indirectly related) |
| [38024464](https://pubmed.ncbi.nlm.nih.gov/38024464/) | 2023 | Case report | Glob Pediatr Health | Rhinoscleroma in a 9-year-old boy, a rare granulomatous nasal disease (indirectly related) |

Evidence for the headache-disorder prediction is listed here separately:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31919839](https://pubmed.ncbi.nlm.nih.gov/31919839/) | 2020 | Clinical study (combination therapy) | Headache | Intranasal 3% tetracaine plus 0.05% oxymetazoline in status migrainosus; design not confirmed |
| [23575821](https://pubmed.ncbi.nlm.nih.gov/23575821/) | 2013 | Case report | Cephalalgia | Unilateral nasal pain with migraine features |
| [36425231](https://pubmed.ncbi.nlm.nih.gov/36425231/) | 2022 | Review | Health Psychol Res | Drug interactions with MAO inhibitors; relevant to safety (possible hypertensive reactions with sympathomimetics) |

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available for any of them.

<!-- review:begin in-lic-20261201p-oxymetazoline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations are listed." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-oxymetazoline-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 27507 | Blockfree 0.05% Nasal Spray | Pump bottle of 10 ml Nasal Spray | Valid |
| 39513 | Clinovin 0.5mg Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 42548 | Cinus 0.5mg Nasal Drops | Packet of 10 ml Nasal Drops | Valid |
| 75475 | Ecnoz Nasal Spray | Bottle of 10 ml Nasal Solution | Valid |
| 134810 | Maxtra-O Nasal Spray | Bottle of 10 ml Nasal Solution | Valid |
| 140925 | Medinoze Junior 0.025% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 142105 | Medinoze 0.05% Nasal Spray | Bottle of 10 ml Nasal Spray | Valid |
| 153704 | Nosvin Mini 0.01% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 155813 | Nosivak 0.05% Nasal Spray | Bottle of 10 ml Nasal Spray | Valid |
| 162206 | Oxydrops Adult 0.05% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 162804 | Oxydrops Infant 0.01% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 163640 | Oxymist Adult 0.05% Nasal Spray | Bottle of 10 ml Nasal Spray | Valid |
| 163983 | Oxeon P 0.025% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 164353 | Optolin Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 164668 | Oxyinoz Infant 0.01% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 164831 | Oxyinoz Paed 0.025% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 170106 | Oxyrest 0.05% Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 189424 | Rinolife Mini Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |
| 220962 | Tencol Nasal Spray/Drop | Bottle of 10 ml Nasal Solution | Valid |
| 245818 | Ymetlo Nasal Drops | Bottle of 10 ml Nasal Drops | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Strengths range from 0.01% (infant) and 0.025% (paediatric) to 0.05% (adult). Most products are nasal drops or sprays, and one is an eye drop.

---

<!-- review:begin in-lf-20261225-oxymetazoline-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Oxymetazoline the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 10 ml Nasal Drops | 11 |
| Pack and dosage form | bottle of 10 ml Nasal Spray | 3 |
| Pack and dosage form | bottle of 10 ml Nasal Solution | 3 |
| Pack and dosage form | packet of 10 ml Nasal Drops | 1 |
| Pack and dosage form | bottle of 5 ml Eye Drop | 1 |
| Pack and dosage form | pump bottle of 10 ml Nasal Spray | 1 |
| Strength (first ingredient only, as recorded) | Oxymetazoline (0.05% w/v) | 9 |
| Strength (first ingredient only, as recorded) | Oxymetazoline (0.025% w/v) | 4 |
| Strength (first ingredient only, as recorded) | Oxymetazoline (0.01% w/v) | 4 |
| Strength (first ingredient only, as recorded) | Oxymetazoline (0.5mg) | 2 |
| Strength (first ingredient only, as recorded) | Oxymetazoline (0.1% w/v) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-oxymetazoline-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these come from model-level disease associations, not label text): hypertension, heart disease, coronary artery disease, atherosclerosis, diabetes mellitus and diabetic ketoacidosis, benign prostatic hyperplasia, angle-closure glaucoma, hyperthyroidism (Graves disease, thyrotoxicosis), eye infections and conjunctivitis, and vision disorders.
- **Drug interactions**: Pharmacology records show binding to alpha-1 (A, B, D) and alpha-2 (A, B, C) adrenoceptors and to 5-HT1B, 5-HT1D and 5-HT2C receptors. Published literature also flags a risk of hypertensive reactions when sympathomimetics are combined with MAO inhibitors.

Package insert warnings and contraindications were not available, so please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, nasal cavity disease, largely overlaps with oxymetazoline's existing use for nasal congestion, so it adds little new repurposing value. No clinical trials exist, and the literature is indirect, animal-based or low-level. The headache-disorder prediction is the more novel direction, but it rests on combination-therapy data and could be treated as a research question rather than a decision candidate.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Indian regulatory sources (a blocking gap for safety screening)
- Approved indication text for the registered products
- Detailed mechanism of action data
- Controlled clinical evidence for a defined, genuinely new indication (for example, an oxymetazoline-alone study in migraine or headache)
- A clear definition of which nasal cavity conditions go beyond the existing congestion indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Rhofade (oxymetazoline hydrochloride) prescribing information, Mayne Pharma](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=34298db6-647d-480d-88a8-dc53258a5164) |
| 2026-12-01 | "Twenty valid single-ingredient registrations are listed." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

