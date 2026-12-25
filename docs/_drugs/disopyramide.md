---
layout: default
title: Disopyramide
parent: Model Prediction Only (L5)
nav_order: 277
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Disopyramide: predicted new indication Tourette syndrome (evidence level L5). Approved use: Not stated in the India license data (the drug's known use is as an a…"
monitor_inn: "Disopyramide"
predicted_indications: ["Tourette syndrome", "attention deficit-hyperactivity disorder", "trichotillomania", "attention deficit hyperactivity disorder, inattentive type", "faciodigitogenital syndrome", "specific developmental disorder", "idiopathic neonatal atrial flutter", "chondromyxoid fibroma", "multifocal atrial tachycardia (disease)", "trigeminal nerve neoplasm"]
---

# Disopyramide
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

## Disopyramide: From Cardiac Arrhythmia to Tourette Syndrome
{: .text-alpha }

## One-Sentence Summary

Disopyramide is a class Ia antiarrhythmic (sodium channel blocker with anticholinergic activity) listed in the Indian Medicine Dataset as Norpace New Capsule. The TxGNN model (deep learning) predicts it may be effective for **Tourette syndrome**, but there are currently **0 clinical trials** and **0 publications** supporting this prediction. The score comes from the TxGNN model and may reflect similarities the model learned between related diseases, not biological evidence, and there is no pharmacological rationale behind it.

<!-- review:begin in-lic-20261201s-disopyramide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Disopyramide is a class Ia antiarrhythmic (sodium channel blocker with anticholinergic activity) marketed in India as Norpace New Capsule." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-disopyramide-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India license data (the drug's known use is as an antiarrhythmic) |
| Predicted New Indication | Tourette syndrome |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for disopyramide: "Norpace (disopyramide phosphate) is a Type 1 antiarrhythmic drug (i.e., similar to procainamide and quinidine). In animal studies Norpace decreases the rate of diastolic depolarization (phase 4) in cells with augmented automaticity, decreases the upstroke velocity (phase 0) and increases the action potential duration of normal cardiac cells, decreases the disparity in refractoriness between infarcted and adjacent normally perfused myocardium, and has no effect on alpha- or beta-adrenergic receptors." ([DailyMed: Norpace (disopyramide phosphate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2aa1642-d262-4520-bc6a-9fd3ad795677), label version 2026-08-24; accessed 2026-11-19.) Based on general pharmacology, disopyramide is a class Ia antiarrhythmic that blocks sodium channels and has anticholinergic activity. Its established role is in atrial and ventricular arrhythmias.

Tourette syndrome is mainly treated by modulating dopaminergic and alpha-2 adrenergic pathways, which are not primary targets of disopyramide. No clear mechanistic link was identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or a drug-specific pharmacological signal.

Other top-ranked predictions show the same pattern:
- **ADHD (including the inattentive subtype), trichotillomania, specific developmental disorder, faciodigitogenital syndrome:** no plausible mechanism, and no supporting evidence.
- **Chondromyxoid fibroma and trigeminal nerve neoplasm:** no antineoplastic activity is known.
- **Idiopathic neonatal atrial flutter:** mechanistically plausible, because disopyramide is used for atrial arrhythmias in adults. However, no neonatal data exist, and neonatal safety and dosing are unestablished.
- **Multifocal atrial tachycardia:** biologically plausible, but the only publication found concerns a different drug (see below).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature was found for Tourette syndrome. The only publication in the top 10 predictions relates to multifocal atrial tachycardia (rank 9):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7418495](https://pubmed.ncbi.nlm.nih.gov/7418495/) | 1980 | Clinical study (case report) | Chest | A patient with resistant ventricular and supraventricular arrhythmias, including multifocal premature ventricular contractions, was treated with lorcainide. Quinidine, procainamide, disopyramide, propranolol and digoxin had failed to suppress the arrhythmias. This concerns a different drug, so it is only indirect evidence. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 151471 | Norpace New Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-disopyramide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Disopyramide the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 1 |
| Strength (first ingredient only, as recorded) | Disopyramide (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-disopyramide-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for safety information.

**Contraindication signals from the knowledge graph** (drug-disease links, not label text):
- **Cardiac:** long QT syndrome (including familial), atrioventricular block, atrial fibrillation, atrial flutter, cardiomyopathy (including hypertrophic), myocarditis, endomyocardial fibrosis, myocardial disorder, hypotensive disorder
- **Anticholinergic-related:** angle-closure glaucoma, benign prostatic hyperplasia, myasthenia gravis and related neuromuscular junction disease
- **Organ and metabolic:** kidney disease, liver disease, gallbladder disease, pyoureter, potassium deficiency, hypoglycemia

**Drug interactions:** 258 interactions were recorded. Main examples:
- **Major:** potassium citrate, clarithromycin, picosulfuric acid
- **Moderate:** famotidine, hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide, amphotericin B, atropine, hyoscyamine, glycopyrronium, clidinium, loperamide, aprepitant, bisacodyl, chlorpropamide
- **Minor:** cimetidine

In ADHD and Tourette populations, which include many children and adolescents, the cardiovascular and anticholinergic adverse effects of disopyramide would be a particular concern.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Tourette syndrome prediction rests only on a TxGNN model (deep learning) score (L5), which may reflect similarities the model learned between related diseases, not biological evidence. There are no clinical trials or literature, no plausible mechanism, and a cardiac and anticholinergic safety profile that is unfavorable for this population. The same applies to the other neurodevelopmental, oncologic and rare-disease predictions. Of the top 10 predictions, the arrhythmia-related ones (multifocal atrial tachycardia, idiopathic neonatal atrial flutter) are the most biologically plausible, but they also lack direct evidence.

**To proceed, the following is needed:**
- The approved indication text and package insert warnings and contraindications from the India license (this blocks safety screening)
- Detailed mechanism of action data
- Direct preclinical or clinical evidence for any predicted indication
- For arrhythmia-related predictions, specific evidence on disopyramide, including neonatal safety, dosing and pharmacokinetics for the neonatal atrial flutter prediction

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Norpace (disopyramide phosphate) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e2aa1642-d262-4520-bc6a-9fd3ad795677) |
| 2026-12-01 | "Disopyramide is a class Ia antiarrhythmic (sodium channel blocker with anticholinergic act" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

