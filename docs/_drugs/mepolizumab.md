---
layout: default
title: Mepolizumab
parent: Model Prediction Only (L5)
nav_order: 526
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Mepolizumab"
predicted_indications: ["thrombocytopenia due to immune destruction", "primary release disorder of platelets", "pseudo-von Willebrand disease", "autoimmune thrombocytopenic", "Glanzmann thrombasthenia"]
description: "Mepolizumab: predicted new indication Thrombocytopenia due to immune destruction (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Mepolizumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Mepolizumab: Thrombocytopenia due to immune destruction
{: .text-alpha }

## One-Sentence Summary

Mepolizumab is an anti-IL-5 monoclonal antibody.
The TxGNN model predicts it may be effective for **thrombocytopenia due to immune destruction**,
but the evidence is very limited: **0 clinical trials** and **1 publication** (a single case report) are available.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Thrombocytopenia due to immune destruction |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mepolizumab: "Mepolizumab is an IL-5 antagonist (IgG1 kappa). IL-5 is the major cytokine responsible for the growth and differentiation, recruitment, activation, and survival of eosinophils. Mepolizumab binds to IL-5 with a dissociation constant of 100 pM, inhibiting the bioactivity of IL-5 by blocking its binding to the alpha chain of the IL-5 receptor complex expressed on the eosinophil cell surface." ([DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea), label version 2025-08-06; accessed 2026-11-19.) Based on general knowledge of the drug class, mepolizumab is an anti-IL-5 antibody that depletes eosinophils. Its use in eosinophil-driven conditions such as eosinophilic pneumonia and hypereosinophilic syndromes is consistent with this action.

The link to immune-mediated thrombocytopenia is indirect at best. The only supporting report describes a patient with a steroid-resistant hypereosinophilic immune disorder and thrombotic microangiopathy who improved on mepolizumab. This suggests eosinophil-driven immune dysregulation might contribute to some immune-mediated cytopenias in selected hypereosinophilic patients.

There is no evidence that IL-5 blockade acts on the core mechanisms of primary immune thrombocytopenia (autoantibody-mediated platelet destruction and T-cell dysregulation). The high TxGNN score is a computational prediction only and has not been corroborated clinically.

Other predictions from the model show the same pattern, with no supporting evidence:

| Predicted Indication | TxGNN Score | Evidence Level | Comment |
|------|------|------|------|
| Primary release disorder of platelets | 0.9961 | L5 | Only a review of hypereosinophilic syndrome that mentions mepolizumab; it does not address platelet function defects |
| Pseudo-von Willebrand disease | 0.9944 | L5 | No plausible link to IL-5 inhibition; no studies |
| Autoimmune thrombocytopenic | 0.9933 | L5 | Likely overlaps with the lead prediction; no direct evidence |
| Glanzmann thrombasthenia | 0.9928 | L5 | An inherited integrin αIIbβ3 defect with no known relationship to IL-5; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28648630](https://pubmed.ncbi.nlm.nih.gov/28648630/) | 2018 | Case report | Blood Cells, Molecules & Diseases | A steroid-resistant hypereosinophilic immune disorder, with mixed thrombotic microangiopathy linked to complement activation, resolved with mepolizumab. This is a single case and does not involve primary immune thrombocytopenia. |

<!-- review:begin in-lt-20261225-mepolizumab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Mepolizumab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04276233](https://clinicaltrials.gov/study/NCT04276233) | Efficacy and Safety Study of Mepolizumab 100 Milligram (mg) Subcutaneous (SC) in Indian Participants Aged Greater Than or Equal to (>=) 18 Years With… | Phase 4 | Completed | 100 | GSK Investigational Site | 2021-06-29 – 2023-10-28 |
| [NCT04133909](https://clinicaltrials.gov/study/NCT04133909) | Mepolizumab as Add-on Treatment IN Participants With COPD Characterized by Frequent Exacerbations and Eosinophil Level | Phase 3 | Completed | 806 | GSK Investigational Site | 2019-10-30 – 2024-08-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-mepolizumab-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 152267 | Nucala 100mg Injection | Vial of 1 Injection | Valid |
| 157788 | Nucala Injection | Pre-filled pen of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, mepolizumab is recorded as injectable products (Nucala). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-mepolizumab-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are valid single-ingredient registrations held by Glaxo SmithKline Pharmaceuticals Ltd." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-mepolizumab-1 -->

<!-- review:begin in-lf-20261225-mepolizumab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mepolizumab the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | pre-filled pen of 1 Injection | 1 |
| Strength (first ingredient only, as recorded) | Mepolizumab (100mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mepolizumab-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No drug interactions were found in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score and one case report in a different disease context (hypereosinophilic disorder with thrombotic microangiopathy). There are no registered trials and no mechanistic rationale for primary immune thrombocytopenia. Evidence is insufficient to justify further investment at this time.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India licences, since safety screening cannot proceed without them
- Detailed mechanism of action data (for example, from DrugBank)
- Evidence on whether eosinophils or IL-5 play a role in immune thrombocytopenia, such as translational studies or additional case series
- A targeted literature search for mepolizumab in immune-mediated cytopenias, to see whether any clinical signal exists
- Approved indication text for the India licences, to confirm the original indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nucala (mepolizumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fefb887c-e4ac-431e-8893-e9d1a5a63fea) |
| 2026-12-01 | "Both licences are valid single-ingredient registrations held by Glaxo SmithKline Pharmaceu" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

