---
layout: default
title: Glatiramer
parent: Model Prediction Only (L5)
nav_order: 393
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Glatiramer: predicted new indication Hemoglobinopathy (evidence level L5). Approved use: Not stated in the licence records (the literature indicates use in mu…"
monitor_inn: "Glatiramer"
predicted_indications: ["hemoglobinopathy"]
---

# Glatiramer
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

## Glatiramer: From Multiple Sclerosis to Hemoglobinopathy
{: .text-alpha }

## One-Sentence Summary

Glatiramer is an immunomodulatory injectable that is marketed in India and is widely used in multiple sclerosis. The licence records compiled for this report do not state an approved indication, so multiple sclerosis here reflects the published literature rather than the licence text.
The TxGNN model predicts it may be effective for **hemoglobinopathy**, but there are currently **0 clinical trials** and only **1 loosely related publication**. This is a computational prediction only, with no direct supporting evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence records (the literature indicates use in multiple sclerosis) |
| Predicted New Indication | Hemoglobinopathy |
| TxGNN Prediction Score | 0.9903 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for glatiramer: "The mechanism(s) by which glatiramer acetate exerts its effects in patients with MS are not fully understood. However, glatiramer acetate is thought to act by modifying immune processes that are believed to be responsible for the pathogenesis of MS." ([DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716), label version 2026-10-26; accessed 2026-11-19.) Glatiramer is generally described as an immunomodulator that shifts T-cell responses from Th1 toward Th2 and induces regulatory T cells. Its established use is in multiple sclerosis.

No plausible direct link between this mechanism and the pathophysiology of hemoglobinopathy has been established. These disorders mainly involve globin chain imbalance, ineffective erythropoiesis or red cell defects, which an immunomodulator would not be expected to correct. The only retrieved paper describes immune disorders after natalizumab discontinuation in a multiple sclerosis patient who also had beta thalassemia. It does not address treating hemoglobinopathy with glatiramer.

The high TxGNN score therefore reflects a pattern found by the computational model and should not be read as evidence of efficacy.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28372806](https://pubmed.ncbi.nlm.nih.gov/28372806/) | 2017 | Review/Commentary | Revue neurologique | Case of multiple immune disorders after natalizumab discontinuation in a woman with MS and a history of beta thalassemia; not about treating hemoglobinopathy |

---

<!-- review:begin in-lt-20261225-glatiramer-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Glatiramer is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00451451](https://clinicaltrials.gov/study/NCT00451451) | Efficacy and Safety Study of Oral BG00012 With Active Reference in Relapsing-Remitting Multiple Sclerosis | Phase 3 | Completed | 1417 | Research Site | 2007-06 – 2011-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-glatiramer-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 97885 | Glatirex Injection | Vial of 1 Injection | Valid |
| 98005 | Glatimer 20mg Injection | Packet of 1 Injection | Valid |
| 98346 | Glataxone Injection | Vial of 1 ml Injection | Valid |
| 99022 | Glatrus 20mg Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-glatiramer-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Glatiramer the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 2 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | packet of 1 Injection | 1 |
| Strength (first ingredient only, as recorded) | Glatiramer Acetate (20mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-glatiramer-1 -->

## Safety Considerations

- **Drug Interactions**: One interaction is recorded. **Natalizumab** is classed as a **Major** interaction (DDInter).

Please refer to the package insert for other safety information, including warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials and no supporting literature, and there is no plausible mechanistic link between glatiramer's immunomodulatory action and hemoglobinopathy. The other nine predicted indications are also at L4 or L5 evidence, so none currently supports advancing.

**To proceed, the following is needed:**
- Mechanism of action data from DrugBank, to allow a proper mechanistic-link analysis
- Package insert warnings and contraindications, and the approved indication text, from the India regulatory source
- Preclinical or mechanistic studies showing a rationale for glatiramer in hemoglobinopathy
- A review of the other predicted indications to see whether any has a stronger evidence base

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

