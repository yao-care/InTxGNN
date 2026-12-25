---
layout: default
title: Bupivacaine
parent: Model Prediction Only (L5)
nav_order: 121
evidence_level: L5
indication_count: 4
monitor_inn: "Bupivacaine"
predicted_indications: ["acrodermatitis chronica atrophicans", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "amyopathic dermatomyositis"]
last_modified_at: 2026-11-24
description: "Bupivacaine: predicted new indication acrodermatitis chronica atrophicans (evidence level L5). In India: at least 20 listed products"
---

# Bupivacaine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Bupivacaine: Sodium channel–blocking local anesthetic → acrodermatitis chronica atrophicans
{: .text-alpha }

## One-Sentence Summary

Bupivacaine is a local anesthetic that blocks sodium channels. The TxGNN model predicts it may be relevant to **acrodermatitis chronica atrophicans**, with a score of 0.9923. However, **no clinical trials and no publications** currently support this direction, so the prediction rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | acrodermatitis chronica atrophicans |
| TxGNN Prediction Score | 0.9923 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bupivacaine: "Local anesthetics block the generation and the conduction of nerve impulses presumably by increasing the threshold for electrical excitation in the nerve, by slowing the propagation of the nerve impulse, and by reducing the rate of rise of the action potential. In general, the progression of anesthesia is related to the diameter, myelination, and conduction velocity of affected nerve fibers." ([DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66), label version 2026-11-09; accessed 2026-11-19.) Bupivacaine is generally known as a local anesthetic that blocks sodium channels in nerve fibres, which stops pain signals from being transmitted.

Acrodermatitis chronica atrophicans is a late-stage skin manifestation of Borrelia infection, and it is treated with antibiotics. Bupivacaine has no antimicrobial activity, so no credible disease-modifying link was identified. The high score (0.9923) appears to reflect the model's closeness between dermatological terms rather than a biological rationale. At most, bupivacaine could be conceived for symptomatic numbing of painful skin lesions, which would not treat the disease itself.

Other predictions in the same list are also weakly supported. Their scores and mechanistic assessments are likewise without clinical evidence, and they do not change the conclusion for the main prediction.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-bupivacaine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Bupivacaine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03013075](https://clinicaltrials.gov/study/NCT03013075) | General Plus Spinal Anesthesia and General Anesthesia Alone on Right Ventricular Function | Phase 4 | Unknown | 50 | PGIMER | 2016-11 – 2017-12 |
| [NCT01454609](https://clinicaltrials.gov/study/NCT01454609) | Safety and Efficacy of Bilateral Superficial Cervical Plexus Block in Thyroidectomy | Phase 2 | Completed | 60 | Jawaharlal Institute of Postgraduate Medical Education and Research | 2009-01 – 2010-07 |
| [NCT02925832](https://clinicaltrials.gov/study/NCT02925832) | Comparing Ropivacaine and Bupivacaine in DTFNB Anesthesia in Patients Undergoing Phacoemulsification | N/A | Completed | 100 | Government medical college | 2016-10 – 2016-12 |
| [NCT02513433](https://clinicaltrials.gov/study/NCT02513433) | Comparison of Levobupivacaine, Ropivacaine and Bupivacaine in Epidural Anaesthesia | N/A | Completed | 90 | Government Medical College | 2012-12 – 2014-09 |
| [NCT07436546](https://clinicaltrials.gov/study/NCT07436546) | Prospective Evaluation of Efficacy of Tumescent Steroid Infiltration in Mandibular Third Molar Surgery: a Split Mouth Randomized Study | N/A | Completed | 25 | Pgids Rohtak | 2025-03-23 – 2025-12-23 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-bupivacaine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 492 | Anawin Heavy 5mg Injection | Vial of 4 ml Injection | Valid |
| 1030 | Anawin 0.5% Injection | Vial of 20 ml Injection | Valid |
| 3383 | Anawin 0.25% Injection | Vial of 20 ml Injection | Valid |
| 27290 | Bupicain 5mg Injection | Vial of 20 ml Injection | Valid |
| 27858 | Bupivac Heavy Injection | Vial of 4 ml Injection | Valid |
| 28811 | Bupifix-H Injection | Ampoule of 4 ml Injection | Valid |
| 29116 | Buloc 0.5% Injection | Vial of 20 ml Injection | Valid |
| 29177 | Bipivac 5mg Injection | Vial of 20 ml Injection | Valid |
| 29364 | Bupicain Heavy 80mg Injection | Vial of 4 ml Injection | Valid |
| 29722 | Bupizuva Heavy 5mg Injection | Vial of 4 ml Injection | Valid |
| 30342 | Bupicain Injection | Vial of 20 ml Injection | Valid |
| 32298 | Bupidural 0.25% Injection | Vial of 1 Injection | Valid |
| 32754 | Buloc H 20mg Injection | Vial of 4 ml Injection | Valid |
| 33675 | Bupidural 5mg Injection | Vial of 1 Injection | Valid |
| 122035 | Levo Anawin 0.5% Injection | Vial of 10 ml Injection | Valid |
| 124998 | Levo Anawin 0.25% Injection | Vial of 10 ml Injection | Valid |
| 159193 | Numbcaine Heavy 20mg Injection | Vial of 4 ml Injection | Valid |
| 203626 | Sensorcaine 0.25% Injection | Vial of 20 ml Injection | Valid |
| 205077 | Sens 0.5% Injection | Vial of 20 ml Injection | Valid |
| 252286 | Zupivac PF 5 Injection | Vial of 20 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All are injectable products.

<!-- review:begin in-lf-20261225-bupivacaine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Bupivacaine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 20 ml Injection | 9 |
| Pack and dosage form | vial of 4 ml Injection | 6 |
| Pack and dosage form | vial of 10 ml Injection | 2 |
| Pack and dosage form | vial of 1 Injection | 2 |
| Pack and dosage form | ampoule of 4 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Bupivacaine (5mg) | 7 |
| Strength (first ingredient only, as recorded) | Bupivacaine (0.25%) | 5 |
| Strength (first ingredient only, as recorded) | Bupivacaine (0.5%) | 4 |
| Strength (first ingredient only, as recorded) | Bupivacaine (20mg) | 2 |
| Strength (first ingredient only, as recorded) | Bupivacaine (80mg) | 1 |
| Strength (first ingredient only, as recorded) | Bupivacaine (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-bupivacaine-1 -->

## Safety Considerations

- **Drug Interactions**: 56 interactions were identified. Moderate-level interactions include aprepitant and liposomal morphine. Many others, such as proton pump inhibitors (pantoprazole, omeprazole, lansoprazole), corticosteroids (prednisone, hydrocortisone, dexamethasone), and ondansetron, have no severity level assigned.
- Bupivacaine is known to be myotoxic at high local concentrations, and systemic local anesthetic toxicity is a concern, particularly in neonates and children. These points are relevant to some of the other predicted conditions.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a high model score but no supporting trials or publications, and no credible mechanistic link to a late-stage Borrelia skin infection. Evidence is at the model-prediction-only level.

**To proceed, the following is needed:**
- Any study directly examining bupivacaine in acrodermatitis chronica atrophicans
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India regulatory source
- A clear clinical rationale showing a benefit beyond symptomatic pain relief

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Exparel (bupivacaine) prescribing information, Pacira Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bb5a9e59-0f51-11df-8a39-0800200c9a66) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

