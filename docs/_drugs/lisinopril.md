---
layout: default
title: Lisinopril
parent: Model Prediction Only (L5)
nav_order: 494
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Lisinopril"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome"]
description: "Lisinopril: predicted new indication Pulmonary hypertension with unclear multifactorial mechanism (evidence level L5). In India: at least 20 listed products"
---

# Lisinopril
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Lisinopril: Pulmonary hypertension with unclear multifactorial mechanism
{: .text-alpha }

## One-Sentence Summary

Lisinopril is an ACE inhibitor originally used to treat hypertension and myocardial infarction.
This prediction most likely reflects the closeness of the disease to the already-approved myocardial infarction indication, rather than a new therapeutic signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pulmonary hypertension with unclear multifactorial mechanism |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 (below the L3 level reached by chronic pulmonary heart disease) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lisinopril: "Lisinopril inhibits angiotensin-converting enzyme (ACE) in human subjects and animals. ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II. Angiotensin II also stimulates aldosterone secretion by the adrenal cortex." ([DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c), label version 2025-12-16; accessed 2026-11-19.) Based on known information, lisinopril belongs to the ACE inhibitor class. Its efficacy in hypertension and myocardial infarction is established, and ACE inhibition is known to reduce blood pressure and limit post-infarction cardiac remodeling.

Posterolateral myocardial infarction is an anatomical subtype of myocardial infarction, which is already an approved indication for lisinopril. The indication is therefore largely covered by the existing label. The high TxGNN score probably reflects ontology proximity to the approved indication, so this is not a true repurposing candidate in the strict sense.

Other high-scoring predictions follow the same pattern: posteroinferior and septal myocardial infarction, and malignant hypertensive renal disease and malignant renovascular hypertension, which are severe forms of hypertension. The mechanistic rationale for these is coherent, but they add little new information.

Several other predictions are less well supported:
- **Chronic pulmonary heart disease** has the most supporting literature (L3), consisting of two small lisinopril studies in cor pulmonale and pulmonary hypertension.
- **Pulmonary hypertension** (hypoxia-related and multifactorial) has only indirect evidence.
- **Braddock syndrome** and a rare familial hematuria–retinal arteriolar tortuosity syndrome are computational predictions only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for posterolateral myocardial infarction.

For reference, the most relevant literature found for other predicted indications is shown below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17047621](https://pubmed.ncbi.nlm.nih.gov/17047621/) | 2006 | Clinical study (design unconfirmed) | Kardiologiia | Lisinopril 10 mg/day attenuated pulmonary hypertension and improved right ventricular systolic function in patients with heart failure, ischaemic heart disease and COPD (chronic pulmonary heart disease) |
| [14524095](https://pubmed.ncbi.nlm.nih.gov/14524095/) | 2003 | Clinical study (likely uncontrolled) | Probl Tuberk Bolezn Legk | Lisinopril in chronic cor pulmonale; no abstract available (chronic pulmonary heart disease) |
| [39018146](https://pubmed.ncbi.nlm.nih.gov/39018146/) | 2024 | Case report | JPMA | ACE inhibitor plus coenzyme Q10 as adjunctive treatment in ventricular septal rupture after myocardial infarction (septal MI) |
| [10456287](https://pubmed.ncbi.nlm.nih.gov/10456287/) | 1999 | Ex vivo/animal | Fundam Clin Pharmacol | In isolated rat pulmonary arteries, endothelin rather than angiotensin II contributed to the hypoxic contractile response (pulmonary hypertension) |

<!-- review:begin in-lt-20261225-lisinopril-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Lisinopril is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05056727](https://clinicaltrials.gov/study/NCT05056727) | A Study to Evaluate the Effect of Sodium Zirconium Cyclosilicate on Chronic Kidney Disease (CKD) Progression in Participants With CKD and Hyperkalaemi… | Phase 3 | Terminated | 1112 | Research Site | 2021-09-30 – 2024-02-07 |
| [NCT01827878](https://clinicaltrials.gov/study/NCT01827878) | Bioequivalence Study of Lisinopril and Hydrochlorothiazide Tablets (20+25) mg Under Fed Conditions | Phase 1 | Completed | 48 | Accutest Research Lab (I) Pvt. Ltd. | 2012-10 – 2012-10 |
| [NCT01831700](https://clinicaltrials.gov/study/NCT01831700) | Bioequivalence Study of Lisinopril and Hydrochlorothiazide Tablets (20+25) mg Under Fasting Conditions | Phase 1 | Completed | 48 | Accutest Research Lab (I) Pvt. Ltd. | 2012-10 – 2012-10 |
| [NCT01735318](https://clinicaltrials.gov/study/NCT01735318) | Bioequivalence Study of Lisinopril Tablets 40 mg Under Fasting Condition | Phase 1 | Completed | 40 | Accutest Research Lab (I) Pvt. Ltd. | 2012-06 – 2012-08 |
| [NCT01735344](https://clinicaltrials.gov/study/NCT01735344) | Bioequivalence Study of Lisinopril Tablets 40 mg Under Fed Condition | Phase 1 | Completed | 40 | Accutest Research Lab (I) Pvt. Ltd. | 2012-06 – 2012-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-lisinopril-1 -->

## India Market Information

The licence records contain no approved indication text.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 6228 | Acemin Tablet | Strip of 10 tablets | Valid |
| 43835 | Cipril 2.5mg Tablet | Strip of 10 tablets | Valid |
| 64625 | DavaIndia Lisinopril 2.5mg Tablet | Strip of 10 tablets | Valid |
| 79396 | Es 5mg Tablet | Strip of 10 tablets | Valid |
| 79912 | Enzopril Tablet | Strip of 10 tablets | Valid |
| 118332 | K Pril 5mg Tablet | Strip of 10 tablets | Valid |
| 121497 | Listril 10 Tablet | Strip of 15 tablets | Valid |
| 121779 | Listril 2.5 Tablet | Strip of 15 tablets | Valid |
| 123445 | Listen 10mg Tablet | Strip of 10 tablets | Valid |
| 126708 | Lisonol 5mg Tablet | Strip of 10 tablets | Valid |
| 127967 | Lispro H 5mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 128096 | Lapril 10mg Tablet | Strip of 10 tablets | Valid |
| 128691 | Lisinace 5mg Tablet | Strip of 10 tablets | Valid |
| 129806 | Lisnop 2.5mg Tablet | Strip of 10 tablets | Valid |
| 130535 | Lisace 5mg Tablet | Strip of 10 tablets | Valid |
| 131358 | Lisace 10mg Tablet | Strip of 10 tablets | Valid |
| 131428 | Liprinor 5mg Tablet | Strip of 10 tablets | Valid |
| 132241 | Lisir 5mg Tablet | Strip of 10 tablets | Valid |
| 155057 | Nivant 20mg Tablet | Strip of 10 tablets | Valid |
| 169041 | Odopril 5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-lisinopril-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lisinopril the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Strength (first ingredient only, as recorded) | Lisinopril (5mg) | 9 |
| Strength (first ingredient only, as recorded) | Lisinopril (10mg) | 4 |
| Strength (first ingredient only, as recorded) | Lisinopril (2.5mg) | 4 |
| Strength (first ingredient only, as recorded) | Lisinopril (NA) | 2 |
| Strength (first ingredient only, as recorded) | Lisinopril (20mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lisinopril-1 -->

## Safety Considerations

- **Disease-level contraindication signals (knowledge graph, not label text)**: kidney disease, liver disease, pancreatitis, gallbladder disease, angioedema (including hereditary and ACE-inhibitor-induced forms), systemic lupus erythematosus, diabetes mellitus and diabetic ketoacidosis, potassium deficiency, neutropenia and agranulocytosis, aortic stenosis, hypotensive disorders, hyperparathyroidism, hepatic encephalopathy, connective tissue disease and bone disease.
- **Drug interactions**: 308 interactions were recorded. Major-level interactions include potassium citrate and potassium bicarbonate (risk of hyperkalaemia). Moderate-level interactions include corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), antidiabetic agents (metformin, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide), acetylsalicylic acid, morphine and bupropion.
- **Case-report signals**: severe hypotension and bradycardia with concomitant tizanidine (PMID 20852161), and a report of small bowel angioedema attributed to lisinopril (PMID 42226836).
- Hyperkalaemia and hypotension are also relevant.

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for the full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No subtype-specific trials or literature support it (evidence level L4).

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma source (a blocking gap for safety screening)
- Detailed mechanism of action data (from DrugBank)
- Confirmation that the existing myocardial infarction indication already covers this subtype, which would make a separate repurposing effort unnecessary
- If a genuine repurposing signal is wanted, consider chronic pulmonary heart disease (L3). This would require retrieving the full text of the two lisinopril studies and a controlled trial to confirm efficacy.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Qbrelis (lisinopril) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6e4e57-a489-4b36-b093-b93865d3717c) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

