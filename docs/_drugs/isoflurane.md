---
layout: default
title: Isoflurane
parent: Model Prediction Only (L5)
nav_order: 448
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Isoflurane: predicted new indication Prinzmetal angina (evidence level L5). Approved use: Not stated in the available licence data (isoflurane is an inhaled ge…"
monitor_inn: "Isoflurane"
predicted_indications: ["Prinzmetal angina", "Tourette syndrome", "manic bipolar affective disorder", "trichotillomania", "dysthymic disorder", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder"]
---

# Isoflurane
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Isoflurane: From General Anaesthesia to Prinzmetal Angina
{: .text-alpha }

## One-Sentence Summary

Isoflurane is a volatile inhaled general anaesthetic that is widely marketed in India.
The TxGNN model predicts it may be effective for **Prinzmetal angina**, but this is a model prediction only, with **0 clinical trials** and **0 publications** supporting this specific indication.
Evidence is stronger for other predicted indications (for example, migraine disorder with 12 publications, mostly preclinical or case reports), but none is supported by clinical trials.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available licence data (isoflurane is an inhaled general anaesthetic) |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9967 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (13 of 13) – CDSCO approval status is not included in this data |
| Number of Listed Products | 13 (valid: 13) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of isoflurane as: Glycine receptor (alpha-1/beta) positive modulator; GABA-A receptor; anion channel positive allosteric modulator; Potassium channel subfamily K member 10 opener; Potassium channel subfamily K member 18 opener ([ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, isoflurane is a volatile halogenated ether anaesthetic, and its efficacy in producing general anaesthesia is established. Mechanistically, it may be applicable to **Prinzmetal angina** only through an indirect link.

Volatile anaesthetics have vasodilatory effects and modulate vascular smooth muscle calcium handling, which could theoretically relate to coronary vasospasm. However, isoflurane can also cause coronary vasodilation and, in some settings, coronary steal, so this link is speculative and may carry safety concerns rather than benefit. No clinical evidence supports this use.

The prediction score is very high (0.9967), but the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or clinical proof.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for Prinzmetal angina.

---

## Literature Evidence

Currently no related literature available for Prinzmetal angina.

For context, the other predicted indications with literature were:

- **Migraine disorder (rank 7, score 0.9906, Evidence Level L4):** 12 publications, with no clinical trials.
- **Manic bipolar affective disorder (rank 3, score 0.9957, Evidence Level L4):** 3 publications, with no clinical trials.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8665587](https://pubmed.ncbi.nlm.nih.gov/8665587/) | 1996 | Preclinical | Cephalalgia | Inhalational anaesthetics inhibit cortical spreading depression, the experimental correlate of migraine aura (migraine) |
| [26323741](https://pubmed.ncbi.nlm.nih.gov/26323741/) | 2015 | Case report | Braz J Anesthesiol | Status migrainosus treated with general anaesthesia (propofol and isoflurane act on GABA-A receptors); the same case is also published in Portuguese as [26363696](https://pubmed.ncbi.nlm.nih.gov/26363696/) (migraine) |
| [8462536](https://pubmed.ncbi.nlm.nih.gov/8462536/) | 1993 | Open-label study | Eur J Anaesthesiol | Burst-suppression isoflurane anaesthesia compared with ECT in 12 patients with severe depression; marked improvement was seen after both (bipolar/mood disorders, indirect) |
| [7502646](https://pubmed.ncbi.nlm.nih.gov/7502646/) | 1995 | Case report | AANA J | Malignant hyperthermia differential diagnosis in a patient with manic-depressive psychosis; not efficacy evidence (bipolar) |
| [18930636](https://pubmed.ncbi.nlm.nih.gov/18930636/) | 2008 | Animal study | Psychiatry Res | FDG-PET in a rat model of mania; isoflurane used as the anaesthetic, not as the tested therapy (bipolar) |

The remaining migraine records are preclinical studies of CGRP, NMDA and spreading-depolarization models, where isoflurane is probably used only as the anaesthetic.

---

<!-- review:begin in-lt-20261225-isoflurane-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Isoflurane is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT08002059](https://clinicaltrials.gov/study/NCT08002059) | Comparison of Target-Controlled Infusion - Total Intravenous Anaesthesia With Propofol Versus Inhalational Anaesthesia With Isoflurane on Post-operati… | Phase 4 | Recruiting | 160 | Tata Main Hospital | 2026-12-10 – 2028-12-31 |
| [NCT03146104](https://clinicaltrials.gov/study/NCT03146104) | Comparison of Total Intravenous Anesthesia vs. Inhalational Anesthesia in Acute Subdural Hematoma Patients | Phase 4 | Completed | 90 | Preethi.J | 2017-08-01 – 2018-12-27 |
| [NCT02925611](https://clinicaltrials.gov/study/NCT02925611) | Comparison of Postoperative Delirium in Patients Anaesthetised With Isoflurane and Desflurane During Spinal Surgery | Phase 4 | Completed | 60 | Postgraduate Institute of Medical Education and Research | 2016-01 – 2017-06 |
| [NCT06418893](https://clinicaltrials.gov/study/NCT06418893) | Effect of TCI Propofol on Liver Transplant (TCI) Propofol on Intra-operative Usage of Vasopressors in Liver Transplant Recipients. | Phase 2/3 | Unknown | 60 | Institute of liver and biliary sciences | 2023-08-01 – 2024-10-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-isoflurane-1 -->

## India Market Information

In the Indian Medicine Dataset, isoflurane is recorded as liquids and solutions for inhalation. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not recorded in the licence data.

<!-- review:begin in-lic-20261201s-isoflurane-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Isoflurane has 13 valid single-ingredient registrations, with no cancelled licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-isoflurane-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 87759 | Forane Solution | Bottle of 250 ml Solution for inhalation | Valid |
| 88227 | Forane Solution | Bottle of 100 ml Solution for inhalation | Valid |
| 89551 | Forane Inhaler | Bottle of 100 ml Inhaler | Valid |
| 108228 | Isoflurane Usp Liquid For Inhalation | Bottle of 100 ml Solution for inhalation | Valid |
| 109317 | Isotroy Solution for inhalation | Packet of 100 ml Solution for inhalation | Valid |
| 109503 | Isotroy Solution for inhalation | Packet of 250 ml Solution for inhalation | Valid |
| 109705 | Isotroy Solution for inhalation | Packet of 30 ml Solution for inhalation | Valid |
| 109924 | Isifrane 250 Liquid for Inhalation | Bottle of 250 ml Inhaler | Valid |
| 111334 | Isorane Liquid For Inhalation | Bottle of 100 ml Solution for inhalation | Valid |
| 111593 | Isorane Solution | Bottle of 250 ml Solution for inhalation | Valid |
| 202634 | Sosrane Liquid For Inhalation | Bottle of 30 ml Solution for inhalation | Valid |
| 203503 | Sosrane Liquid For Inhalation | Bottle of 250 ml Solution for inhalation | Valid |
| 205394 | Sosrane Liquid For Inhalation | Bottle of 100 ml Solution for inhalation | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-isoflurane-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Isoflurane the data hold 13 product entries; entries not marked as discontinued: 13; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 100 ml Solution for inhalation | 4 |
| Pack and dosage form | bottle of 250 ml Solution for inhalation | 3 |
| Pack and dosage form | packet of 100 ml Solution for inhalation | 1 |
| Pack and dosage form | bottle of 30 ml Solution for inhalation | 1 |
| Pack and dosage form | bottle of 100 ml Inhaler | 1 |
| Pack and dosage form | packet of 30 ml Solution for inhalation | 1 |
| Pack and dosage form | bottle of 250 ml Inhaler | 1 |
| Pack and dosage form | packet of 250 ml Solution for inhalation | 1 |
| Strength (first ingredient only, as recorded) | Isoflurane (NA) | 9 |
| Strength (first ingredient only, as recorded) | Isoflurane (100%) | 3 |
| Strength (first ingredient only, as recorded) | Isoflurane (250mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 13 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-isoflurane-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph (not label text):** liver disease, gallbladder disease, hypotensive disorder, malignant hyperthermia of anaesthesia, exercise-induced malignant hyperthermia, Duchenne muscular dystrophy, Becker muscular dystrophy and muscular dystrophy. These come from TxGNN knowledge-graph edges and must be confirmed against the package insert.
- **Drug Interactions:** 38 interactions were identified. The main ones are:
  - **Major:** Epinephrine
  - **Moderate:** Morphine, Opium
  - Many others (for example atropine, hydrocortisone, omeprazole, ondansetron, dexamethasone) have an unclassified severity level.
- **Indication-specific concern:** Isoflurane can cause coronary vasodilation and coronary steal, which is a potential risk rather than a benefit in coronary vasospastic disease.

Package insert warnings and contraindications were not available. Please refer to the package insert for complete safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Prinzmetal angina prediction rests on a model score alone, with no clinical trials or literature, and the proposed mechanism may even imply harm (coronary steal). A chronic, inhaled general anaesthetic is also impractical for a chronic cardiac condition.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indication text for the India-registered products
- Mechanism of action data (for example from DrugBank)
- Preclinical or mechanistic studies of isoflurane in coronary vasospasm, including a coronary steal safety assessment
- Route and setting feasibility assessment, since the available forms are inhaled anaesthetics for hospital use
- Consideration of **migraine disorder** as a research question instead. It has the most supporting material (anaesthetic inhibition of spreading depression, plus anecdotal status migrainosus case reports), but it still lacks clinical trials, and use would be limited to refractory, hospitalised settings.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1256 (isoflurane): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1256) |
| 2026-12-01 | "Isoflurane has 13 valid single-ingredient registrations, with no cancelled licences." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 13 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

