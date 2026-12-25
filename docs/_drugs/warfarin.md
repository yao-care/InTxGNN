---
layout: default
title: Warfarin
parent: Model Prediction Only (L5)
nav_order: 898
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
description: "Warfarin: predicted new indication Heparin cofactor 2 deficiency (evidence level L5). In India: 18 listed products (18 not discontinued)"
---

# Warfarin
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

## Warfarin: Heparin cofactor 2 deficiency
{: .text-alpha }

## One-Sentence Summary

Warfarin is a vitamin K antagonist anticoagulant, originally used to treat pulmonary embolism, thrombotic disease and intracranial embolism.
The TxGNN model predicts it may be useful for **heparin cofactor 2 deficiency**, an inherited thrombophilia, but this is supported only by **3 older case or family reports (1990-2001)** and **no clinical trials**.
The evidence is weak, and the prediction largely extends the existing thrombosis indication rather than opening a new therapeutic area.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heparin cofactor 2 deficiency |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (18 of 18) – CDSCO approval status is not included in this data |
| Number of Listed Products | 18 (valid: 18) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for warfarin: "Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity." ([DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730), label version 2026-10-28; accessed 2026-11-19.) Warfarin is known to be a vitamin K antagonist that lowers the vitamin K-dependent clotting factors (II, VII, IX and X). Its efficacy in thrombosis and embolism is established.

Heparin cofactor II deficiency is an inherited thrombophilia in which patients can develop recurrent venous thrombosis. Long-term anticoagulation after a thrombotic event is therefore mechanistically plausible. This is the same mechanism as the approved thrombosis indications, not a new one.

The supporting literature is limited to three case or family reports. One describes a right ventricular thrombus in a patient with familial deficiency. Another describes a patient with a congenital deficiency state and pulmonary infarction who was treated with warfarin for 7 years. The third describes a family with multiple thromboses, including children treated with warfarin.

Other predictions fall into three groups.

- **Thrombophilia (rank 4):** Warfarin is effectively used on-label here, but the evidence is indirect (see below).
- **Factor V excess and antithrombin deficiency type 2 (ranks 2 and 3):** These are plausible extensions of the thrombosis use, with little or no direct evidence.
- **Rheumatoid arthritis, fibrocystic breast disease and benign mammary dysplasia (ranks 5-7):** These are likely false-positive signals driven by drug-interaction associations (for example danazol-warfarin), not therapeutic links.

---

## Clinical Trial Evidence

Currently no clinical trials are registered for heparin cofactor 2 deficiency.

For the broader category of thrombophilia (predicted rank 4), one trial is relevant:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00895505](https://clinicaltrials.gov/study/NCT00895505) | Phase 3 | Unknown | 300 | D-dimer-guided strategy to decide how long to extend secondary VTE prophylaxis after unprovoked DVT; a duration-strategy trial, not a warfarin efficacy trial, and no results were provided |

For rheumatoid arthritis (rank 5), four Phase 1 trials (NCT01311622, NCT04246762, NCT01636557, NCT05392127) exist. They are drug-interaction studies that use warfarin only as a probe substrate. They are not evidence of efficacy for repurposing.

---

## Literature Evidence

Evidence for heparin cofactor 2 deficiency (all case reports):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | Case report | Kyobu Geka | Right ventricular thrombus in a 14-year-old with familial heparin cofactor II deficiency, initially mistaken for a myxoma |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | Case report | Nihon Kyobu Shikkan Gakkai Zasshi | Congenital antithrombin deficiency with repeated thrombosis and pulmonary infarction; treated with warfarin for 7 years, then switched to heparin |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | Case report (family study) | Journal of UOEH | Family with multiple thromboses, including infant death from vena cava thrombosis; a sibling was started on warfarin but had recurrent DVT |

Context from the related thrombophilia prediction:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33141212](https://pubmed.ncbi.nlm.nih.gov/33141212/) | 2020 | Review | JAMA | Diagnosis and treatment of lower extremity VTE; recurrence of 20% to 36% over 10 years |
| [39233011](https://pubmed.ncbi.nlm.nih.gov/39233011/) | 2024 | Review | J Thromb Haemost | ISTH communication on DOACs for secondary VTE prevention in severe thrombophilia; evidence limited to cohort and single-centre studies |
| [39244017](https://pubmed.ncbi.nlm.nih.gov/39244017/) | 2024 | Review | Presse Med | Impact of thrombophilia on VTE management |

---

<!-- review:begin in-lt-20261225-warfarin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Warfarin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Hyderabad · Vijayawada · Angamaly and 34 more | 2008-11 – 2013-05 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1056 Boehringer Ingelheim Investigational Site · 1160.26.1057 Boehringer Ingelheim Investigational Site · 1160.26.1064 Boehringer Ingelheim Investigational Site and 17 more | 2005-12 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Ahmedabad · Bangalore · Bikaner and 15 more | 2006-12 – 2010-09 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Ahmedabad · Andhra Pradesh · Investigational Site 4402 and 34 more | 2009-10 – 2013-04 |
| [NCT00643201](https://clinicaltrials.gov/study/NCT00643201) | Efficacy and Safety Study of Apixaban for the Treatment of Deep Vein Thrombosis or Pulmonary Embolism | Phase 3 | Completed | 5614 | Local Institution | 2008-07 – 2013-03 |
| [NCT00580216](https://clinicaltrials.gov/study/NCT00580216) | Evaluation of Weekly Idrabiotaparinux Sodium Versus Oral Adjusted-dose Warfarin to Prevent Stroke and Systemic Thromboembolic Events in Patients With… | Phase 3 | Terminated | 3773 | Sanofi-Aventis Investigational Site Number 356001 · Sanofi-Aventis Investigational Site Number 356010 · Sanofi-Aventis Investigational Site Number 356015 and 14 more | 2007-12 – 2010-10 |
| [NCT00345618](https://clinicaltrials.gov/study/NCT00345618) | Clinical Study Assessing Idrabiotaparinux Sodium Injections Once-weekly in Pulmonary Embolism Therapeutic Approach | Phase 3 | Completed | 3202 | Sanofi-Aventis Administrative Office | 2006-06 – 2010-10 |
| [NCT00329238](https://clinicaltrials.gov/study/NCT00329238) | Secondary Prevention of Venous Thrombo Embolism (VTE). | Phase 3 | Completed | 2867 | 1160.47.91002 Boehringer Ingelheim Investigational Site · 1160.47.91011 Boehringer Ingelheim Investigational Site · 1160.47.91015 Boehringer Ingelheim Investigational Site and 12 more | 2006-05 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Care Institute Of Medical Sciences · Medanta- The Medicity · Nizam's Institute of Medical Sciences and 6 more | 2014-07-22 – 2017-06-05 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.91006 Boehringer Ingelheim Investigational Site · 1160.46.91010 Boehringer Ingelheim Investigational Site · 1160.46.91002 Boehringer Ingelheim Investigational Site and 11 more | 2008-04 |
| [NCT00291330](https://clinicaltrials.gov/study/NCT00291330) | Efficacy and Safety of Dabigatran Compared to Warfarin for 6 Month Treatment of Acute Symptomatic Venous Thromboembolism | Phase 3 | Completed | 2564 | 1160.53.91011 Boehringer Ingelheim Investigational Site · 1160.53.91012 Boehringer Ingelheim Investigational Site · 1160.53.91019 Boehringer Ingelheim Investigational Site and 10 more | 2006-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 15 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-warfarin-1 -->

## India Market Information

In the Indian Medicine Dataset, warfarin is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261201s-warfarin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "18 valid single-ingredient registrations exist." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-warfarin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 43455 | Cofarin 5mg Tablet | Strip of 10 tablets | Valid |
| 45437 | Cofarin 2mg Tablet | Strip of 10 tablets | Valid |
| 46351 | Cofarin 1mg Tablet | Strip of 10 tablets | Valid |
| 47619 | Cofarin 3mg Tablet | Strip of 10 tablets | Valid |
| 97095 | Genericart Warfarin 2mg Tablet | Strip of 10 tablets | Valid |
| 141666 | Mywarf Tablet | Strip of 15 tablets | Valid |
| 146294 | Mywarf Tablet | Strip of 15 tablets | Valid |
| 204631 | Sofarin 5mg Tablet | Strip of 10 tablets | Valid |
| 230795 | Uniwarfin 5mg Tablet | Strip of 10 tablets | Valid |
| 231373 | Uniwarfin 1mg Tablet | Strip of 10 tablets | Valid |
| 231513 | Uniwarfin 2mg Tablet | Strip of 10 tablets | Valid |
| 241434 | Warf 5 Tablet | Strip of 30 tablets | Valid |
| 241458 | Warf 2 Tablet | Strip of 30 tablets | Valid |
| 241473 | Warf 3 Tablet | Strip of 30 tablets | Valid |
| 241490 | Warf 1 Tablet | Strip of 30 tablets | Valid |
| 241494 | Warf 4mg Tablet | Strip of 10 tablets | Valid |
| 241681 | Warf 10mg Tablet | Strip of 10 tablets | Valid |
| 242105 | WAF 5 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All products are oral tablets.

---

<!-- review:begin in-lf-20261225-warfarin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Warfarin the data hold 18 product entries; entries not marked as discontinued: 18; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 12 |
| Pack and dosage form | strip of 30 tablets | 4 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Strength (first ingredient only, as recorded) | Warfarin (5mg) | 6 |
| Strength (first ingredient only, as recorded) | Warfarin (2mg) | 5 |
| Strength (first ingredient only, as recorded) | Warfarin (1mg) | 3 |
| Strength (first ingredient only, as recorded) | Warfarin (3mg) | 2 |
| Strength (first ingredient only, as recorded) | Warfarin (10mg) | 1 |
| Strength (first ingredient only, as recorded) | Warfarin (4mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 18 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-warfarin-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text):** hypertension, liver failure and liver disease, cholestasis, congestive heart failure, hypothyroidism, nephrotic syndrome, impaired renal function, blood coagulation disease, anaemia, hyperlipidaemia, psychotic and other mental disorders, substance abuse or dependence, connective tissue and bone disease, gallbladder disease, and chronic diarrhoeal disease.
- **Drug interactions:** 865 interactions are recorded. Examples include:
  - **Major:** acetylsalicylic acid (aspirin) and metronidazole.
  - **Moderate:** ranitidine, rabeprazole, doxycycline, metformin, amoxicillin, bupropion, aprepitant, mesalazine, and corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone).
- **Other literature signals:** warfarin-induced skin necrosis is rare (0.01-0.1%). Danazol and leflunomide have been reported to raise the anticoagulant effect of warfarin.

Package insert warnings and contraindications were not available for this report, so please consult the product labelling.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The evidence for heparin cofactor 2 deficiency is three older case reports with no trials. The mechanism is the same as for the existing thrombosis indications, so it is plausible but not new. The model score is very high (0.9987), yet it is not matched by clinical evidence. Among the other predictions, only thrombophilia reaches L3, and even that relies on indirect evidence. The rheumatoid arthritis and breast disease signals are interaction artefacts and should not be pursued.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian-licensed products, and the approved indication text
- Mechanism of action data from DrugBank
- Prospective or registry data on warfarin in heparin cofactor II deficiency and other inherited thrombophilias, including comparison with DOACs
- Evidence on bleeding risk and INR monitoring for the target population
- Route compatibility assessment (oral tablets only are available)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-01 | "18 valid single-ingredient registrations exist." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 18 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

