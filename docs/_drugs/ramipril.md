---
layout: default
title: Ramipril
parent: Model Prediction Only (L5)
nav_order: 722
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Ramipril"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "brain stem infarction", "Prinzmetal angina", "intracerebral hemorrhage", "ABri amyloidosis", "cerebral artery occlusion"]
description: "Ramipril: predicted new indication Pulmonary hypertension with unclear multifactorial mechanism (evidence level L5). In India: at least 20 listed products"
---

# Ramipril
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

## Ramipril: Pulmonary hypertension with unclear multifactorial mechanism
{: .text-alpha }

## One-Sentence Summary

Ramipril is an ACE inhibitor originally used to treat hypertension and to reduce stroke and cerebrovascular risk.
The TxGNN model predicts it may be effective for **pulmonary hypertension with unclear multifactorial mechanism**,
but **no clinical trials and no publications** currently support this specific prediction; it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pulmonary hypertension with unclear multifactorial mechanism |
| TxGNN Prediction Score | 0.9993 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ramipril: "Ramipril and ramiprilat inhibit ACE in human subjects and animals. Angiotensin converting enzyme is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59), label version 2026-11-11; accessed 2026-11-19.) Based on general knowledge, ramipril is an ACE inhibitor: it lowers angiotensin II, which reduces vasoconstriction and may influence vascular remodeling. Its efficacy in systemic hypertension and cerebrovascular risk reduction is established.

Pulmonary vascular tone and remodeling are also influenced by the renin-angiotensin system, so a mechanistic link is plausible. However, systemic hypertension does not establish efficacy in pulmonary hypertension, and no trial or publication was found for this exact predicted condition. The very high TxGNN score should be read as a network-based signal, not as evidence of efficacy.

A related predicted condition, **pulmonary hypertension owing to lung disease and/or hypoxia** (same score, 0.9993), has some indirect support. A rat study (PMID 9200213) found that ramipril attenuated the effects of chronic hypoxia on pulmonary blood vessels. This is preclinical only, and no human trials were found.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature was retrieved for the top-ranked prediction. The closest related papers, retrieved for the hypoxia-related pulmonary hypertension prediction, are listed below. Most of the other papers retrieved for that condition were off-topic.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9200213](https://pubmed.ncbi.nlm.nih.gov/9200213/) | 1996 | Preclinical (animal) | Physiological Research | In rats exposed to chronic hypoxia, ramipril lowered baseline pulmonary perfusion pressure and attenuated hypoxic pulmonary vascular changes |
| [12069940](https://pubmed.ncbi.nlm.nih.gov/12069940/) | 2002 | Preclinical (animal) | Am J Physiol Regul Integr Comp Physiol | Renin-angiotensinogen transgenic rats showed decreased susceptibility of cardiac function to hypoxia-reoxygenation, supporting a role for the renin-angiotensin system in hypoxic injury |

<!-- review:begin in-lt-20261225-ramipril-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ramipril is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00631917](https://clinicaltrials.gov/study/NCT00631917) | A Study Evaluating the Gastrointestinal (GI) Safety and Tolerability of Aliskiren Compared to Ramipril in Essential Hypertension | Phase 4 | Completed | 774 | Investigative Site | 2008-02 – 2009-09 |
| [NCT02924727](https://clinicaltrials.gov/study/NCT02924727) | Prospective ARNI vs ACE Inhibitor Trial to DetermIne Superiority in Reducing Heart Failure Events After MI | Phase 3 | Completed | 5669 | Novartis Investigative Site | 2016-12-09 – 2021-02-26 |
| [NCT00529451](https://clinicaltrials.gov/study/NCT00529451) | Safety and Efficacy of Aliskiren 300 mg, 150 mg and 75 mg in Patients With Essential Hypertension Compared to Ramipril 5 mg | Phase 3 | Completed | 1613 | Novartis Investigative Sites | 2007-09 – 2008-07 |
| [NCT00389519](https://clinicaltrials.gov/study/NCT00389519) | A Study of the Effectiveness and Safety of Ramipril in the Treatment of Hypertension in Children and Adolescents | Phase 3 | Terminated | 422 | Gujarat Kidney Foundation, Jivraj Mehta Hospital · Heart Care Clinic · St. John's Hospital and 10 more | 2006-10 – 2007-11 |
| [NCT00738660](https://clinicaltrials.gov/study/NCT00738660) | Efficacy of Telmisartan and the Combination of Telmisartan and Ramipril in type1 Diabetes Patients With Nephropathy | Phase 3 | Completed | 30 | Post Graduate Institute of Medical Education and Research | 2007-02 – 2008-05 |
| [NCT00443794](https://clinicaltrials.gov/study/NCT00443794) | The Indian POLYCAP Study (TIPS) | N/A | Completed | 2050 | Aditya nursing Home · Gowri Gopal Nursing Home · Apollo Hospital and 50 more | 2007-03 – 2008-10 |
| [NCT00879476](https://clinicaltrials.gov/study/NCT00879476) | Bioequivalence Study of Ramipril 10 mg Capsules Under Fasting Conditions | N/A | Completed | 68 | Ranbaxy Clinical Pharmacology Unit, Ranbaxy Laboratories Limited | 2007-01 – 2007-03 |
| [NCT01164761](https://clinicaltrials.gov/study/NCT01164761) | Bioavailability Study of Ramipril 10 mg Capsules of Dr. Reddy's Laboratories Limited Under Fasting Conditions | Phase 1 | Completed | 54 | Lambda Therapeutic Research Limited | 2005-09 – 2005-10 |
| [NCT01164774](https://clinicaltrials.gov/study/NCT01164774) | Bioavailability Study of Ramipril 10 mg Capsules of Dr. Reddy's Laboratories Limited, Under Non-Fasting Conditions | Phase 1 | Completed | 54 | Lambda Therapeutic Research Limited | 2005-10 – 2005-11 |
| [NCT00879788](https://clinicaltrials.gov/study/NCT00879788) | Bioequivalence Study of Ramipril 10 mg Capsules Under Fed Conditions | N/A | Completed | 32 | Clinical Pharmacology Unit, Majeedia Hospital (2nd Floor) | 2006-10 – 2007-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ramipril-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available in the licence records.

<!-- review:begin in-lic-20261124c-ramipril-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Ramipril has 20 valid single-ingredient registrations in India (none cancelled)." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-ramipril-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 11933 | Acepril 2.5mg Tablet | Strip of 10 tablets | Valid |
| 43915 | Cardika 2.5mg Capsule | Strip of 6 capsules | Valid |
| 44093 | Conram 5mg Tablet | Strip of 10 tablets | Valid |
| 75799 | Eldapril 10mg Tablet | Strip of 10 tablets | Valid |
| 83942 | Etoril H 5mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 161278 | Nexrami 1.25mg Tablet | Strip of 10 tablets | Valid |
| 179098 | Preventopril 5 Tablet | Strip of 10 tablets | Valid |
| 186679 | Ramisave 10 Capsule | Strip of 10 capsules | Valid |
| 188450 | Ramisave H 5 Capsule | Strip of 10 capsules | Valid |
| 188776 | Rpl 5mg Tablet | Strip of 10 tablets | Valid |
| 193410 | Rpl 2.5mg Tablet | Strip of 10 tablets | Valid |
| 194914 | Ramimata H 10mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 195861 | Ramey 1.25mg Capsule | Strip of 10 capsules | Valid |
| 196297 | Ramifid H 5mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 197088 | Ramic 2.5mg Tablet | Strip of 10 tablets | Valid |
| 197890 | Ramiwon 5mg Tablet | Strip of 10 tablets | Valid |
| 207058 | Servace 5mg Capsule | Strip of 10 capsules | Valid |
| 221997 | Thiazide-R 2.5mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 229465 | Topril 1.25mg Capsule | Strip of 10 capsules | Valid |
| 251832 | Zorem Plus 5mg/50mg/12.5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral tablets or capsules.

<!-- review:begin in-lf-20261225-ramipril-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ramipril the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 14 |
| Pack and dosage form | strip of 10 capsules | 5 |
| Pack and dosage form | strip of 6 capsules | 1 |
| Strength (first ingredient only, as recorded) | Ramipril (5mg) | 9 |
| Strength (first ingredient only, as recorded) | Ramipril (2.5mg) | 5 |
| Strength (first ingredient only, as recorded) | Ramipril (10mg) | 3 |
| Strength (first ingredient only, as recorded) | Ramipril (1.25mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ramipril-1 -->

## Safety Considerations

- **Contraindication signals (knowledge graph, not label text)**: kidney disease, liver disease, gallbladder disease, renal artery obstruction, hypotensive disorder, hereditary angioedema, neutropenia and agranulocytosis, systemic lupus erythematosus, scleroderma and systemic sclerosis, connective tissue disease, bone and cartilage disease.
- **Drug Interactions**: 283 interactions were recorded. Major-level interactions include **potassium citrate** and **potassium bicarbonate** (hyperkalaemia risk). Moderate-level interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), antidiabetic agents (metformin, glimepiride, chlorpropamide, alogliptin, and the SGLT2 inhibitors canagliflozin, dapagliflozin, empagliflozin), acetylsalicylic acid, morphine, bupropion, and dronabinol.

Package insert warnings and contraindications were not available. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no clinical trials or publications for this exact condition. Indirect preclinical evidence exists only for the hypoxia-related form of pulmonary hypertension. No human data support efficacy, and the safety profile in this setting has not been assessed.

**To proceed, the following is needed:**
- Human clinical data (trials or observational studies) for ramipril in pulmonary hypertension, ideally by subtype
- Mechanism of action data and a clearer mechanistic-link analysis
- Package insert warnings and contraindications from the India regulatory source
- Safety assessment for pulmonary hypertension populations, including blood pressure, renal function, and potassium monitoring
- Comparison with established pulmonary hypertension therapies to define any added value

**Other predictions of note (all Hold or Research Question):**
- Most other top predictions are either close to existing indications (malignant renovascular hypertension, malignant hypertensive renal disease, brain stem infarction) or have no supporting data (Braddock syndrome, ABri amyloidosis, Prinzmetal angina).
- Intracerebral hemorrhage (L4) has only preclinical support, and safety in acute hemorrhage would need dedicated assessment.
- Cerebral artery occlusion (L4, "Research Question") is the most developed lead, with one small clinical study of cerebral blood flow (PMID 8797135) plus animal data. The animal data are mixed, and candesartan outperformed ramipril in one study (PMID 18300867).

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: ramipril prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=245d3580-77c6-4c0f-b324-c8514b792c59) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

