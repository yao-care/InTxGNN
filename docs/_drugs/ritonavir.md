---
layout: default
title: Ritonavir
parent: Model Prediction Only (L5)
nav_order: 746
evidence_level: L5
indication_count: 3
monitor_inn: "Ritonavir"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
last_modified_at: 2026-11-24
description: "Ritonavir: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: Chronic hepatitis C virus infection, hepatitis C virus infection…"
---

# Ritonavir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Ritonavir: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Ritonavir is an HIV protease inhibitor, recorded in the knowledge graph for HIV/AIDS and hepatitis C virus infection.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, but **no clinical trials and no publications** directly support this prediction.
The evidence is model prediction only, and the high score likely reflects the disease's network proximity to HIV/AIDS.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic hepatitis C virus infection, hepatitis C virus infection, HIV infectious disease and AIDS (relations recorded in the knowledge graph; the licence records contain no approved indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (17 of 17) – CDSCO approval status is not included in this data |
| Number of Listed Products | 17 (valid: 17) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for ritonavir: "Ritonavir is an antiretroviral drug. […] Ritonavir is a peptidomimetic inhibitor of the HIV-1 protease. Inhibition of HIV protease renders the enzyme incapable of processing the Gag-Pol polyprotein precursor which leads to production of non-infectious immature HIV particles." ([DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3), label version 2026-07-23; accessed 2026-11-19.) From general drug knowledge, ritonavir is an HIV-1 protease inhibitor and a strong CYP3A4 inhibitor. These details are not drawn from the compiled data, so please verify them.

Feline immunodeficiency virus (FIV) is a lentivirus related to HIV, so a protease-based rationale is conceivable. However, FIV protease differs from HIV-1 protease in substrate specificity, and HIV-1 protease inhibitors are generally reported to have limited activity against it. The very high score comes from the TxGNN model (deep learning) and most likely reflects similarities the model learned between related diseases, such as HIV/AIDS, not biological evidence.

For context, the second-ranked prediction, **simian immunodeficiency virus infection** (same score of 0.9992), has some supporting literature. This includes an in vitro study showing SIVmac239 is inhibited by ritonavir (EC50 about 13 nM, versus about 25 nM for HIV-1; PMID 12709355) and several macaque studies of combination antiretroviral regimens. These are animal models of HIV rather than human therapeutic indications, and ritonavir's individual contribution is not isolated in the combination studies. The third prediction, a rare genetic neurodevelopmental disorder, has no identifiable mechanistic link to ritonavir.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available for feline acquired immunodeficiency syndrome.

---

<!-- review:begin in-lt-20261225-ritonavir-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ritonavir is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03017872](https://clinicaltrials.gov/study/NCT03017872) | Dolutegravir and Darunavir Evaluation in Adults Failing Therapy | Phase 4 | Unknown | 831 | CART CRS, VHS Hospital | 2017-11-23 – 2023-10-31 |
| [NCT00931463](https://clinicaltrials.gov/study/NCT00931463) | A Trial of 2 Options for Second Line Combination Antiretroviral Therapy Following Virological Failure of a Standard Non-nucleoside Reverse Transcripta… | Phase 4 | Completed | 558 | Institute of Infectious Diseases · YRG Care | 2009-09 – 2013-08 |
| [NCT01513122](https://clinicaltrials.gov/study/NCT01513122) | Bone and Body Comp: A Sub Study of the SECOND-LINE Study | Phase 4 | Completed | 210 | YRGCare Medical Centre | 2010-02 – 2013-08 |
| [NCT03675815](https://clinicaltrials.gov/study/NCT03675815) | Body Composition Sub-study of the D2EFT Trial | Phase 4 | Completed | 155 | Chennai Antiviral Research aznd Treatment (CART) Clinical Research Site | 2019-12-05 – 2024-01-15 |
| [NCT04381936](https://clinicaltrials.gov/study/NCT04381936) | Randomised Evaluation of COVID-19 Therapy | Phase 3 | Recruiting | 70000 | Indian Council of Medical Research, Division of Epidemiology and Communicable Diseases | 2020-03-19 – 2038-09-30 |
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Apollo Main Hospital · Apollo First Med Hospital · Apollo Vanagaram Hospital and 1 more | 2016-04-11 – 2029-02 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | NARI Clinic at Gadikhana Dr. Kotnis Municipal Dispensary CRS · NARI Clinic at NIV CRS · NARI Pune CRS and 1 more | 2005-02 – 2015-05 |
| [NCT04960202](https://clinicaltrials.gov/study/NCT04960202) | EPIC-HR: Study of Oral PF-07321332/Ritonavir Compared With Placebo in Nonhospitalized High Risk Adults With COVID-19 | Phase 2/3 | Completed | 2091 | AIIMS Raipur · Jupiter Hospital · BGS Global Institute of Medical Sciences and Hospital and 9 more | 2021-07-16 – 2022-04-25 |
| [NCT01352715](https://clinicaltrials.gov/study/NCT01352715) | Study of Options for Second-Line Effective Combination Therapy (SELECT) | Phase 3 | Completed | 515 | BJ Medical College CRS (31441) · NARI Pune CRS · Y.R.G Ctr, for AIDS Research and Education (11701) | 2012-03-13 – 2014-10-29 |
| [NCT00099632](https://clinicaltrials.gov/study/NCT00099632) | Comparison of Three Anti-HIV Regimens to Prevent Nevirapine Resistance in Women Who Take Nevirapine During Pregnancy | Phase 2 | Completed | 484 | Byramjee Jeejeebhoy Government Medical College CRS · Chennai Antiviral Research and Treatment (CART) CRS | 2006-03 – 2011-11 |
| [NCT00307151](https://clinicaltrials.gov/study/NCT00307151) | Antiviral Responses to NNRTI-Based vs. PI-Based ARV Therapy in HIV Infected Infants Who Have or Have Not Received Single Dose NVP for Prevention of Mo… | Phase 2 | Completed | 452 | BJ Medical College CRS | 2005-12 – 2016-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 15 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ritonavir-1 -->

## India Market Information

Ritonavir is listed in the Indian Medicine Dataset. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved indication text.

<!-- review:begin in-lic-20261106-ritonavir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Ritonavir is marketed in India with 17 valid single-ingredient approvals." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-ritonavir-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 8310 | Alltera 50 mg/200 mg Tablet | Bottle of 120 tablets | Valid |
| 75802 | Emletra Tablet | Bottle of 60 tablets | Valid |
| 76377 | Empetus 100mg Tablet | Strip of 30 tablets | Valid |
| 80732 | Emletra Junior 25 mg/100 mg Tablet | Bottle of 60 tablets | Valid |
| 104781 | Hivus-LR 50mg/200mg Tablet | Bottle of 60 tablets | Valid |
| 122147 | Lopimune Tablet | Bottle of 60 tablets | Valid |
| 127028 | Lopimune 50 mg/200 mg Capsule | Strip of 30 capsules | Valid |
| 127787 | Lopirova Tablet | Bottle of 60 tablets | Valid |
| 185243 | Ritomune 100mg Capsule | Strip of 30 capsules | Valid |
| 187294 | Ritomune 100mg Tablet | Bottle of 60 tablets | Valid |
| 187335 | Ritocom 50 mg/200 mg Tablet | Strip of 30 tablets | Valid |
| 189571 | Ritomax 100mg Tablet | Strip of 30 tablets | Valid |
| 195263 | Ritomax 100mg Capsule | Box of 60 capsules | Valid |
| 196316 | Ritomax L 33.3 mg/133.3 mg Capsule | Box of 90 capsules | Valid |
| 198093 | Ritomax L Forte 50 mg/200 mg Tablet | Strip of 30 tablets | Valid |
| 235925 | Viriton 100mg Tablet | Bottle of 60 tablets | Valid |
| 239449 | V Letra 33.3 mg/133.3 mg Capsule | Box of 60 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All products are oral formulations (capsules and tablets). No veterinary product is listed.

---

<!-- review:begin in-lf-20261225-ritonavir-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ritonavir the data hold 17 product entries; entries not marked as discontinued: 17; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 60 tablets | 7 |
| Pack and dosage form | strip of 30 tablets | 4 |
| Pack and dosage form | strip of 30 capsules | 2 |
| Pack and dosage form | box of 60 capsules | 2 |
| Pack and dosage form | box of 90 capsules | 1 |
| Pack and dosage form | bottle of 120 tablets | 1 |
| Strength (first ingredient only, as recorded) | Ritonavir (50mg) | 8 |
| Strength (first ingredient only, as recorded) | Ritonavir (100mg) | 6 |
| Strength (first ingredient only, as recorded) | Ritonavir (33.3mg) | 2 |
| Strength (first ingredient only, as recorded) | Ritonavir (25mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 17 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ritonavir-1 -->

## Safety Considerations

**Knowledge-graph contraindication relations** (these are graph relations, not label text) include:
- **Cardiac and conduction:** long QT syndrome, familial long QT syndrome, torsades de pointes, sudden cardiac arrest, heart conduction disease, atrioventricular block, myocardial ischemia, coronary artery disease, cardiomyopathy, hypertrophic cardiomyopathy
- **Liver and biliary:** liver disease, cirrhosis of liver, gallbladder disease, hyperbilirubinemia, Gilbert syndrome, chronic hepatitis B virus infection
- **Metabolic:** diabetes mellitus, diabetic ketoacidosis, hyperglycemia, hypertriglyceridemia, familial combined hyperlipidemia, potassium deficiency disease, gout
- **Other:** pancreatitis, hemophilia

**Drug interactions:** 343 interactions are recorded. Examples include:
- **Major:** loperamide, triamcinolone, budesonide
- **Moderate:** acarbose, metformin, alogliptin, canagliflozin, chlorpropamide, bupropion, aprepitant, clarithromycin, metronidazole, dexamethasone, hydrocortisone, betamethasone

Please refer to the package insert for label warnings and contraindications, which are not available in the compiled data.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies ritonavir in feline acquired immunodeficiency syndrome, so the evidence level is L5 and the high score is not independent support. Ritonavir has a large number of drug interactions and many knowledge-graph contraindication relations. Any use in cats would be a veterinary question outside human drug repurposing.

**To proceed, the following is needed:**
- Mechanism of action data and package insert warnings and contraindications
- Direct evidence of ritonavir activity against FIV, for example in vitro protease inhibition and veterinary studies
- A decision on whether a veterinary indication is within the scope of this programme
- If a different target is preferred, a review of the SIV literature for ritonavir-specific findings. This is a preclinical model, not a human indication.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Norvir (ritonavir) prescribing information, AbbVie Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2849298e-de6e-47bb-8194-56e075b33fc3) |
| 2026-12-25 | Registration facts for India (counted over 17 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

