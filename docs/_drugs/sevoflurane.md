---
layout: default
title: Sevoflurane
parent: Model Prediction Only (L5)
nav_order: 771
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Sevoflurane: predicted new indication Prinzmetal angina (evidence level L5). Approved use: General anaesthesia (inhaled anaesthetic"
monitor_inn: "Sevoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "fibromyalgia", "tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "nephrogenic syndrome of inappropriate antidiuresis", "trichotillomania", "migraine disorder", "inclusion body myositis"]
---

# Sevoflurane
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

## Sevoflurane: From General Anaesthesia to Prinzmetal Angina
{: .text-alpha }

## One-Sentence Summary

Sevoflurane is an inhaled volatile anaesthetic, marketed in India for the induction and maintenance of general anaesthesia (the registered indication text is not available in the data compiled for this report).
The TxGNN model predicts it may be effective for **Prinzmetal angina**, but **no clinical trials and no publications** currently support this prediction.
The prediction should be regarded as a hypothesis only.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | General anaesthesia (inhaled anaesthetic; the registered indication text is not available) |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sevoflurane as: Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener ([ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694), CC BY-SA 3.0; accessed 2026-11-19.) Based on general pharmacological knowledge, sevoflurane is a volatile anaesthetic that potentiates GABA-A receptors and inhibits NMDA and nicotinic receptors. Its use in general anaesthesia is well established.

A plausible but unverified link is that volatile anaesthetics modulate calcium handling in vascular smooth muscle and may have vasodilatory effects relevant to coronary vasospasm, the basis of Prinzmetal angina. No trials or publications support this, and a high model score is not clinical evidence.

Practical barriers are also substantial. Sevoflurane is an inhaled agent given under anaesthetic supervision, which makes it unsuitable for the chronic or outpatient management that vasospastic angina requires.

### Other Predicted Indications (all Hold)

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|---|---|---|---|---|
| 2 | Tourette syndrome | 0.9950 | L5 | Prediction only; chronic inhaled use is impractical |
| 3 | Fibromyalgia | 0.9942 | L4 | One case report of anaesthetic management, not treatment |
| 4 | Tendinitis | 0.9941 | L5 | Nine publications, all perioperative or unrelated to treating tendinitis |
| 5 | Myositis fibrosa | 0.9941 | L5 | No rationale or data |
| 6 | Idiopathic granulomatous myositis | 0.9941 | L5 | No rationale; malignant hyperthermia risk in myopathies is a concern |
| 7 | Nephrogenic syndrome of inappropriate antidiuresis | 0.9940 | L5 | No plausible mechanism |
| 8 | Trichotillomania | 0.9933 | L5 | Speculative only |
| 9 | Migraine disorder | 0.9923 | L5 | One paediatric MRI anaesthesia cohort, not migraine treatment |
| 10 | Inclusion body myositis | 0.9909 | L4 | One anaesthetic-safety case report |

---

## Clinical Trial Evidence

Currently no related clinical trials registered for Prinzmetal angina.

---

## Literature Evidence

Currently no related literature available for Prinzmetal angina.

---

<!-- review:begin in-lt-20261225-sevoflurane-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Sevoflurane is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05430750](https://clinicaltrials.gov/study/NCT05430750) | Global Warming Impact of Nitrous Oxide | Phase 4 | Completed | 102 | Sir Ganga Ram Hospital | 2022-06-29 – 2023-04-22 |
| [NCT02785653](https://clinicaltrials.gov/study/NCT02785653) | Effect of Sevoflurane on the Onset Characteristics and Intubating Conditions of Rocuronium | Phase 4 | Completed | 60 | Jaslok Hospital and Research Centre | 2004-04 – 2006-11 |
| [NCT03109119](https://clinicaltrials.gov/study/NCT03109119) | Does Sevoflurane Cause Genomic Damage | Phase 4 | Unknown | 30 | Jubilee Mission Medical College and Research Institute | 2018-09-01 – 2019-12 |
| [NCT03807297](https://clinicaltrials.gov/study/NCT03807297) | TIVA vs Inhalational Mode of Anaesthesia | Phase 2 | Completed | 100 | Rajiv Gandhi Cancer Institute and Research Centre | 2019-01-10 – 2019-12-30 |
| [NCT02736604](https://clinicaltrials.gov/study/NCT02736604) | Evaluation of Impact of Nitrous Oxide on PONV in Breast Surgeries | N/A | Completed | 250 | Tata Memorial Hospital | 2016-05 – 2017-02 |
| [NCT03005860](https://clinicaltrials.gov/study/NCT03005860) | Effect of TIVA Propofol vs Sevoflurane Anaesthetic on Serum Biomarkers and on PBMCs in Breast Cancer Surgery | N/A | Withdrawn | 0 | Tata Memorial Centre | 2017-01-01 – 2020-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 6 trials found, 6 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-sevoflurane-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 201485 | Sevorane Inhaler | Bottle of 250 ml Inhaler | Valid |
| 202762 | Sevura Inhaler For Inhalation | Bottle of 250 ml Inhaler | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-sevoflurane-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Sevoflurane the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 250 ml Inhaler | 2 |
| Strength (first ingredient only, as recorded) | Sevoflurane (99.97%) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-sevoflurane-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: The TxGNN knowledge graph lists contraindication links with epilepsy, kidney disease, pyoureter, liver disease, gallbladder disease, hypotensive disorder, malignant hyperthermia of anaesthesia, exercise-induced malignant hyperthermia, pseudotumor cerebri, intracranial hypertension, Duchenne muscular dystrophy, muscular dystrophy, Becker muscular dystrophy and proteinuria. These should be verified against the package insert.
- **Drug Interactions**: 146 interactions were recorded. Major-level examples include:
  - Epinephrine
  - Dolasetron
  - Cisapride

  Moderate-level examples include morphine, ondansetron, palonosetron, levofloxacin, clarithromycin and famotidine.

  Combined use with other cardiovascular-active or QT-prolonging drugs requires particular caution, especially in a cardiac indication such as angina.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Prinzmetal angina prediction rests on a model score alone, with no clinical trials or publications. Sevoflurane's route of administration (inhaled, under anaesthetic supervision) is a poor fit for a chronic cardiac condition. The listed safety concerns, such as hypotension and the major interaction with epinephrine, add further caution. None of the other nine predicted indications has direct therapeutic evidence either.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory sources, which currently block safety screening
- Mechanism of action data (for example, from DrugBank)
- Preclinical or mechanistic studies of sevoflurane in coronary vasospasm
- Assessment of route and setting compatibility with chronic angina management
- Registered indication text for the two Indian licences

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200694 (sevoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200694) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 6 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

