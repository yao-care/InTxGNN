---
layout: default
title: Varenicline
parent: Model Prediction Only (L5)
nav_order: 883
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Varenicline: predicted new indication Migraine disorder (evidence level L5). Approved use: Not stated in the data compiled for this report"
monitor_inn: "Varenicline"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "congenital hypotrichosis milia", "hypotrichosis simplex of the scalp", "diffuse alopecia areata", "alopecia", "open-angle glaucoma", "primary hereditary glaucoma", "headache disorder", "pulmonary hypertension"]
---

# Varenicline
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

## Varenicline: From Smoking Cessation to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Varenicline is a nicotinic acetylcholine receptor partial agonist, listed in the Indian Medicine Dataset as Nocrav 1mg Tablet. The TxGNN model predicts it may be effective for **migraine disorder**, but this is a model prediction only. There are **no clinical trials** and **no publications** showing efficacy for this indication. The single retrieved publication is a case report of cardiac arrest, which is a safety signal.

<!-- review:begin in-lic-20261201s-varenicline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Varenicline is a nicotinic acetylcholine receptor partial agonist, marketed in India as Nocrav 1mg Tablet." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-varenicline-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the data compiled for this report (the India licence has no approved indication text) |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Detailed mechanism of action data is not formally available in the data compiled for this report. From general pharmacology, varenicline is a partial agonist of α4β2 nicotinic acetylcholine receptors and a full agonist at α7 receptors. Nicotinic cholinergic signalling and cortical spreading depression are loosely implicated in migraine, which is the only theoretical bridge to this prediction.

No direct mechanistic or clinical link between varenicline and migraine has been shown. The very high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Other high-ranking predictions (for example migraine with brainstem aura, which is a subtype of migraine) appear to reflect the same learned similarity to migraine.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19585710](https://pubmed.ncbi.nlm.nih.gov/19585710/) | 2009 | Case report | Therapie | Cardiac arrest in a patient taking varenicline. This is a safety report and not evidence of efficacy in migraine. |

Related headache searches also returned smoking-cessation studies. None evaluates headache or migraine as a treatment target, and headache appears in them as an adverse event of varenicline. One case report (PMID 23175211) describes bath-related headache induced by varenicline.

<!-- review:begin in-lt-20261225-varenicline-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Varenicline is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05786547](https://clinicaltrials.gov/study/NCT05786547) | V+PSF-M for Tobacco Cessation in HIV Care in India | Phase 3 | Recruiting | 400 | VHS Infectious Disease Medical Centre, CART Clinical Research Site | 2024-01-02 – 2027-07-24 |
| [NCT01098305](https://clinicaltrials.gov/study/NCT01098305) | Efficacy of Varenicline for Smokeless Tobacco Use in India | Phase 2 | Completed | 237 | All India Institute of Medical Research | 2011-04 – 2013-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-varenicline-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 150993 | Nocrav 1mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-varenicline-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Varenicline the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 1 |
| Strength (first ingredient only, as recorded) | Varenicline (1mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-varenicline-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from the TxGNN knowledge graph, not label text): anxiety disorder, neurotic disorder, dysthymic disorder, bipolar disorder, major affective disorder, substance abuse/dependence, schizophrenia, acute coronary syndrome, peripheral vascular disease, intermittent vascular claudication, and peripheral arterial disease.
- **Drug Interactions**: 104 interactions were recorded. Only cimetidine is classified (Minor); the rest are unclassified. Examples include phentermine, metformin, glimepiride, rosiglitazone, omeprazole, pantoprazole, lansoprazole, morphine, prednisone, simvastatin, and epinephrine.
- **Case-report safety signals**: cardiac arrest and varenicline-induced headache have been reported.

Please refer to the package insert for label warnings and contraindications, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on the TxGNN model score (evidence level L5). There are no trials and no supporting literature, and headache is a known adverse effect of varenicline, which argues against a therapeutic role. The knowledge graph also flags several psychiatric and cardiovascular contraindications.

**To proceed, the following is needed:**
- The India package insert warnings and contraindications (a blocking gap for safety screening)
- Formal mechanism of action data from DrugBank
- Preclinical or mechanistic evidence linking nicotinic receptor modulation to migraine
- Any clinical signal for migraine, such as exploratory trials or observational data
- A review of the headache adverse-event signal and the cardiovascular safety profile

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Varenicline is a nicotinic acetylcholine receptor partial agonist, marketed in India as No" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

