---
layout: default
title: Dobutamine
parent: Model Prediction Only (L5)
nav_order: 278
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dobutamine: predicted new indication Alopecia (evidence level L5). Approved use: Not stated in the India license data compiled for this report"
monitor_inn: "Dobutamine"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "open-angle glaucoma", "Raynaud disease", "primary hereditary glaucoma", "headache disorder", "hypertrichosis (disease)", "migraine disorder"]
---

# Dobutamine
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

## Dobutamine: From Acute Cardiac Decompensation to Alopecia
{: .text-alpha }

## One-Sentence Summary

Dobutamine is an injectable beta-1 adrenergic inotrope, used in hospital settings to support heart function.
The TxGNN model predicts it may be effective for **alopecia**, but the prediction has **no registered clinical trials** and **no relevant supporting publications**.
The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, rather than a real therapeutic signal.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India license data compiled for this report |
| Predicted New Indication | Alopecia |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for dobutamine: "Dobutamine hydrochloride is a direct-acting inotropic agent whose primary activity results from stimulation of the beta-receptors of the heart while producing comparatively mild chronotropic, hypertensive, arrhythmogenic, and vasodilative effects. It does not cause the release of endogenous norepinephrine, as does dopamine." ([DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead), label version 2023-09-08; accessed 2026-11-19.) Based on general pharmacology, dobutamine is a beta-1 adrenergic agonist (inotrope) given by intravenous infusion. It is generally used for short-term cardiac support.

The prediction is **not mechanistically convincing**. Dobutamine has no known role in hair follicle biology. The one publication retrieved is a veterinary case report of heart failure caused by minoxidil intoxication in a cat. Dobutamine was used there only to treat hypotension. It describes the cardiotoxicity of a hair-growth drug and says nothing about dobutamine treating alopecia. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Minoxidil is a vasodilator used for alopecia.

The other predicted indications are no stronger. They include hypotrichosis simplex of the scalp, congenital hypotrichosis milia, diffuse alopecia areata, open-angle glaucoma, Raynaud disease, headache disorder, hypertrichosis and migraine disorder. All are rated L5 and Hold, with no trials and no therapeutic literature.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41046802](https://pubmed.ncbi.nlm.nih.gov/41046802/) | 2025 | Case report (veterinary) | Journal of Veterinary Cardiology | Heart failure from minoxidil intoxication in a cat; dobutamine was used to manage hypotension. It is not evidence of efficacy for alopecia. |

---

## India Market Information

The recorded products are injectables. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The license data compiled for this report contains no approved indication text.

<!-- review:begin in-lic-20261201p-dobutamine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are single-ingredient injectables with valid status." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-dobutamine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 33298 | Butim 250mg Injection | Ampoule of 5 ml Injection | Valid |
| 42217 | Cardiject 50mg Injection | Vial of 4 ml Injection | Valid |
| 43828 | Cardiforce 250mg Injection | Vial of 20 ml Injection | Valid |
| 48113 | Cardigen Injection | Ampoule of 5 ml Injection | Valid |
| 58920 | Dotamin 250mg Injection | Vial of 5 ml Injection | Valid |
| 59465 | Dobutrex 250mg Injection | Vial of 50 ml Injection | Valid |
| 60084 | Dobutam Injection | Ampoule of 5 ml Injection | Valid |
| 61637 | Dobutam 250mg Injection | Vial of 5 ml Injection | Valid |
| 66998 | Dobutam 40mg Injection | Vial of 1 Injection | Valid |
| 67501 | Dobutrust 250mg Injection | Vial of 1 Injection | Valid |
| 67800 | Dobier S 50mg Injection | Vial of 5 ml Injection | Valid |
| 68046 | Dobutin 250mg Injection | Vial of 1 Injection | Valid |
| 69178 | Dobion 250mg Injection | Vial of 1 Injection | Valid |
| 69815 | Dobucef 250mg Injection | Vial of 5 ml Injection | Valid |
| 70802 | Dobunes Lypho 250mg Injection | Vial of 20 ml Injection | Valid |
| 71113 | Dobutrop 250mg Injection | Vial of 1 Injection | Valid |
| 71255 | Dobusyn 250mg Injection | Vial of 5 ml Injection | Valid |
| 71690 | Dobutrop 50mg Injection | Vial of 5 ml Injection | Valid |
| 72210 | Dobutasys 250mg Injection | Vial of 5 ml Injection | Valid |
| 228642 | Ton H 250mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-dobutamine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dobutamine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 5 ml Injection | 7 |
| Pack and dosage form | vial of 1 Injection | 6 |
| Pack and dosage form | ampoule of 5 ml Injection | 3 |
| Pack and dosage form | vial of 20 ml Injection | 2 |
| Pack and dosage form | vial of 50 ml Injection | 1 |
| Pack and dosage form | vial of 4 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Dobutamine (250mg) | 15 |
| Strength (first ingredient only, as recorded) | Dobutamine (50mg) | 4 |
| Strength (first ingredient only, as recorded) | Dobutamine (40mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dobutamine-1 -->

## Safety Considerations

- **Disease contraindications flagged in the knowledge graph** (derived from graph edges, not label text): hypertension and hypertensive disorder, atrial fibrillation, aortic stenosis (including aortic valve disease and supravalvular aortic stenosis), myocardial infarction and coronary thrombosis, hypertrophic cardiomyopathy (including the familial form), potassium deficiency disease, and hemoglobinopathy.
- **Drug interactions**: 99 interactions were identified in total. All 20 listed are rated Moderate. Many involve glucose-lowering agents, including acarbose, metformin, pioglitazone, canagliflozin, dapagliflozin, empagliflozin, linagliptin, semaglutide, liraglutide, repaglinide, chlorpropamide and insulins. Others include cimetidine, vancomycin, phentermine and diethylpropion.

Package insert warnings and contraindications were not available, so please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone (L5). There are no clinical trials and no therapeutic literature, and there is no plausible mechanism linking a beta-1 agonist given by IV infusion to hair disorders. The only paper is a veterinary report about minoxidil toxicity. The knowledge-graph contraindications also include several cardiovascular conditions.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma source (a blocking gap for safety screening)
- Mechanism of action data for dobutamine
- A credible mechanistic hypothesis and preclinical data for hair-related disorders
- Assessment of route compatibility, since dobutamine is available only as an injectable, and of benefit-risk for a non-life-threatening condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dobutamine Hydrochloride In Dextrose (dobutamine hydrochloride) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6b17b98b-e06d-42ed-925f-69aa2699dead) |
| 2026-12-01 | "All 20 registrations are single-ingredient injectables with valid status." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

