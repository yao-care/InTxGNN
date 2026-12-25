---
layout: default
title: Dexmedetomidine
parent: Model Prediction Only (L5)
nav_order: 254
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Dexmedetomidine: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not stated in the licence data (injectable dexmedetomidine is general…"
monitor_inn: "Dexmedetomidine"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "migraine with brainstem aura", "headache disorder", "trigeminal autonomic cephalalgia"]
---

# Dexmedetomidine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Dexmedetomidine: From Sedation (Original Indication Not Specified in Licence Data) to nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Dexmedetomidine is an alpha-2 adrenergic agonist marketed in India as an injectable. It is used for sedation, although the licence data compiled for this report contain no approved indication text.
The TxGNN model's top-ranked prediction is **nephrogenic syndrome of inappropriate antidiuresis**, but this has no supporting evidence and a weak mechanistic rationale. The best-supported direction is **headache disorder** (rank 4), with **4 related clinical trials** (3 of them on post-dural puncture headache) and **2 randomized trials plus 1 systematic review** in the literature.

> Note: The sections below follow the top-ranked prediction as required by the report format. A short comparison with the better-supported headache and migraine predictions is included in the conclusion.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data (injectable dexmedetomidine is generally used for sedation) |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (16 of 16) – CDSCO approval status is not included in this data |
| Number of Listed Products | 16 (valid: 16) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dexmedetomidine: "PRECEDEX is a relatively selective centrally acting alpha 2 -adrenergic agonist with sedative properties. Alpha 2 selectivity is observed in animals following slow intravenous infusion of low and medium doses (10-300 mcg/kg)." ([DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6), label version 2026-06-17; accessed 2026-11-19.) Dexmedetomidine is a selective alpha-2 adrenergic agonist. This class can suppress vasopressin release and promote water excretion (aquaresis), which is the only conceptual link to a condition of excess antidiuresis.

However, nephrogenic SIAD is caused by gain-of-function mutations in the vasopressin V2 receptor (AVPR2), which act downstream of vasopressin secretion. Lowering vasopressin would not be expected to correct a receptor-level defect. The mechanistic rationale is therefore weak, and the prediction is likely a model artifact.

## Clinical Trial Evidence

Currently no related clinical trials registered for nephrogenic syndrome of inappropriate antidiuresis.

For context, trials found for the better-supported predictions:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04910477](https://clinicaltrials.gov/study/NCT04910477) | Phase 3 | Completed | 90 | Nebulized dexmedetomidine vs neostigmine/atropine vs saline for post-dural puncture headache after cesarean section (headache disorder) |
| [NCT04327726](https://clinicaltrials.gov/study/NCT04327726) | NA | Completed | 43 | Nebulized dexmedetomidine for post-dural puncture headache in parturients (headache disorder) |
| [NCT06470854](https://clinicaltrials.gov/study/NCT06470854) | NA | Completed | 50 | Nebulized dexmedetomidine vs bilateral greater occipital nerve block for post-dural puncture headache (headache disorder) |
| [NCT07769255](https://clinicaltrials.gov/study/NCT07769255) | NA | Recruiting | 146 | Nebulized dexmedetomidine on central sensitization and chronification in migraine (migraine disorder) |

## Literature Evidence

Currently no related literature available for nephrogenic syndrome of inappropriate antidiuresis.

For context, the main publications for the headache disorder prediction:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36651373](https://pubmed.ncbi.nlm.nih.gov/36651373/) | 2023 | RCT | Minerva Anestesiol | Nebulized dexmedetomidine vs neostigmine/atropine for post-dural puncture headache after cesarean section |
| [33993346](https://pubmed.ncbi.nlm.nih.gov/33993346/) | 2021 | RCT | J Anesth | Nebulized dexmedetomidine added to conservative PDPH management, with cerebral hemodynamics assessed by transcranial Doppler |
| [41120897](https://pubmed.ncbi.nlm.nih.gov/41120897/) | 2025 | Systematic review | BMC Anesthesiol | Meta-analysis of efficacy and safety of nebulized dexmedetomidine for PDPH after cesarean delivery |
| [39799300](https://pubmed.ncbi.nlm.nih.gov/39799300/) | 2025 | Case report | BMC Anesthesiol | Two cases of obstetric PDPH treated with nebulized dexmedetomidine |

<!-- review:begin in-lt-20261225-dexmedetomidine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dexmedetomidine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03793751](https://clinicaltrials.gov/study/NCT03793751) | Effect of Intraoperative Dexmedetomidine on Early Postoperative Cognitive Dysfunction | Phase 4 | Completed | 120 | Dr.Deb Sanjay Nag | 2017-10-01 – 2019-12-01 |
| [NCT02599168](https://clinicaltrials.gov/study/NCT02599168) | Effect of Dexmedetomidine on Propofol Requirement During Anesthesia | Phase 4 | Completed | 80 | Sir Ganga Ram Hospital | 2015-12-05 – 2017-03-20 |
| [NCT02776189](https://clinicaltrials.gov/study/NCT02776189) | Dexmedetomidine Verses Propofol for Paediatric MRI Brain | Phase 4 | Completed | 70 | Lokmanya Tilak Municipal General Hospital and Lokmanya Tilak Municipal Medical College | 2012-10 – 2014-03 |
| [NCT02867930](https://clinicaltrials.gov/study/NCT02867930) | Comparative Effects of Dexmedetomidine and Ketofol for Sedation in Patients Undergoing Trans-esophageal Echocardiography | Phase 4 | Completed | 50 | Postgraduate Institute of Medical Education and Research | 2016-06 – 2016-12-30 |
| [NCT02713191](https://clinicaltrials.gov/study/NCT02713191) | Dexmedetomidine vs. Midazolam Sedation for Endobronchial Ultrasound | Phase 2/3 | Completed | 197 | Department of Pulmonary Medicine, Postgraduate Institute of Medical Education and Research | 2016-03 – 2017-02-01 |
| [NCT07184801](https://clinicaltrials.gov/study/NCT07184801) | Safety and Efficacy of Dexmedetomidate vs. Midazolam for Procedural Sedation During Medical Thoracoscopy | Phase 3 | Recruiting | 56 | Bronchoscopy suite | 2025-10-01 – 2026-12-31 |
| [NCT03807297](https://clinicaltrials.gov/study/NCT03807297) | TIVA vs Inhalational Mode of Anaesthesia | Phase 2 | Completed | 100 | Rajiv Gandhi Cancer Institute and Research Centre | 2019-01-10 – 2019-12-30 |
| [NCT02472522](https://clinicaltrials.gov/study/NCT02472522) | Comparative Study of Ropivacaine and Ropivacaine With Dexmeditomedine in TAP Blocks | N/A | Completed | 100 | Tata Main Hospital | 2015-05 – 2015-11 |
| [NCT03120234](https://clinicaltrials.gov/study/NCT03120234) | Comparison of Opioid Based and Opioid Free Anaesthesia in Transsphenoidal Surgery | N/A | Completed | 60 | Post graduation institute of medical education and research | 2017-01 – 2017-12 |
| [NCT03145714](https://clinicaltrials.gov/study/NCT03145714) | To Study the Effect of Sevoflurane and Propofol V Sevoflurane and Dexmedetomidine on Postoperative Cognitive Dysfunction | N/A | Completed | 60 | Dr Anita Kulkarni · Rajiv Gandhi Cancer Institute and Research Centre | 2017-06-01 – 2018-03-28 |
| [NCT07502651](https://clinicaltrials.gov/study/NCT07502651) | a Prospective Randomised Study Evaluating the Efficacy of Intranasal Midazolam and Dexmedetomidine as a Sedative Agent in Management of Mandible Fract… | Early Phase 1 | Enrolling By Invitation | 32 | Post Graduate Institute of Dental Science , Department of Oral Surgery | 2025-05-25 – 2027-04-25 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 11 trials found, 11 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-dexmedetomidine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 6557 | Alphadex 100mcg Injection | Vial of 1 ml Injection | Valid |
| 58943 | Dextomid 50mcg Injection | Vial of 1 ml Injection | Valid |
| 59360 | Dexem 100mcg Injection | Vial of 2 ml Injection | Valid |
| 59924 | Dextomid 200mcg Injection | Vial of 2 ml Injection | Valid |
| 60842 | Dexit 100mcg Injection | Vial of 1 ml Injection | Valid |
| 61673 | Dexem 50mcg Injection | Vial of 1 ml Injection | Valid |
| 62608 | Dexit 50mcg Injection | Vial of 0.5 ml Injection | Valid |
| 63442 | Dexmedine Injection | Vial of 0.5 ml Injection | Valid |
| 64365 | Dexmedine 200mcg Injection | Vial of 2 ml Injection | Valid |
| 65573 | Dexem 100mcg Injection | Vial of 1 ml Injection | Valid |
| 69363 | Dexglan 100mcg Injection | Vial of 2 ml Injection | Valid |
| 140562 | Medetofix 200 Injection | Vial of 2 ml Injection | Valid |
| 144285 | Medetofix 50 50mcg | Ampoule of 0.5 ml Injection | Valid |
| 146844 | Medetofix 100 Injection | Ampoule of 1 ml Injection | Valid |
| 244099 | Xamdex 100mcg Injection | Vial of 2 ml Injection | Valid |
| 244587 | Xamdex 50mcg Injection | Vial of 0.5 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, dexmedetomidine is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-dexmedetomidine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 16 valid single-ingredient registrations in total, all injectable." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-dexmedetomidine-1 -->

<!-- review:begin in-lf-20261225-dexmedetomidine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dexmedetomidine the data hold 16 product entries; entries not marked as discontinued: 16; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 2 ml Injection | 6 |
| Pack and dosage form | vial of 1 ml Injection | 5 |
| Pack and dosage form | vial of 0.5 ml Injection | 3 |
| Pack and dosage form | ampoule of 0.5 ml Injection | 1 |
| Pack and dosage form | ampoule of 1 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Dexmedetomidine (100mcg) | 8 |
| Strength (first ingredient only, as recorded) | Dexmedetomidine (50mcg) | 5 |
| Strength (first ingredient only, as recorded) | Dexmedetomidine (200mcg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 16 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dexmedetomidine-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease links, not label text): hypertensive disorder, hypertension, kidney disease, pyoureter, liver disease, gallbladder disease, diabetes mellitus, diabetic ketoacidosis, hypotensive disorder, atrioventricular block.
- **Drug Interactions**: 59 interactions were recorded. Moderate-level interactions include morphine (including liposomal), opium, dronabinol, nabilone, diphenoxylate, papaverine, sibutramine, ethanol, amyl nitrite, diazoxide and phentolamine. This is consistent with additive sedative or blood-pressure effects. Several others (e.g., pantoprazole, vancomycin, atropine) are of unknown severity.
- For brainstem-related headache subtypes, sedative and bradycardic effects could confound neurological assessment.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction (nephrogenic SIAD) rests on a model score alone, with no trials or literature, and the mechanism is contradicted by the receptor-level cause of the disease. By contrast, headache disorder (L2, Research Question) has completed trials and two RCTs, but this evidence is limited to post-dural puncture headache, a secondary headache with distinct pathophysiology, so it does not support primary headache disorders. Migraine (L5, Research Question) has one recruiting trial (N=146) and only hypothesis-level support.

**To proceed, the following is needed:**
- India package insert warnings, contraindications and approved indications (a blocking data gap for safety screening)
- Mechanism of action data from DrugBank
- For headache: a larger multicentre confirmatory RCT of nebulized dexmedetomidine in post-dural puncture headache, and results from the migraine trial NCT07769255
- Route compatibility assessment: all Indian products are injectables, while the headache and migraine evidence uses a nebulized route
- No further work on nephrogenic SIAD unless a credible mechanistic or preclinical rationale emerges

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Precedex (dexmedetomidine hydrochloride) prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=92b7ddaa-e45a-4b64-a802-bb5df8771dd6) |
| 2026-12-01 | "There are 16 valid single-ingredient registrations in total, all injectable." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 16 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 11 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

