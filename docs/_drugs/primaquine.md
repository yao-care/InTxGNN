---
layout: default
title: Primaquine
parent: Model Prediction Only (L5)
nav_order: 699
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Primaquine"
predicted_indications: ["myiasis", "wound myiasis", "furuncular myiasis", "creeping myiasis", "toxoplasmosis", "nocardiosis", "pneumocystosis"]
description: "Primaquine: predicted new indication Myiasis (evidence level L5). In India: at least 20 listed products"
---

# Primaquine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Primaquine: Myiasis
{: .text-alpha }

## One-Sentence Summary

Primaquine is an 8-aminoquinoline antimalarial, originally used for the radical cure of *Plasmodium vivax* malaria.
The TxGNN model predicts it may be effective for **myiasis** (fly-larvae infestation), but **no clinical trials and no publications** support this prediction, and no plausible mechanistic link has been identified.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Myiasis |
| TxGNN Prediction Score | 0.9976 |
| Evidence Level | L5 (model prediction only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for primaquine: "Primaquine phosphate is an 8-aminoquinoline antimalarial drug. The mechanism of action has not been fully established. The major assumptions are an inhibition of the mitochondrial system of dormant parasites, and an oxidative stress generated through reactive metabolites in infected cells." ([DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59), label version 2026-02-11; accessed 2026-11-19.) Based on known information, primaquine is an 8-aminoquinoline whose efficacy in *P. vivax* malaria is well established. Its activity is generally attributed to redox-active metabolites acting on liver-stage hypnozoites and on gametocytes.

Myiasis is an infestation of tissue by fly larvae, which are multicellular insect parasites. Primaquine is not known to act on insect targets. Standard care is mechanical removal or debridement, plus larvicidal agents such as ivermectin, and primaquine has no known larvicidal activity. The same lack of a mechanistic link applies to the related subtypes (wound, furuncular and creeping myiasis).

The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be read as a computational result, not as evidence of efficacy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin in-lt-20261225-primaquine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Primaquine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06666491](https://clinicaltrials.gov/study/NCT06666491) | An Interventional Study to Compare the Efficacy and Safety of Tafenoquine (TQ) and Primaquine (PQ) When Either Are Taken Together With Chloroquine (CQ… | Phase 3 | Recruiting | 324 | GSK Investigational Site | 2024-11-13 – 2027-05-14 |
| [NCT01376167](https://clinicaltrials.gov/study/NCT01376167) | Ph 2B/3 Tafenoquine (TFQ) Study in Prevention of Vivax Relapse | Phase 2 | Completed | 851 | GSK Investigational Site | 2014-04-24 – 2016-11-18 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-primaquine-1 -->

## India Market Information

Primaquine is listed in the Indian Medicine Dataset as oral tablets; the Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-primaquine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Primaquine is marketed in India as single-ingredient oral tablets, with 20 valid registrations and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-primaquine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 126740 | Leoprime Forte 7.5mg Tablet | Strip of 14 tablets | Valid |
| 128074 | Leoprime 7.5mg Tablet | Strip of 10 tablets | Valid |
| 129012 | Leoprime 7.5mg Tablet | Strip of 14 tablets | Valid |
| 129949 | Leoprime Kid 7.5mg Tablet | Strip of 14 tablets | Valid |
| 134078 | Malirid 7.5mg Tablet | Strip of 7 tablets | Valid |
| 175898 | Pmq Inga 15mg Tablet | Strip of 14 tablets | Valid |
| 176621 | Primax 15mg Tablet | Strip of 10 tablets | Valid |
| 177091 | Primalex 7.5mg Tablet | Strip of 10 tablets | Valid |
| 177282 | Primelife 7.5mg Tablet | Strip of 14 tablets | Valid |
| 177354 | Pqine 7.5mg Tablet | Strip of 10 tablets | Valid |
| 178384 | Primaline 15mg Tablet | Strip of 10 tablets | Valid |
| 178777 | Primal 7.5mg Tablet | Strip of 10 tablets | Valid |
| 179447 | Primacare 7.5mg Tablet | Strip of 10 tablets | Valid |
| 179518 | Pmq Inga 2.5mg Tablet | Strip of 10 tablets | Valid |
| 179831 | Prib 7.5mg Tablet | Strip of 10 tablets | Valid |
| 180931 | Prib DS 15mg Tablet | Strip of 10 tablets | Valid |
| 191754 | R C Vax 7.5mg Tablet | Strip of 14 tablets | Valid |
| 210955 | Sacprim DS 15mg Tablet | Strip of 10 tablets | Valid |
| 219666 | Tpquin P 15mg Tablet | Strip of 10 tablets | Valid |
| 225487 | Tpquin 7.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-primaquine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Primaquine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 13 |
| Pack and dosage form | strip of 14 tablets | 6 |
| Pack and dosage form | strip of 7 tablets | 1 |
| Strength (first ingredient only, as recorded) | Primaquine (7.5mg) | 13 |
| Strength (first ingredient only, as recorded) | Primaquine (15mg) | 6 |
| Strength (first ingredient only, as recorded) | Primaquine (2.5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-primaquine-1 -->

## Safety Considerations

- **Contraindication-related conditions (not taken from label text)**: neutropenia, agranulocytosis, G6PD deficiency, hemolytic anemia, methemoglobinemia due to methemoglobin reductase deficiency, glycogen storage disease, cystinuria, galactosemia, and pyruvate dehydrogenase E3 deficiency.
- **Drug Interactions**: 278 interactions are recorded. One is Major (dolasetron). Most others are Moderate, including famotidine, alosetron, loperamide, clarithromycin, levofloxacin, ondansetron, granisetron, palonosetron, and various laxatives and bowel-preparation agents. Metronidazole is Minor.

Please refer to the package insert for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The myiasis prediction rests on model output alone (L5). There are no trials or publications, and primaquine has no known activity against fly larvae. Safe, effective alternatives (mechanical removal, ivermectin) already exist, while primaquine carries a significant hemolysis risk in G6PD-deficient patients.

**To proceed, the following is needed:**
- Any preclinical evidence of larvicidal activity (a mechanistic rationale)
- Detailed mechanism of action data (MOA)
- Package insert warnings and contraindications for India-marketed products
- A comparison of expected benefit against the hemolysis and drug-interaction risks, if any evidence emerges

Other predictions for primaquine have much stronger support. Malaria (an on-label use with Phase 3 trials) and pneumocystosis (clindamycin plus primaquine as a second-line regimen, with a Phase 3 trial) both reach L1. They could be evaluated with G6PD screening as a guardrail.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: primaquine phosphate prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1bfbf4ae-81b8-4160-a00d-6322aadd4b59) |
| 2026-12-01 | "Primaquine is marketed in India as single-ingredient oral tablets, with 20 valid registrat" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

