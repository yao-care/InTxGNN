---
layout: default
title: Tranexamic Acid
parent: Model Prediction Only (L5)
nav_order: 854
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Tranexamic Acid: predicted new indication amenorrhea (evidence level L5)."
monitor_inn: "Tranexamic acid"
predicted_indications: ["amenorrhea (disease)"]
---

# Tranexamic Acid
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Tranexamic Acid: amenorrhea
{: .text-alpha }

## One-Sentence Summary

Tranexamic acid is an antifibrinolytic agent, and it is listed in the Indian Medicine Dataset.
The TxGNN model predicts it may be effective for **Amenorrhea**, but there are **0 clinical trials** and only **2 review articles** supporting this direction.
The prediction is best read as a computational signal, not a validated therapeutic relationship.

<!-- review:begin in-lic-20261201p-tranexamic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Tranexamic acid is an antifibrinolytic agent, and it is marketed in India with 20 valid licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-tranexamic_acid-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Endometriosis (the marketed-product records compiled for this report contain no approved indication text) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9919 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tranexamic acid: "Tranexamic acid is a synthetic lysine amino acid derivative, which diminishes the dissolution of hemostatic fibrin by plasmin. In the presence of tranexamic acid, the lysine receptor binding sites of plasmin for fibrin are occupied, preventing binding to fibrin monomers, thus preserving and stabilizing fibrin's matrix structure." ([DailyMed: Cyklokapron (tranexamic acid) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e89a7d9-4da4-42aa-b7f8-c602c24eefe5), label version 2025-09-03; accessed 2026-11-19.) Based on general pharmacology, tranexamic acid is an antifibrinolytic (lysine analogue) that blocks plasminogen activation and reduces fibrinolysis, which lowers menstrual blood loss.

That mechanism plausibly supports use in heavy menstrual bleeding and in menses suppression or prophylaxis, for example in premenopausal haematology patients at risk of heavy bleeding. However, amenorrhea is the absence of menses. Tranexamic acid does not treat its underlying causes and does not induce menstruation, so the link to the predicted indication is indirect.

The high TxGNN score (0.9919) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The lack of documented mechanism data further limits confidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21701432](https://pubmed.ncbi.nlm.nih.gov/21701432/) | 2011 | Review | Menopause | Evidence-based review of drug therapy for abnormal uterine bleeding; nonhormonal options reduce bleeding and selection depends on cause, bleeding amount, contraception needs and menopausal status |
| [39043214](https://pubmed.ncbi.nlm.nih.gov/39043214/) | 2024 | Review | J Oncol Pharm Pract | Systematic approach to menses prophylaxis and suppression in premenopausal haematologic cancer patients; notes little comparative data for these therapies |

Both publications address bleeding control or menses suppression, not treatment of amenorrhea itself.

---

<!-- review:begin in-lt-20261225-tranexamic_acid-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tranexamic Acid is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05836831](https://clinicaltrials.gov/study/NCT05836831) | Indian Trial of Tranexamic Acid in Spontaneous Intracerebral Haemorrhage | Phase 4 | Recruiting | 3400 | Government General Hospital · Lalitha Super Specialty Hospital · Dr Ramesh Cardiac and Multispecialty Hospital and 42 more | 2022-08-30 – 2026-11 |
| [NCT04986813](https://clinicaltrials.gov/study/NCT04986813) | Tranexamic Acid in Trauma Surgery Tranexamic Acid in Trauma Surgery Tranexamic Acid in Trauma Surgery | Phase 4 | Completed | 100 | APJain Civil Hospital, Rajpura | 2017-04-01 – 2018-08-31 |
| [NCT00827931](https://clinicaltrials.gov/study/NCT00827931) | Study Of Tranexamic Acid For The Reduction Of Blood Loss In Patients Undergoing Major Abdominal Surgery | Phase 4 | Completed | 94 | Pfizer Investigational Site | 2009-09 – 2011-05 |
| [NCT00824564](https://clinicaltrials.gov/study/NCT00824564) | Study Of Tranexamic Acid For The Reduction Of Blood Loss In Patients Undergoing Surgery For Long Bone Fracture | Phase 4 | Completed | 82 | Pfizer Investigational Site | 2009-04 – 2010-06 |
| [NCT03505723](https://clinicaltrials.gov/study/NCT03505723) | PeriOperative ISchemic Evaluation-3 Trial | Phase 3 | Completed | 9535 | Surat Institute of Digestive Science · Sumandeep Vidyapeeth & Dhiraj General Hospital · Nanjappa Hospital and 10 more | 2018-06-27 – 2023-02-03 |
| [NCT07245264](https://clinicaltrials.gov/study/NCT07245264) | Adjuvant Tranexamic Acid (TXA) Versus Surgery Alone for Adult Patients With Chronic Subdural Hematoma (CSDH) | Phase 2/3 | Recruiting | 274 | Post Graduate Institute of Medical Education & Research | 2025-12-10 – 2029-06-01 |
| [NCT00147862](https://clinicaltrials.gov/study/NCT00147862) | Does Tranexamic Acid Administration Reduce Blood Loss During Head and Neck Surgery? | Phase 3 | Completed | 240 | Tata Memorial Hospital | 2005-05 – 2007-01 |
| [NCT04788121](https://clinicaltrials.gov/study/NCT04788121) | Efficacy of Tranexamic Acid in Upper Gastrointestinal Bleeding | Phase 3 | Unknown | 160 | Post Graduate Institute of Medical Education and Research | 2020-11-01 – 2021-06-30 |
| [NCT02781597](https://clinicaltrials.gov/study/NCT02781597) | Efficacy of Tranexamic Acid in Hemoptysis | Phase 3 | Completed | 66 | Post graduate institute of medical education and research | 2011-01 – 2012-06 |
| [NCT04489108](https://clinicaltrials.gov/study/NCT04489108) | Tranexamic Acid for Acute Upper Gastrointestinal Bleed in Cirrhosis | N/A | Unknown | 600 | Institute of Liver & Biliary Sciences | 2020-11-05 – 2022-04-30 |
| [NCT06604325](https://clinicaltrials.gov/study/NCT06604325) | Prophylactic Tranexamic Acid To Reduce Blood Loss During Caesarean Delivery. | N/A | Unknown | 300 | ASJSATDS Medical College | 2024-10-01 – 2025-03-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 11 trials found, 11 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tranexamic_acid-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Five representative entries are shown below; no approved indication text is recorded for these products.

<!-- review:begin in-lic-20261124c-tranexamic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations were found." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-tranexamic_acid-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 16727 | AZITRAX 500MG INJECTION | Vial of 1 Injection | Valid |
| 37700 | Clotawin-T Injection | Vial of 5 ml Injection | Valid |
| 85225 | Fibotran 500mg Tablet | Strip of 10 tablets | Valid |
| 91144 | Franax M 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 140240 | Megmastate T 250mg/250mg Tablet | Strip of 10 tablets | Valid |
| 147012 | Mediclot Injection | Ampoule of 5 ml Injection | Valid |
| 152402 | Nexamic 500mg Tablet | Strip of 10 tablets | Valid |
| 152880 | Nexi M 500 mg/250 mg Tablet | Strip of 10 tablets | Valid |
| 154371 | Nobleed 500mg Tablet | Strip of 10 tablets | Valid |
| 159381 | N Tran MF 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 160047 | Naxic Injection | Ampoule of 5 ml Injection | Valid |
| 160325 | Noblos 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 186185 | Razotran 500 Tablet | Strip of 10 tablets | Valid |
| 204303 | Stopbleed TM Tablet | Strip of 10 tablets | Valid |
| 214856 | Trapic 500mg Tablet | Strip of 10 tablets | Valid |
| 216788 | Tranfib 500mg Tablet | Strip of 10 tablets | Valid |
| 217146 | Tramic 500mg Tablet | Strip of 10 tablets | Valid |
| 221063 | Tenamic MF 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 225913 | Trnxm MF 500mg/250mg Tablet | Strip of 10 tablets | Valid |
| 226120 | Tranguard Injection | Ampoule of 5 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available routes are oral (tablets) and injectable (ampoules and vials).

---

<!-- review:begin in-lf-20261225-tranexamic_acid-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tranexamic Acid the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 15 |
| Pack and dosage form | ampoule of 5 ml Injection | 3 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Strength (first ingredient only, as recorded) | Tranexamic Acid (500mg) | 16 |
| Strength (first ingredient only, as recorded) | Tranexamic Acid (100mg) | 2 |
| Strength (first ingredient only, as recorded) | Tranexamic Acid (NA) | 1 |
| Strength (first ingredient only, as recorded) | Tranexamic Acid (250mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tranexamic_acid-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available. Please refer to the package insert for safety information.

- **Knowledge-graph contraindication signals (not label text)**: associations with hypertension, liver and gallbladder disease, diabetes and hyperglycaemia, hyperlipidaemia, coronary artery disease, stroke and cerebrovascular disorder, thrombophlebitis, migraine, porphyria, breast carcinoma and endometrial cancer. These resemble estrogen-class warnings and should be verified against the actual label.
- **Drug Interactions**: 35 interactions were identified, including 20 listed here. Most are Major, notably with estrogens and hormonal contraceptives (ethinylestradiol, estradiol, conjugated estrogens, norethisterone, drospirenone, etonogestrel, diethylstilbestrol), anti-inhibitor coagulant complex, Factor IX complex and carfilzomib. Moderate interactions include thrombolytics (alteplase, anistreplase). The main concern is additive thrombotic risk with hormonal and procoagulant agents.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone, with no registered trials and only two general reviews that do not address amenorrhea. The mechanism (reducing bleeding) does not fit the disease (absence of menses), so the prediction is likely a network artefact. A more defensible direction would be heavy menstrual bleeding or menses suppression, rather than amenorrhea.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A clinical rationale for whether amenorrhea, rather than heavy menstrual bleeding or menses suppression, is the intended target
- Clinical studies or controlled data in the proposed use
- Assessment of thrombotic risk when combined with hormonal agents, as menses suppression often involves them

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cyklokapron (tranexamic acid) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6e89a7d9-4da4-42aa-b7f8-c602c24eefe5) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Tranexamic acid is an antifibrinolytic agent, and it is marketed in India with 20 valid li" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 11 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

