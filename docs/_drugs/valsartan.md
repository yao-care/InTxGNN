---
layout: default
title: Valsartan
parent: Moderate Evidence (L3-L4)
nav_order: 880
evidence_level: L4
indication_count: 6
last_modified_at: 2026-11-24
description: "Valsartan: predicted new indication Malignant hypertensive renal disease (evidence level L4). Approved use: Hypertension (hypertensive disorder)"
monitor_inn: "Valsartan"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome", "chronic pulmonary heart disease", "Prinzmetal angina"]
---

# Valsartan
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **6** 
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

## Valsartan: From Hypertension to Malignant Hypertensive Renal Disease
{: .text-alpha }

## One-Sentence Summary

Valsartan is an angiotensin II receptor blocker originally used to treat hypertension.
The TxGNN model predicts it may be useful for **malignant hypertensive renal disease**,
but the supporting evidence is thin: **no clinical trials** and **1 publication** (a preclinical study of a different drug) were found for this indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (hypertensive disorder) |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L4 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for valsartan: "Angiotensin II is formed from angiotensin I in a reaction catalyzed by angiotensin-converting enzyme (ACE, kininase II). Angiotensin II is the principal pressor agent of the renin-angiotensin system, with effects that include vasoconstriction, stimulation of synthesis and release of aldosterone, cardiac stimulation, and renal reabsorption of sodium. […] Diovan (valsartan) blocks the vasoconstrictor and aldosterone-secreting effects of angiotensin II by selectively blocking the binding of angiotensin II to the AT 1 receptor in many tissues, such as vascular smooth muscle and the adrenal gland." ([DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213), label version 2026-08-11; accessed 2026-11-19.) Based on known information, valsartan is an angiotensin II type 1 (AT1) receptor blocker. Its efficacy in hypertension is established, and mechanistically it may be applicable to malignant hypertensive renal disease.

Angiotensin II-driven vascular and renal injury is central to malignant nephrosclerosis, so blocking the AT1 receptor is a plausible approach and sits close to the original hypertension indication. The only retrieved paper, however, studies avosentan (an endothelin antagonist) in hypertensive nephropathy in rats, not valsartan. It therefore gives only indirect support.

Other predicted indications were also reviewed:
- **Malignant renovascular hypertension** (L4): A 2001 animal study found AT1 receptor blockade prevented lethal malignant hypertension. This is indirect preclinical support. Bilateral renal artery stenosis is a known safety concern for this drug class.
- **Pulmonary hypertension due to lung disease/hypoxia** (L4): Evidence is preclinical and mostly involves sacubitril/valsartan rather than valsartan alone.
- **Chronic pulmonary heart disease** (L4): One preclinical paper suggests angiotensin receptor-neprilysin inhibition attenuates right ventricular remodeling in pulmonary hypertension. The rest of the literature concerns heart failure.
- **Pulmonary hypertension with unclear multifactorial mechanism, Braddock syndrome, Prinzmetal angina** (L5): Prediction only, with no credible supporting evidence.

## Clinical Trial Evidence

No clinical trials are registered for the lead predicted indication, malignant hypertensive renal disease.

For the sixth-ranked prediction, chronic pulmonary heart disease, one trial was retrieved, but it is only tangentially related:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02966665](https://clinicaltrials.gov/study/NCT02966665) | Phase 1 | Recruiting | 420 | Vascular function and exercise rehabilitation in hypertension; does not appear to test valsartan or target this indication |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [24368192](https://pubmed.ncbi.nlm.nih.gov/24368192/) | 2014 | Preclinical (animal) | Pharmacological Research | Avosentan (endothelin antagonist, not valsartan) protected against hypertensive nephropathy in transgenic rats at doses that did not cause fluid retention |

Related literature for other predicted indications:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11560862](https://pubmed.ncbi.nlm.nih.gov/11560862/) | 2001 | Preclinical (animal) | Circulation | AT1 receptor blockade prevented lethal malignant hypertension, related to reduced kidney inflammation (malignant renovascular hypertension) |
| [32552157](https://pubmed.ncbi.nlm.nih.gov/32552157/) | 2020 | Preclinical (animal) | J Am Heart Assoc | Sacubitril/valsartan attenuated right ventricular remodeling in pulmonary hypertension |
| [22377232](https://pubmed.ncbi.nlm.nih.gov/22377232/) | 2012 | Preclinical (animal) | Diabetes Res Clin Pract | Valsartan inhibited the HIF-1α pathway and reduced renal interstitial fibrosis in diabetic rats |
| [36719525](https://pubmed.ncbi.nlm.nih.gov/36719525/) | 2023 | Preclinical (animal) | Sleep & Breathing | Sacubitril/valsartan mitigated intermittent-hypoxia-related gut microbiota changes and aortic injury |
| [39210725](https://pubmed.ncbi.nlm.nih.gov/39210725/) | 2024 | Post hoc RCT analysis | JAMA Cardiology | Sacubitril/valsartan and all-cause hospitalizations in heart failure (indirect relevance) |

<!-- review:begin in-lt-20261225-valsartan-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Valsartan is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00500604](https://clinicaltrials.gov/study/NCT00500604) | Efficacy of Irbesartan/Hydrochlorothiazide Versus Valsartan/Hydrochlorothiazide in Mild to Moderate Hypertension | Phase 4 | Completed | 1617 | Sanofi-Aventis Administrative Office | 2007-07 – 2010-01 |
| [NCT02924727](https://clinicaltrials.gov/study/NCT02924727) | Prospective ARNI vs ACE Inhibitor Trial to DetermIne Superiority in Reducing Heart Failure Events After MI | Phase 3 | Completed | 5669 | Novartis Investigative Site | 2016-12-09 – 2021-02-26 |
| [NCT01920711](https://clinicaltrials.gov/study/NCT01920711) | Efficacy and Safety of LCZ696 Compared to Valsartan, on Morbidity and Mortality in Heart Failure Patients With Preserved Ejection Fraction | Phase 3 | Completed | 4822 | Novartis Investigative Site | 2014-07-18 – 2019-06-07 |
| [NCT03066804](https://clinicaltrials.gov/study/NCT03066804) | A Randomized, Double-blind Controlled Study Comparing LCZ696 to Medical Therapy for Comorbidities in HFpEF Patients | Phase 3 | Completed | 2572 | Novartis Investigative Site | 2017-08-22 – 2019-10-28 |
| [NCT05056727](https://clinicaltrials.gov/study/NCT05056727) | A Study to Evaluate the Effect of Sodium Zirconium Cyclosilicate on Chronic Kidney Disease (CKD) Progression in Participants With CKD and Hyperkalaemi… | Phase 3 | Terminated | 1112 | Research Site | 2021-09-30 – 2024-02-07 |
| [NCT00433836](https://clinicaltrials.gov/study/NCT00433836) | Effect of Valsartan Compared to Enalapril on Sitting Systolic Blood Pressure in Children With High Blood Pressure | Phase 3 | Completed | 300 | Sites in India | 2007-01 – 2009-02 |
| [NCT00446511](https://clinicaltrials.gov/study/NCT00446511) | Extension Study to Assess Long Term Safety, Tolerability, and Efficacy of Valsartan and Enalapril Combined and Alone in Children With Hypertension | Phase 3 | Completed | 250 | Sites in India | 2007-06 – 2009-06 |
| [NCT03785405](https://clinicaltrials.gov/study/NCT03785405) | Open-label Extension Study to Evaluate Long-term Safety of Sacubitril/Valsartan in Pediatric Patients With HF | Phase 3 | Completed | 216 | Novartis Investigative Site | 2019-05-02 – 2023-12-29 |
| [NCT00548067](https://clinicaltrials.gov/study/NCT00548067) | Pharmacokinetic Drug Interaction Study Following Co-administration of Valsartan, Hydrochlorothiazide and Amlodipine in Patients With Hypertension | Phase 3 | Completed | 111 | Novartis Investigative Site | 2007-09 – 2008-03 |
| [NCT00435162](https://clinicaltrials.gov/study/NCT00435162) | Dose Response of Valsartan on Sitting Systolic Blood Pressure in Children 6 Months - 5 Years of Age With High Blood Pressure | Phase 3 | Completed | 74 | Sites in India | 2007-03 – 2009-01 |
| [NCT00457626](https://clinicaltrials.gov/study/NCT00457626) | A Study to Evaluate the Long-term Use of Valsartan in Children 6 Months to 5 Years Old With Hypertension | Phase 3 | Completed | 66 | Novartis Investigative Site | 2007-04-09 – 2009-05-25 |
| [NCT01281306](https://clinicaltrials.gov/study/NCT01281306) | An 8-week Study to Evaluate the Dose Response of AHU377 in Combination With Valsartan 320 mg in Patients With Mild-to-moderate Systolic Hypertension | Phase 2 | Completed | 910 | Novartis Investigative Site | 2011-01 – 2011-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 18 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-valsartan-1 -->

## India Market Information

Valsartan is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available in the data compiled for this report.

<!-- review:begin in-lic-20261124c-valsartan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Valsartan is marketed in India with 20 valid single-ingredient registrations." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-valsartan-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 36075 | Co-Diovan 80/12.5 Tablet | Strip of 14 tablets | Valid |
| 37661 | CO Diovan Fct 160/25 Tablet | Strip of 14 tablets | Valid |
| 58946 | Diovan 80 Tablet | Strip of 14 tablets | Valid |
| 62780 | Diovaal 160mg Tablet | Strip of 10 tablets | Valid |
| 64572 | DavaIndia Valsartan 40mg Tablet | Strip of 10 tablets | Valid |
| 64720 | Diovan 160 Tablet | Strip of 28 tablets | Valid |
| 64844 | DavaIndia Valsartan+Hydrochlorothiazide 80mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 65230 | Diovaal 80 Tablet | Strip of 10 tablets | Valid |
| 208126 | Starval 160mg Capsule | Strip of 10 capsules | Valid |
| 233540 | Valent 80 Tablet | Strip of 10 tablets | Valid |
| 233815 | Valembic 80mg Tablet | Strip of 10 tablets | Valid |
| 233972 | Valzaar-H Tablet | Strip of 15 tablets | Valid |
| 234290 | Valzaar-H Tablet | Strip of 10 tablets | Valid |
| 234539 | Valembic 160mg Tablet | Strip of 10 tablets | Valid |
| 235449 | Valfect 40mg Tablet | Strip of 10 tablets | Valid |
| 237304 | Valfect H 80mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 237912 | Valembic H 160mg/12.5mg Tablet | Strip of 10 tablets | Valid |
| 238241 | Valsamen 80mg Tablet | Strip of 10 tablets | Valid |
| 238610 | Valodil 80 Tablet | Strip of 10 tablets | Valid |
| 239001 | Valsamen 40mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-valsartan-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Valsartan the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 14 |
| Pack and dosage form | strip of 14 tablets | 3 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Pack and dosage form | strip of 28 tablets | 1 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Strength (first ingredient only, as recorded) | Valsartan (80mg) | 11 |
| Strength (first ingredient only, as recorded) | Valsartan (160mg) | 6 |
| Strength (first ingredient only, as recorded) | Valsartan (40mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-valsartan-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for full safety information.

- **Disease contraindications (from a knowledge graph, not label text)**: Items flagged include liver failure and liver disease, pancreatitis, gallbladder disease, angioedema (including hereditary and ACE/RAAS-blocker-induced forms), systemic lupus erythematosus, diabetes and diabetic ketoacidosis, gout, hypotensive disorder, anuria, impaired renal function, renal artery obstruction, neutropenia/agranulocytosis, and electrolyte or mineral disorders (potassium deficiency, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease). These should be verified against the official label.
- **Drug Interactions**: 254 interactions were recorded. The **Major** interactions among those listed are with **potassium bicarbonate** and **potassium chloride** (risk of hyperkalaemia). **Moderate** interactions include hydrocortisone, eluxadoline, exenatide, polyethylene glycol with electrolytes, and numerous insulin products.
- Bilateral renal artery stenosis is a known safety concern for this drug class, which is directly relevant to the renovascular hypertension prediction.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9997), and the AT1-blockade mechanism is plausible. But there are no clinical trials, and the only retrieved paper is an animal study of a different drug. Evidence is at the L4 level for the top predictions and L5 for several others, so the score alone cannot justify moving forward.

**To proceed, the following is needed:**
- Clinical or valsartan-specific preclinical data in malignant hypertensive nephrosclerosis (and renovascular hypertension)
- Mechanism of action data to strengthen the mechanistic-link analysis
- Package insert warnings and contraindications from the Indian regulatory source, which are needed for safety screening
- A safety assessment for patients with renal impairment, renal artery stenosis, or hyperkalaemia risk, given the renal focus of the lead indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Diovan (valsartan) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5ddba454-f3e6-43c2-a7a6-58365d297213) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

