---
layout: default
title: Dronedarone
parent: Model Prediction Only (L5)
nav_order: 292
evidence_level: L5
indication_count: 9
monitor_inn: "Dronedarone"
predicted_indications: ["stroke disorder", "ABri amyloidosis", "cerebrovascular disorder", "brain stem infarction", "sick sinus syndrome 2, autosomal dominant", "duodenal obstruction", "cerebral artery occlusion", "sarcoglycanopathy", "Wildervanck syndrome"]
last_modified_at: 2026-11-24
description: "Dronedarone: predicted new indication stroke disorder (evidence level L5). In India: 1 listed product (1 not discontinued)"
---

# Dronedarone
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

## Dronedarone: multichannel-blocking antiarrhythmic → stroke disorder
{: .text-alpha }

## One-Sentence Summary

Dronedarone is a multichannel-blocking antiarrhythmic drug.
The TxGNN model predicts it may be relevant for **stroke disorder**, but the supporting material is indirect: **no registered clinical trials** and **20 publications** that mostly concern atrial fibrillation rather than stroke as a primary endpoint.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | stroke disorder |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dronedarone: "The mechanism of action of dronedarone is unknown. Dronedarone has antiarrhythmic properties belonging to all four Vaughan-Williams classes, but the contribution of each of these activities to the clinical effect is unknown." ([DailyMed: Multaq (dronedarone) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bd4006a-8bad-4909-ac6d-b6d84390155c), label version 2026-01-27; accessed 2026-11-19.) Literature describes dronedarone as a multichannel-blocking antiarrhythmic, structurally related to amiodarone but without iodine. It inhibits sodium, potassium and calcium currents and has antiadrenergic effects.

Atrial fibrillation is a major cause of cardioembolic stroke. If dronedarone helps stroke outcomes, the most plausible route is indirect, through rhythm or rate control in patients with atrial fibrillation. Secondary analyses of the ATHENA trial suggested lower stroke rates in paroxysmal or persistent atrial fibrillation. One laboratory study also reported anticoagulant and antiplatelet effects independent of rhythm control.

These findings come from atrial fibrillation populations and post-hoc analyses, not from trials in which stroke itself was the studied disease. Accordingly, no cited study directly addresses stroke disorder as the target condition, and the evidence level is L5. The high score mainly reflects network proximity between atrial fibrillation and stroke, and it is not independent clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The publications below were compiled for this prediction. Most are reviews, guidelines or atrial fibrillation studies.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40387892](https://pubmed.ncbi.nlm.nih.gov/40387892/) | 2025 | RCT post-hoc analysis | Clin Res Cardiol | Long-term safety and efficacy of amiodarone and dronedarone for early rhythm control in EAST-AFNET 4 |
| [22082198](https://pubmed.ncbi.nlm.nih.gov/22082198/) | 2011 | RCT (PALLAS) | N Engl J Med | Dronedarone in high-risk permanent atrial fibrillation; tested whether it reduces major vascular events |
| [35293087](https://pubmed.ncbi.nlm.nih.gov/35293087/) | 2022 | Post-hoc analysis | Eur J Heart Fail | ATHENA analysis of atrial fibrillation with preserved or mildly reduced ejection fraction heart failure |
| [37485722](https://pubmed.ncbi.nlm.nih.gov/37485722/) | 2023 | Cohort | Circ Arrhythm Electrophysiol | Dronedarone vs sotalol in antiarrhythmic-naive veterans with atrial fibrillation |
| [28992468](https://pubmed.ncbi.nlm.nih.gov/28992468/) | 2017 | Experimental | Atherosclerosis | Anticoagulant and antiplatelet effects independent of antiarrhythmic action; ATHENA reported fewer strokes and transient ischemic attacks |
| [28496906](https://pubmed.ncbi.nlm.nih.gov/28496906/) | 2013 | Retrospective cohort | J Atr Fibrillation | Real-world risk of cardiovascular events, stroke and heart failure vs amiodarone and other antiarrhythmics |
| [38782070](https://pubmed.ncbi.nlm.nih.gov/38782070/) | 2024 | Cohort | Int J Cardiol | Antiarrhythmic drugs and cardiovascular outcomes in atrial fibrillation with coronary artery disease |
| [20730068](https://pubmed.ncbi.nlm.nih.gov/20730068/) | 2010 | Review | Vasc Health Risk Manag | Approval and efficacy of dronedarone; post hoc ATHENA data suggest lower stroke risk, with safety concerns |
| [21370206](https://pubmed.ncbi.nlm.nih.gov/21370206/) | 2011 | Review | Swiss Med Wkly | Dronedarone for atrial fibrillation management |
| [22433576](https://pubmed.ncbi.nlm.nih.gov/22433576/) | 2012 | Guideline | Can J Cardiol | Canadian guideline update on stroke prevention and rate/rhythm control in atrial fibrillation |

<!-- review:begin in-lt-20261225-dronedarone-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dronedarone is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00174785](https://clinicaltrials.gov/study/NCT00174785) | A Trial With Dronedarone to Prevent Hospitalization or Death in Patients With Atrial Fibrillation | Phase 3 | Completed | 4628 | Sanofi-Aventis Administrative Office | 2005-06 – 2008-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-dronedarone-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 64181 | Dilsave 400mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-dronedarone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dronedarone the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 1 |
| Strength (first ingredient only, as recorded) | Dronedarone (400mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dronedarone-1 -->

## Safety Considerations

- **Contraindication-related conditions:** Related records list long QT syndrome (including familial), torsades de pointes, liver failure, potassium deficiency, atrioventricular block and sick sinus syndrome (including familial). These are not label text.
- **Drug Interactions:** 253 interactions were recorded. Major-level examples include hydrocortisone, amphotericin B (including lipid complex, cholesteryl sulfate and liposomal forms), loperamide, clarithromycin, picosulfuric acid, polyethylene glycol (3350 with electrolytes) and dolasetron. Moderate-level examples include famotidine, alvimopan, aprepitant, dexamethasone, bisacodyl, budesonide, cimetidine, saxagliptin and castor oil.
- **Other concerns from the literature:** Harm was seen in permanent atrial fibrillation and heart failure (PALLAS). Dronedarone also interacts with direct oral anticoagulants, which matters for stroke and bleeding risk.

Please also refer to the package insert, as warnings are not recorded in the local data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No registered trial and no cited study directly examines dronedarone in stroke disorder. The stroke-related signals come from post-hoc analyses in atrial fibrillation populations, and the safety signal in permanent atrial fibrillation and heart failure restricts extrapolation.

**To proceed, the following is needed:**
- A trial or well-designed study with stroke as the primary outcome
- Clear definition of the patient group (for example paroxysmal or persistent atrial fibrillation, excluding permanent atrial fibrillation and heart failure)
- Detailed mechanism of action data
- The package insert warnings and contraindications for the marketed product
- An assessment of interactions with anticoagulants

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Multaq (dronedarone) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3bd4006a-8bad-4909-ac6d-b6d84390155c) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

