---
layout: default
title: Bromocriptine
parent: Model Prediction Only (L5)
nav_order: 119
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Bromocriptine: predicted new indication Congenital disorder of glycosylation with defective fucosylation (evidence level L5). Approved use: Parkinson disease, hyperprolactinaemia, acromegaly"
monitor_inn: "Bromocriptine"
predicted_indications: ["congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "atypical glycine encephalopathy", "myopia 26, X-linked, female-limited", "hydranencephaly (disease)", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "schizophrenia", "syndromic myopia"]
---

# Bromocriptine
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

## Bromocriptine: From Parkinson Disease to Congenital Disorder of Glycosylation with Defective Fucosylation
{: .text-alpha }

## One-Sentence Summary

Bromocriptine is a dopamine D2 receptor agonist, originally used for Parkinson disease, hyperprolactinaemia (including prolactin-producing pituitary tumours) and acromegaly.
The TxGNN model ranks **congenital disorder of glycosylation with defective fucosylation** as its top prediction, but there are **0 clinical trials** and **0 publications** supporting it, so this is a model-only signal.
Among the other top-ten predictions, schizophrenia has the most material (1 clinical trial, which targets metabolic comorbidity rather than psychosis itself) and retinal dystrophy has only preclinical and case-level literature.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Parkinson disease, hyperprolactinaemia, acromegaly (the licence records contain no approved indication text) |
| Predicted New Indication | Congenital disorder of glycosylation with defective fucosylation |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bromocriptine: "CYCLOSET contains bromocriptine mesylate, a sympatholytic, dopamine D2 receptor agonist. In patients with type 2 diabetes, timed morning administration of CYCLOSET is associated with increased insulin sensitivity and glucose disposal and reduced fasting and postprandial hyperglycemia throughout the meals of the day without raising plasma insulin levels." ([DailyMed: Cycloset (bromocriptine mesylate) prescribing information, Avvisto Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e42ba916-16b9-4d1c-8d09-9d2fbb1b6c20), label version 2026-01-12; accessed 2026-11-19.) Based on known information, bromocriptine is a dopamine D2 receptor agonist. Its efficacy in Parkinson disease, hyperprolactinaemia and acromegaly is established, and it acts mainly through dopaminergic signalling.

For the top-ranked prediction, no mechanistic link to fucosylation pathways is known. The very high score (0.9983) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The same applies to the other low-ranked predictions with no data, such as polymicrogyria with cerebellar hypoplasia, atypical glycine encephalopathy and hereditary demyelinating neuropathy.

Two other predictions have some plausibility:
- **Retinal dystrophy:** A 2024 preclinical study (PMID 39009597) tested a combination of tamsulosin, metoprolol and bromocriptine in retinopathy models and reported mutation-agnostic efficacy. A 1991 case report treated Goldmann-Favre syndrome with cyclosporin A plus bromocriptine, where the effect of bromocriptine cannot be separated.
- **Schizophrenia:** The dopamine hypothesis points in a mixed direction, because dopamine agonism could worsen psychosis. A 1993 case report (PMID 8120934) describes bromocriptine-induced schizophrenia. The one registered trial looks at metabolic effects, not antipsychotic efficacy.

---

## Clinical Trial Evidence

For the top-ranked prediction (congenital disorder of glycosylation with defective fucosylation), currently no related clinical trials are registered.

For reference, the only trial among the top-ten predictions is for schizophrenia:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03575000](https://clinicaltrials.gov/study/NCT03575000) | Phase 4 | Not yet recruiting | 15 | Open-label pilot of adjunctive bromocriptine for antipsychotic-associated impaired glucose tolerance/insulin resistance in schizophrenia with prediabetes; focuses on safety and tolerability, no controls, no results |

---

## Literature Evidence

For the top-ranked prediction, currently no related literature is available.

For reference, the most relevant items among the other top-ten predictions:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39009597](https://pubmed.ncbi.nlm.nih.gov/39009597/) | 2024 | Preclinical | Nature Communications | Tamsulosin, metoprolol and bromocriptine combination suppressed cAMP and Ca2+ activity and showed mutation-agnostic efficacy in retinopathy models (retinal dystrophy) |
| [1753674](https://pubmed.ncbi.nlm.nih.gov/1753674/) | 1991 | Case report | Klin Monatsbl Augenheilkd | Goldmann-Favre syndrome treated with cyclosporin A and bromocriptine; bromocriptine effect not separable |
| [6574535](https://pubmed.ncbi.nlm.nih.gov/6574535/) | 1983 | Clinical study (10 patients) | Psychiatry Research | Bromocriptine in chronic schizophrenia, with effects on symptoms, sleep and prolactin response (schizophrenia) |
| [8120934](https://pubmed.ncbi.nlm.nih.gov/8120934/) | 1993 | Case report | J Natl Med Assoc | Schizophrenia developed after starting bromocriptine for a macroprolactinoma and resolved after discontinuation (safety signal) |
| [30805732](https://pubmed.ncbi.nlm.nih.gov/30805732/) | 2019 | Review | J Neural Transm | Overview of classical dopamine agonists including bromocriptine (schizophrenia, background) |
| [39265262](https://pubmed.ncbi.nlm.nih.gov/39265262/) | 2024 | Systematic review | Schizophrenia Research | Insulin resistance as a modifiable pathway to cognitive dysfunction in schizophrenia (background) |

---

<!-- review:begin in-lt-20261225-bromocriptine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Bromocriptine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02265484](https://clinicaltrials.gov/study/NCT02265484) | To Study the Efficacy of Bromocriptine in Patients With Hepatic/Cirrhosis Related Parkinsonism | N/A | Completed | 50 | Institute of Liver & Biliary Sciences | 2013-11 – 2015-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-bromocriptine-1 -->

## India Market Information

Bromocriptine is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124c-bromocriptine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Bromocriptine is marketed in India, with 20 valid single-ingredient registrations." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-bromocriptine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26231 | Brom 2.5mg Tablet | Strip of 10 tablets | Valid |
| 26961 | Bromogen 2.5mg Tablet | Strip of 10 tablets | Valid |
| 29731 | Brom Syrup | Bottle of 100 ml Syrup | Valid |
| 29873 | Bromotin 1.25mg Tablet | Strip of 10 tablets | Valid |
| 30609 | Bromitine 0.8mg Tablet | Strip of 10 tablets | Valid |
| 37799 | Criptin 2.5mg Tablet | Strip of 10 tablets | Valid |
| 42918 | Criptal 1.25mg Tablet | Strip of 10 tablets | Valid |
| 62367 | D-Bro 2.5 Tablet | Strip of 10 tablets | Valid |
| 64309 | Dbro 2.5mg Tablet | Strip of 10 tablets | Valid |
| 65063 | Diacriptin 0.8mg Tablet | Strip of 10 tablets | Valid |
| 66605 | Diacriptin M 0.8 mg/500 mg Tablet | Strip of 10 tablets | Valid |
| 75407 | Encript 2.5mg Tablet | Strip of 10 tablets | Valid |
| 79840 | Encript 5mg Tablet | Strip of 10 tablets | Valid |
| 182496 | Polodyl 2.5mg Tablet | Strip of 10 tablets | Valid |
| 199981 | Sicriptin Tablet | Strip of 10 tablets | Valid |
| 200431 | Sicriptin 1.25 Tablet | Strip of 10 tablets | Valid |
| 201394 | Semi Brom 1.25mg Tablet | Strip of 10 tablets | Valid |
| 201732 | Sicriptin Usp 2.5mg Tablet | Strip of 5 tablets | Valid |
| 204075 | Sicriptin 5mg Tablet | Strip of 10 tablets | Valid |
| 207850 | Sicreptin 1.25mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-bromocriptine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Bromocriptine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | bottle of 100 ml Syrup | 1 |
| Pack and dosage form | strip of 5 tablets | 1 |
| Strength (first ingredient only, as recorded) | Bromocriptine (2.5mg) | 9 |
| Strength (first ingredient only, as recorded) | Bromocriptine (1.25mg) | 5 |
| Strength (first ingredient only, as recorded) | Bromocriptine (0.8mg) | 3 |
| Strength (first ingredient only, as recorded) | Bromocriptine (5mg) | 2 |
| Strength (first ingredient only, as recorded) | Bromocriptine (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-bromocriptine-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text):** hypertensive disorders, hypertension, liver disease, gallbladder disease, coronary artery disease, stroke and cerebrovascular disorders, cerebral infarction, and pre-eclampsia (severe, mild) including HELLP syndrome.
- **Drug Interactions:** 87 interactions were identified. Major-level ones include **isometheptene** and **lorcaserin**. Moderate-level ones include morphine, clarithromycin, dronabinol, lansoprazole, metoclopramide, promethazine, ethanol, deferasirox and fostamatinib.
- **Schizophrenia-specific signal:** a case report links bromocriptine to new-onset psychosis, so psychiatric risk needs attention if the schizophrenia direction is pursued.

Please refer to the package insert for further safety information, since label warnings were not available for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence, with no trials, no literature and no plausible mechanistic link to fucosylation. The evidence level is L5. The schizophrenia direction (the only one with a registered trial) is a research question with a mixed safety direction, and its single trial concerns metabolic comorbidity.

**To proceed, the following is needed:**
- Detailed mechanism of action data for bromocriptine
- Package insert warnings and contraindications from Indian labelling, which are needed for safety screening
- Biological rationale or preclinical data linking dopamine D2 agonism to glycosylation pathways
- If pursuing a lower-ranked option, confirmation of whether bromocriptine is a component in PMID 39009597 and of the evidence quality for retinal dystrophy, or results from NCT03575000 for schizophrenia-related metabolic use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cycloset (bromocriptine mesylate) prescribing information, Avvisto Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e42ba916-16b9-4d1c-8d09-9d2fbb1b6c20) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

