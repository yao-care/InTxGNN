---
layout: default
title: Simvastatin
parent: Model Prediction Only (L5)
nav_order: 774
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Simvastatin"
predicted_indications: ["brain stem infarction", "cholesterol-ester transfer protein deficiency", "HIV infectious disease", "ABri amyloidosis", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Simvastatin: predicted new indication Brain stem infarction (evidence level L5). In India: at least 20 listed products"
---

# Simvastatin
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

## Simvastatin: Brain stem infarction
{: .text-alpha }

## One-Sentence Summary

Simvastatin is a statin originally used to treat lipid disorders (such as hypertriglyceridaemia, hyperlipoproteinaemia and homozygous familial hypercholesterolaemia) and atherosclerotic and cerebrovascular disease.
The TxGNN model predicts it may be effective for **familial hypercholesterolaemia**, with **9 clinical trials** and **20 publications** currently supporting this direction.
This indication substantially overlaps with simvastatin's existing lipid-lowering uses, so it is closer to an on-label or extended-label use than true repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Brain stem infarction |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

---

## Why is This Prediction Reasonable?

Simvastatin inhibits HMG-CoA reductase, the rate-limiting enzyme of hepatic cholesterol synthesis. Lower intracellular cholesterol upregulates LDL receptors on liver cells, which increases clearance of LDL cholesterol from the blood. This is the established mechanism for LDL-C lowering in familial hypercholesterolaemia. This description relies on the known pharmacology of the statin class. According to the Mechanism of Action section of the US FDA-approved prescribing information for simvastatin: "Simvastatin is a prodrug and is hydrolyzed to its active β-hydroxyacid form, simvastatin acid, after administration. Simvastatin acid and its metabolites are inhibitors of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol." ([DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9), label version 2025-03-28; accessed 2026-11-19.)

Familial hypercholesterolaemia is an inherited condition that causes very high LDL-C and premature coronary disease. The drug's original indications already include lipid disorders and atherosclerosis, including homozygous familial hypercholesterolaemia. The predicted indication is therefore a close extension of existing use.

Statin monotherapy is often not enough in these patients, because response depends on residual LDL-receptor function. Combination therapy, such as simvastatin with ezetimibe, is common in the trials listed below.

---

## Clinical Trial Evidence

Several trials list simvastatin only as background therapy. Only the two trials marked "direct" below test a simvastatin-containing regimen head-to-head.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00552097](https://clinicaltrials.gov/study/NCT00552097) | Phase 3 | Completed | 720 | ENHANCE: ezetimibe plus high-dose simvastatin vs simvastatin alone on carotid atherosclerosis progression in heterozygous FH (direct) |
| [NCT00129402](https://clinicaltrials.gov/study/NCT00129402) | Phase 3 | Completed | 248 | Ezetimibe co-administered with simvastatin vs simvastatin alone in adolescents with heterozygous FH (direct) |
| [NCT03884452](https://clinicaltrials.gov/study/NCT03884452) | Phase 3 | Completed | 50 | Ezetimibe added to atorvastatin or simvastatin in homozygous FH; simvastatin is background therapy |
| [NCT03885921](https://clinicaltrials.gov/study/NCT03885921) | Phase 3 | Completed | 44 | Long-term open-label safety of ezetimibe added to atorvastatin or simvastatin in homozygous FH |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | Completed | 249 | Alirocumab vs placebo in heterozygous FH on lipid-modifying therapy; simvastatin likely background |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | Completed | 153 | Alirocumab vs placebo in children and adolescents with heterozygous FH; indirect evidence |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | Completed | 442 | Renal effects of rosuvastatin vs simvastatin over 6 weeks in type IIa/IIb dyslipidaemia, including heterozygous FH |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | Phase 3 | Completed | 18 | Open-label alirocumab in children with homozygous FH; simvastatin is not the investigational agent |
| [NCT01890967](https://clinicaltrials.gov/study/NCT01890967) | Phase 2 | Completed | 527 | Dose-ranging of a PCSK9 antibody (LY3015014) in primary hypercholesterolaemia; statins are background |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18376000](https://pubmed.ncbi.nlm.nih.gov/18376000/) | 2008 | Clinical trial (ENHANCE) | N Engl J Med | Simvastatin with or without ezetimibe in familial hypercholesterolaemia, assessing atherosclerosis progression |
| [28685504](https://pubmed.ncbi.nlm.nih.gov/28685504/) | 2017 | Systematic review | Cochrane Database Syst Rev | Statins for children with familial hypercholesterolaemia |
| [31696945](https://pubmed.ncbi.nlm.nih.gov/31696945/) | 2019 | Systematic review | Cochrane Database Syst Rev | Updated Cochrane review of statins in children with FH |
| [12908847](https://pubmed.ncbi.nlm.nih.gov/12908847/) | 2003 | Review | Drug Saf | Benefits and risks of simvastatin in familial hypercholesterolaemia |
| [15794711](https://pubmed.ncbi.nlm.nih.gov/15794711/) | 2005 | Review | Expert Opin Drug Saf | Benefit-risk assessment of simvastatin in FH |
| [41824590](https://pubmed.ncbi.nlm.nih.gov/41824590/) | 2026 | Guideline | J Am Coll Cardiol | 2026 ACC/AHA multisociety dyslipidaemia management guideline |
| [41824552](https://pubmed.ncbi.nlm.nih.gov/41824552/) | 2026 | Guideline | Circulation | Same 2026 ACC/AHA guideline, published in a second journal |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Guideline | Endocr Pract | AACE/ACE guidelines for dyslipidaemia and cardiovascular prevention |
| [9666952](https://pubmed.ncbi.nlm.nih.gov/9666952/) | 1998 | Clinical trial | QJM | High-dose atorvastatin compared with simvastatin-fenofibrate and simvastatin-cholestyramine in 54 patients with severe heterozygous FH |
| [35629051](https://pubmed.ncbi.nlm.nih.gov/35629051/) | 2022 | Cross-sectional study | J Clin Med | Simvastatin 10 mg and cellular immunity in 26 children with FH |

---

<!-- review:begin in-lt-20261225-simvastatin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Simvastatin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Apollo Main Hospital · Apollo First Med Hospital · Apollo Vanagaram Hospital and 1 more | 2016-04-11 – 2029-02 |
| [NCT02715726](https://clinicaltrials.gov/study/NCT02715726) | Evaluation of Alirocumab Versus Ezetimibe on Top of Statin in Asia in High Cardiovascular Risk Patients With Hypercholesterolemia | Phase 3 | Completed | 615 | Investigational Site Number 3560017 · Investigational Site Number 3560001 · Investigational Site Number 3560003 and 14 more | 2016-07-27 – 2018-08-06 |
| [NCT03745300](https://clinicaltrials.gov/study/NCT03745300) | Comparative Evaluation Of 1.2% Atorvastatin and 1.2% Simvastatin Gel Local Drug Delivery And Redelivery In Chronic Periodontitis Subjects With Diabete… | Phase 2/3 | Completed | 120 | Department of Periodontics, GDCRI Bangalore | 2017-03-03 – 2017-12-22 |
| [NCT01338324](https://clinicaltrials.gov/study/NCT01338324) | Protocol for Correlating Enteropathic Severity and Small Intestinal CYP3A4 Activity in Patients With Celiac Disease | Phase 2/3 | Completed | 41 | All India Institute of Medical Sciences | 2010-04 – 2011-09 |
| [NCT02030041](https://clinicaltrials.gov/study/NCT02030041) | Effect of Vitamin D Supplementation on Exercise Adaptations in Patients on Statin Therapy | Phase 3 | Completed | 33 | PGIMER | 2013-12 – 2015-12 |
| [NCT02120872](https://clinicaltrials.gov/study/NCT02120872) | Platelet Rich Fibrin Combined With Simvastatin for Treatment of Intrabony Defect in Chronic Periodontitis | Phase 2 | Completed | 90 | Government Dental College and Research Institute | 2013-02 – 2014-01 |
| [NCT03127631](https://clinicaltrials.gov/study/NCT03127631) | A Study for Cardiovascular and Lifestyle Risk Factors in Prostate Cancer Patients | N/A | Active Not Recruiting | 5000 | Sri Ram Cancer & Superspeciality Centre, Mahatma Gandhi Hospital · Sri shanakara cancer Hospital and Research Centre · St. John's Medical College and Hospital and 1 more | 2015-10-21 – 2026-12-31 |
| [NCT00443794](https://clinicaltrials.gov/study/NCT00443794) | The Indian POLYCAP Study (TIPS) | N/A | Completed | 2050 | Aditya nursing Home · Gowri Gopal Nursing Home · Apollo Hospital and 50 more | 2007-03 – 2008-10 |
| [NCT06431919](https://clinicaltrials.gov/study/NCT06431919) | Carvedilol + Simvastatin vs. Carvedilol Alone for Cirrhosis and Cirrhotic Cardiomyopathy and Impact on Hepatic Decompensation and Survival | N/A | Recruiting | 260 | PGIMER, Department of Hepatology | 2025-06-10 – 2028-02 |
| [NCT02465645](https://clinicaltrials.gov/study/NCT02465645) | To Compare the Efficacy and Safety of Carvedilol With or Without Simvastatin in Patients With Portal Hypertension and Esophageal Varices. | N/A | Completed | 220 | Institute of Liver and Biliary Sciences | 2015-06-01 – 2017-01-31 |
| [NCT05187715](https://clinicaltrials.gov/study/NCT05187715) | To Study the Safety and Efficacy of Simvastatin in Patients With Hepatopulmonary Syndrome in Cirrhosis. | N/A | Unknown | 45 | Institute of Liver & Biliary Sciences | 2022-02-26 – 2023-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 11 trials found, 11 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-simvastatin-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records carry no approved-indication text.

<!-- review:begin in-lic-20261124c-simvastatin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations are listed." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-simvastatin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 30887 | Biosim 20mg Tablet | Strip of 10 tablets | Valid |
| 31212 | Biosim 10mg Tablet | Strip of 10 tablets | Valid |
| 33532 | Biosim 5mg Tablet | Strip of 10 tablets | Valid |
| 99844 | G Sim 10mg Tablet | Strip of 10 tablets | Valid |
| 200277 | Simvotin 10 Tablet | Strip of 10 tablets | Valid |
| 201015 | Simvas 20mg Tablet | Strip of 15 tablets | Valid |
| 201247 | Simvas 10mg Tablet | Strip of 15 tablets | Valid |
| 201953 | Sim 10mg Tablet | Strip of 10 tablets | Valid |
| 204665 | Starstat 40mg Tablet | Strip of 10 tablets | Valid |
| 204716 | Simlip 20mg Tablet | Strip of 10 tablets | Valid |
| 207335 | Simvin 20mg Tablet | Strip of 10 tablets | Valid |
| 210389 | Simvo 5mg Tablet | Strip of 10 tablets | Valid |
| 210497 | Svt Film 20mg Tablet | Strip of 10 tablets | Valid |
| 211584 | SIN 20mg Tablet | Strip of 10 tablets | Valid |
| 211946 | Simvasyn 10mg Tablet | Strip of 10 tablets | Valid |
| 213134 | Simchol 5mg Tablet | Strip of 10 tablets | Valid |
| 213560 | Sqtine 5mg Tablet | Strip of 10 tablets | Valid |
| 234458 | Vastatin 20mg Tablet | Strip of 10 tablets | Valid |
| 248009 | Zocor 10mg Tablet | Strip of 15 tablets | Valid |
| 248912 | Zostamax 10 mg/10 mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-simvastatin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Simvastatin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 17 |
| Pack and dosage form | strip of 15 tablets | 3 |
| Strength (first ingredient only, as recorded) | Simvastatin (10mg) | 8 |
| Strength (first ingredient only, as recorded) | Simvastatin (20mg) | 7 |
| Strength (first ingredient only, as recorded) | Simvastatin (5mg) | 4 |
| Strength (first ingredient only, as recorded) | Simvastatin (40mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-simvastatin-1 -->

## Safety Considerations

- **Contraindications (knowledge-graph data, not label text)**: the knowledge graph links simvastatin to contraindications in the following areas:
  - Muscle: myopathy, muscular disease, rhabdomyolysis
  - Liver and biliary: liver disease, gallbladder disease, pancreatitis
  - Metabolic: diabetes mellitus, hyperglycaemia, diabetic ketoacidosis, gout
  - Blood and circulation: thrombocytopenia, blood coagulation disease, hypotensive disorder
  - Cardiac: acute coronary syndrome, coronary artery disease, myocardial infarction
  - Others: peptic ulcer disease, substance abuse or dependence, hypophosphataemia
  These are model-derived associations and need confirmation against the product label.
- **Drug Interactions**: 696 interactions were recorded. Major-level ones include **amiodarone**, **amlodipine** and **fenofibrate**. Moderate-level ones include zidovudine, paclitaxel, nifedipine, omeprazole, aprepitant and ethanol. Strong CYP3A4 inhibitors, including HIV protease inhibitors and cobicistat, greatly raise simvastatin exposure and the risk of myopathy and rhabdomyolysis.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Two directly relevant Phase 3 trials (ENHANCE and the adolescent ezetimibe-plus-simvastatin study) and several systematic reviews and guidelines support simvastatin in familial hypercholesterolaemia. The indication overlaps with existing lipid-lowering uses, and the drug is widely marketed in India. Most listed trials use simvastatin as background therapy, so its specific contribution is often indirect.

**To proceed, the following is needed:**
- India package insert warnings and contraindications, which are currently missing and block formal safety screening
- Detailed mechanism-of-action data from DrugBank
- Confirmation of the approved indication wording on Indian licences
- A monitoring plan for myopathy, liver function and interacting co-medications, especially in children and adolescents

---

### Other Predicted Indications (Brief Note)

| Predicted Indication | Evidence Level | Decision | Comment |
|------|------|------|------|
| Hypercholesterolaemia, autosomal dominant | L1 | Proceed with Guardrails | Overlaps substantially with familial hypercholesterolaemia and shares the same trials |
| HIV infectious disease | L3 | Research Question | Relevant to managing antiretroviral-associated dyslipidaemia and drug interactions, not to treating HIV; one pilot study found no anti-HIV activity |
| Brain stem infarction | L5 | Hold | No simvastatin-specific evidence |
| CETP deficiency; CYP7A1-deficiency hypercholesterolaemia; ABri amyloidosis; neurodevelopmental disorder with ataxic gait | L5 | Hold | Model prediction only, no trials or publications |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the data compiled for this report, so this description relies on the known pharmacology of the statin class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Zocor (simvastatin) prescribing information, Organon LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8f55d5de-5a4f-4a39-8c84-c53976dd6af9) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 11 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

