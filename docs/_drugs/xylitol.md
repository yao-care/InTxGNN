---
layout: default
title: Xylitol
parent: Model Prediction Only (L5)
nav_order: 899
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Xylitol: predicted new indication Meningococcal infection (evidence level L5). Approved use: Not stated in the licence records"
monitor_inn: "Xylitol"
drugbank_id: DB11195
predicted_indications: ["meningococcal infection"]
---

# Xylitol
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

## Xylitol: From an Unspecified Original Indication to Meningococcal Infection
{: .text-alpha }

## One-Sentence Summary

Xylitol is a sugar alcohol currently marketed in India as oral tablets, but the licence records compiled for this report do not state an approved indication.
The TxGNN model predicts it may be effective for **meningococcal infection**, but there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence records |
| Predicted New Indication | Meningococcal infection |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. The original indication is also not recorded in the data compiled for this report, so a direct link between the original use and the new indication cannot be drawn.

The prediction therefore rests on the model's very high score (0.9966). Some hypotheses are plausible but unverified. Xylitol may interfere with bacterial adhesion to the nasopharyngeal lining, as has been described for *Streptococcus pneumoniae* and *Haemophilus influenzae* in the upper airway. It may also limit bacterial growth because many bacteria cannot ferment it readily. Neither effect has been shown for *Neisseria meningitidis*.

Systemic exposure to xylitol is low when it is taken orally or nasally. It is therefore unlikely to treat invasive meningococcal disease (meningitis or sepsis), which requires systemic antibiotics. Any realistic role would be limited to nasopharyngeal carriage or colonisation, and even that is speculative.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-xylitol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Xylitol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04399161](https://clinicaltrials.gov/study/NCT04399161) | Anticaries Effect of Xylitol,Probiotic and Chlorhexidine Mouth Rinses Among Individuals at High Risk | Phase 2/3 | Completed | 60 | JSS Dental College & Hospital | 2017-02-15 – 2017-12-20 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-xylitol-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 201656 | Salitol Tablet | Bottle of 60 tablets | Valid |
| 241987 | Wysliva Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, xylitol is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-xylitol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both products are single-ingredient oral tablets with valid status." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-xylitol-1 -->

<!-- review:begin in-lf-20261225-xylitol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Xylitol the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 1 |
| Pack and dosage form | bottle of 60 tablets | 1 |
| Strength (first ingredient only, as recorded) | Xylitol (200mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-xylitol-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signal**: The TxGNN knowledge graph (PrimeKG) links xylitol to a contraindication with **dental fluorosis**. This comes from graph relationships, not from package insert text, and should be verified.
- **Drug Interactions**: No interaction records were found.

Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications (Evidence Level L5). Xylitol's low systemic exposure makes treatment of invasive meningococcal disease implausible. The mechanism and the original indication are also missing.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications from the Indian regulator's records (currently blocking safety screening)
- Mechanism of action data from DrugBank
- Preclinical evidence (for example, in vitro effects on *N. meningitidis* adhesion or growth) and a defined use case, such as nasopharyngeal carriage
- Verification of the dental fluorosis contraindication signal
- Route compatibility assessment for the proposed use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Both products are single-ingredient oral tablets with valid status." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

