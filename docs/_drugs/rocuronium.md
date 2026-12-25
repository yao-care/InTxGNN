---
layout: default
title: Rocuronium
parent: Model Prediction Only (L5)
nav_order: 750
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Rocuronium: predicted new indication Migraine disorder (evidence level L5). Approved use: Not stated in the Indian licence records compiled for this report"
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
---

# Rocuronium
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Rocuronium: From Neuromuscular Blockade in Anaesthesia to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Rocuronium is a non-depolarizing neuromuscular blocking agent marketed in India as an injection. The TxGNN model predicts it may be effective for **migraine disorder**, but the prediction rests on **1 clinical trial that is not relevant to efficacy** and **no supporting publications**. The prediction appears to be a TxGNN model (deep learning) artifact rather than a real therapeutic signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Indian licence records compiled for this report |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (11 of 11) – CDSCO approval status is not included in this data |
| Number of Listed Products | 11 (valid: 11) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rocuronium: "Rocuronium bromide injection is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate." ([DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147), label version 2026-10-01; accessed 2026-11-19.) From general pharmacology, rocuronium is a non-depolarizing neuromuscular blocker. It competitively antagonizes nicotinic acetylcholine receptors at the neuromuscular junction and is used as an anaesthetic adjunct for muscle relaxation.

This mechanism has no established link to migraine pathophysiology, such as CGRP signalling, trigeminovascular activation or cortical spreading depression. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions point the same way. They include migraine with brainstem aura, cauda equina syndrome, atrophoderma vermiculata and irritable bowel syndrome, and none has a plausible mechanistic rationale. Several are clustered around migraine-related terms, which suggests ontology proximity drives the results. Rocuronium also requires intravenous administration with ventilatory support, which makes use in a chronic condition like migraine impractical.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | Completed | 3520 | Pharmacokinetic study of understudied drugs given to children as standard of care. It does not test migraine efficacy, and the match appears incidental (relevance grade C). |

---

## Literature Evidence

Currently no related literature is available for migraine disorder.

For the related prediction **headache disorder** (score 0.9909), two publications were found. Neither shows that rocuronium treats headache.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23812022](https://pubmed.ncbi.nlm.nih.gov/23812022/) | 2014 | Clinical study | J ECT | Compared succinylcholine with rocuronium-sugammadex for myalgia and headache after electroconvulsive therapy. This is a perioperative side-effect outcome, not headache treatment. |
| [24196089](https://pubmed.ncbi.nlm.nih.gov/24196089/) | 2013 | Case report | Pediatr Emerg Care | Rapid sequence intubation in a child with elevated intracranial pressure. Rocuronium is mentioned only as an anaesthetic adjunct. |

---

<!-- review:begin in-lt-20261225-rocuronium-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Rocuronium is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02785653](https://clinicaltrials.gov/study/NCT02785653) | Effect of Sevoflurane on the Onset Characteristics and Intubating Conditions of Rocuronium | Phase 4 | Completed | 60 | Jaslok Hospital and Research Centre | 2004-04 – 2006-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-rocuronium-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 74354 | Esmeron 50mg Injection | Vial of 5 ml Injection | Valid |
| 78509 | Esmeron 100mg Injection | Vial of 10 ml Injection | Valid |
| 117347 | Kabiroc 10mg Injection | Vial of 5 ml Injection | Valid |
| 185921 | Rocunium 50mg Injection | Vial of 5 ml Injection | Valid |
| 188698 | Rocunium 100mg Injection | Vial of 10 ml Injection | Valid |
| 189625 | Rocsur 50mg Injection | Vial of 5 ml Injection | Valid |
| 190406 | Rocurofix Injection | Vial of 5 ml Injection | Valid |
| 191326 | Roger 10mg Injection | Vial of 5 ml Injection | Valid |
| 191660 | Rocubro 10mg Injection | Vial of 1 Injection | Valid |
| 194149 | Rocutroy 10mg Injection | Vial of 5 ml Injection | Valid |
| 194896 | Rocurofix 100 Injection | Vial of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, rocuronium is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-rocuronium-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 11 valid single-ingredient registrations in total, all injectable." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-rocuronium-1 -->

---

<!-- review:begin in-lf-20261225-rocuronium-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Rocuronium the data hold 11 product entries; entries not marked as discontinued: 11; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 5 ml Injection | 7 |
| Pack and dosage form | vial of 10 ml Injection | 3 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Strength (first ingredient only, as recorded) | Rocuronium (10mg) | 6 |
| Strength (first ingredient only, as recorded) | Rocuronium (50mg) | 3 |
| Strength (first ingredient only, as recorded) | Rocuronium (100mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 11 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-rocuronium-1 -->

## Safety Considerations

**Drug Interactions:** 73 interactions were identified. Among the entries reviewed, the main ones are:
- **Major:** paromomycin, kanamycin, neomycin (aminoglycosides, which may potentiate neuromuscular blockade)
- **Moderate:** doxycycline, tetracycline, minocycline, vancomycin, magnesium sulfate, magnesium chloride, amphotericin B, corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, prednisone), mannitol, metoclopramide
- **Minor:** ranitidine

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by model output. The single linked trial is an unrelated pediatric pharmacokinetic study, and no literature supports a migraine benefit. No plausible mechanism connects neuromuscular blockade to migraine, and the intravenous, ventilator-dependent use of rocuronium makes a migraine indication impractical.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator
- Confirmed approved indications and mechanism of action data
- Any mechanistic or preclinical evidence linking rocuronium to migraine pathophysiology
- A reassessment of whether other candidates are more biologically plausible, since the predictions for this drug look like TxGNN model (deep learning) artifacts

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147) |
| 2026-12-01 | "There are 11 valid single-ingredient registrations in total, all injectable." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 11 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

