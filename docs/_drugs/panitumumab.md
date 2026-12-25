---
layout: default
title: Panitumumab
parent: Model Prediction Only (L5)
nav_order: 641
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Panitumumab: predicted new indication Drug-induced osteoporosis (evidence level L5). Approved use: Metastatic malignant neoplasm in the colon"
monitor_inn: "Panitumumab"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy"]
---

# Panitumumab
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Panitumumab: From Metastatic Colorectal Cancer to Drug-Induced Osteoporosis
{: .text-alpha }

## One-Sentence Summary

Panitumumab is a fully human monoclonal antibody against EGFR, originally used to treat metastatic malignant neoplasm of the colon.
The TxGNN model predicts it may be effective for **drug-induced osteoporosis**,
but at present there are **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Metastatic malignant neoplasm in the colon |
| Predicted New Indication | Drug-induced osteoporosis |
| TxGNN Prediction Score | 0.9913 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for panitumumab: "The EGFR is a transmembrane glycoprotein that is a member of a subfamily of type I receptor tyrosine kinases, including EGFR, HER2, HER3, and HER4. EGFR is constitutively expressed in normal epithelial tissues, including the skin and hair follicle. […] Panitumumab binds specifically to EGFR on both normal and tumor cells, and competitively inhibits the binding of ligands for EGFR." ([DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2), label version 2026-06-23; accessed 2026-11-19.) Based on general knowledge, panitumumab is an anti-EGFR antibody, and its efficacy in metastatic colon cancer is established. EGFR signalling is known to play a role in bone remodelling (osteoblast differentiation and osteoclast regulation), which offers a speculative link to bone disease.

However, this link is background knowledge only and is not supported by the data compiled for this report. Blocking EGFR could affect bone metabolism in either direction, and it is not clear that the effect would be beneficial. The high TxGNN score is a computational prediction with no trial or literature backing, and the relationship between colon cancer and drug-induced osteoporosis is not mechanistically obvious.

A second predicted indication, severe nonproliferative diabetic retinopathy (TxGNN score 0.9905, also L5, Hold), was also generated. Its rationale is similarly speculative: EGFR signalling has been implicated in retinal angiogenesis, but panitumumab is a large systemic antibody with limited ocular penetration, and its known toxicities include ocular events such as keratitis.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-panitumumab-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Panitumumab is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02301962](https://clinicaltrials.gov/study/NCT02301962) | Phase IV Panitumumab Study in Indian Subjects With Metastatic Colorectal Cancer | Phase 4 | Unknown | 58 | DRL Investigational Site | 2015-07-28 – 2022-01-31 |
| [NCT01001377](https://clinicaltrials.gov/study/NCT01001377) | ASPECCT: A Study of Panitumumab Efficacy and Safety Compared to Cetuximab in Patients With KRAS Wild-Type Metastatic Colorectal Cancer | Phase 3 | Completed | 1010 | Research Site | 2010-02-02 – 2017-03-07 |
| [NCT01412957](https://clinicaltrials.gov/study/NCT01412957) | Comparison of Survival Benefit of Panitumumab With Supportive Care to Best Supportive Care Alone in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 377 | Research Site | 2011-11 – 2016-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-panitumumab-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 234323 | Vectibix 100mg Solution for Infusion | Bottle of 5 ml Solution for Infusion | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The product is manufactured by Glaxo SmithKline Pharmaceuticals Ltd and is an injectable single-ingredient product with valid status.

<!-- review:begin in-lf-20261225-panitumumab-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Panitumumab the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 5 ml Solution for Infusion | 1 |
| Strength (first ingredient only, as recorded) | Panitumumab (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-panitumumab-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (anti-EGFR monoclonal antibody) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions. Dermatologic reactions and hypomagnesaemia are known concerns for this drug class |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

**Drug Interactions**: The interaction screening identified 27 interacting drugs in total. The main ones listed:

- **Major**: Bevacizumab, Irinotecan, Irinotecan (liposomal), Amiodarone, Arsenic trioxide, Dofetilide, Dronedarone, Droperidol, Aminolevulinic acid, Levacetylmethadol
- **Moderate**: Proton pump inhibitors (Rabeprazole, Omeprazole, Dexlansoprazole, Esomeprazole, Lansoprazole, Pantoprazole), Methoxsalen, Aminolevulinic acid (topical), Disopyramide, Idelalisib

Please refer to the package insert for other safety information (warnings and contraindications).

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the TxGNN score, with no clinical trials or publications and no confirmed mechanistic link. The safety profile of an EGFR-blocking oncology antibody also raises concerns for use in a non-cancer bone condition.

**To proceed, the following is needed:**
- Mechanism of action data (e.g. from DrugBank) to evaluate a link between EGFR blockade and bone metabolism
- Package insert warnings and contraindications from the India Pharma source (currently a blocking gap for safety screening)
- Preclinical or observational evidence on panitumumab's effect on bone, including whether it helps or harms
- Approved indication text for the India registration
- A risk-benefit assessment of using an oncology antibody in a non-cancer indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vectibix (panitumumab) prescribing information, Amgen, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e0fa4bca-f245-4d92-ae29-b0c630a315c2) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

