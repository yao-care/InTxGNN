---
layout: default
title: Rosuvastatin
parent: Model Prediction Only (L5)
nav_order: 755
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Rosuvastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency", "brain stem infarction", "HIV infectious disease", "hypoalphalipoproteinemia", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "ABri amyloidosis"]
description: "Rosuvastatin: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). In India: at least 20 listed products"
---

# Rosuvastatin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Rosuvastatin: Cholesterol-ester transfer protein deficiency
{: .text-alpha }

## One-Sentence Summary

Rosuvastatin is a statin (HMG-CoA reductase inhibitor) originally used for hypertriglyceridemia, hyperlipoproteinemia, atherosclerosis, stroke-related disorders and homozygous familial hypercholesterolemia.
The top-ranked prediction is **cholesterol-ester transfer protein deficiency**, which has no registered clinical trials.
The only genuinely novel prediction with a body of evidence is **HIV infectious disease** (a research question, not a recommendation).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 for rank 1; L1 for Familial Hypercholesterolemia |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold for rank 1; Proceed with Guardrails for Familial Hypercholesterolemia |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for rosuvastatin: "CRESTOR is an inhibitor of HMG‑CoA reductase, the rate-limiting enzyme that converts 3‑hydroxy‑3‑methylglutaryl coenzyme A to mevalonate, a precursor of cholesterol." ([DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee), label version 2026-09-23; accessed 2026-11-19.) Based on known pharmacology, rosuvastatin is a statin that inhibits HMG-CoA reductase, reducing hepatic cholesterol synthesis and upregulating LDL receptors, which lowers LDL-C and triglycerides.

**Rank 1 (cholesterol-ester transfer protein deficiency):** This is a model prediction only, with no trials or publications. CETP deficiency raises HDL-C and alters lipoprotein metabolism, and no direct mechanistic or clinical link to rosuvastatin is documented. It should be treated as a hypothesis.

**Familial hypercholesterolemia:** The LDL clearance deficit in this condition is directly addressed by statin-induced LDL receptor upregulation. Homozygous familial hypercholesterolemia is already among the original indications, so this is mostly an established use. Guardrails: pediatric dosing, monitoring for myopathy and liver enzymes, and limited response in homozygous patients with null LDLR variants, who often need add-on therapy.

**Other predictions in the list:**
- **Hyperlipidemia**: an established use, with large Phase 3 programmes.
- **HIV infectious disease** (rank 5, L2): the rationale is lipid-lowering and anti-inflammatory effects reducing cardiovascular risk in people with HIV. The trials mostly address surrogate cardiovascular endpoints and drug interactions with antiretrovirals, not HIV itself, and results are mixed.
- **Brain stem infarction, hypoalphalipoproteinemia, CYP7A1-deficiency hypercholesterolemia:** only indirect or preclinical support.
- **Hepatic lipase deficiency hyperlipidemia, ABri amyloidosis, a rare neurodevelopmental disorder:** prediction only, no evidence.

---

## Clinical Trial Evidence

Shown as a known use (up to 10 most relevant trials). The rank 1 prediction, CETP deficiency, has no registered clinical trials.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00355615](https://clinicaltrials.gov/study/NCT00355615) | Phase 3 | Completed | 173 | Rosuvastatin vs placebo for 12 weeks, then 40 weeks open label, in children aged 10–17 with heterozygous FH; primary endpoint LDL-C reduction |
| [NCT01078675](https://clinicaltrials.gov/study/NCT01078675) | Phase 3 | Completed | 315 | Open-label 2-year efficacy, safety and pharmacokinetic study in children and adolescents (6 to <18 years) with FH |
| [NCT02226198](https://clinicaltrials.gov/study/NCT02226198) | Phase 3 | Completed | 20 | Double-blind, placebo-controlled crossover study in children and adolescents with homozygous FH |
| [NCT02434497](https://clinicaltrials.gov/study/NCT02434497) | Phase 3 | Completed | 9 | Open-label extension evaluating long-term safety in paediatric homozygous FH |
| [NCT00654602](https://clinicaltrials.gov/study/NCT00654602) | Phase 3 | Completed | 1500 | 48-week open-label study of efficacy and safety in Fredrickson type IIa/IIb dyslipidaemia, including heterozygous FH |
| [NCT00654446](https://clinicaltrials.gov/study/NCT00654446) | Phase 3 | Completed | 442 | Renal effects of rosuvastatin vs simvastatin in type IIa/IIb dyslipidaemia, including heterozygous FH |
| [NCT01709500](https://clinicaltrials.gov/study/NCT01709500) | Phase 3 | Completed | 249 | Alirocumab vs placebo in heterozygous FH on lipid-modifying therapy; rosuvastatin's role (background therapy or test drug) is unclear |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | Phase 3 | Completed | 153 | Alirocumab in children with heterozygous FH on stable statin therapy; rosuvastatin's role is unclear |
| [NCT06910098](https://clinicaltrials.gov/study/NCT06910098) | N/A | Completed | 195 | Effect of different rosuvastatin doses on LDL, CPK and AST levels |
| [NCT07474649](https://clinicaltrials.gov/study/NCT07474649) | Phase 3 | Not yet recruiting | 103 | Bempedoic acid/ezetimibe plus high-intensity atorvastatin or rosuvastatin on coronary plaque; no results yet |

---

## Literature Evidence

Shown for Familial Hypercholesterolemia (up to 10 most relevant, RCTs first).

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20223367](https://pubmed.ncbi.nlm.nih.gov/20223367/) | 2010 | RCT | J Am Coll Cardiol | Efficacy and safety of rosuvastatin in children with familial hypercholesterolemia |
| [28838366](https://pubmed.ncbi.nlm.nih.gov/28838366/) | 2017 | Cohort | J Am Coll Cardiol | Rosuvastatin efficacy in children with homozygous FH and its association with underlying genetic mutations |
| [26387811](https://pubmed.ncbi.nlm.nih.gov/26387811/) | 2016 | Pharmacokinetic study | Eur J Clin Pharmacol | Population pharmacokinetics of rosuvastatin in paediatric heterozygous FH |
| [12269853](https://pubmed.ncbi.nlm.nih.gov/12269853/) | 2002 | Review | Drugs | Rosuvastatin was superior to atorvastatin, simvastatin and pravastatin in improving lipid profile in hypercholesterolaemia across 6–52 week trials; low propensity for drug interactions |
| [15531000](https://pubmed.ncbi.nlm.nih.gov/15531000/) | 2004 | Review | Clin Ther | Rosuvastatin in the management of hyperlipidemia, including homozygous FH |
| [28437620](https://pubmed.ncbi.nlm.nih.gov/28437620/) | 2017 | Guideline | Endocr Pract | AACE/ACE guidelines for dyslipidemia management and cardiovascular prevention |
| [36928267](https://pubmed.ncbi.nlm.nih.gov/36928267/) | 2023 | Cohort | J Atheroscler Thromb | Real-world LDL-C goal achievement in high-risk patients in Japan |
| [40254247](https://pubmed.ncbi.nlm.nih.gov/40254247/) | 2025 | Mechanistic study | Toxicology | Statin myotoxicity in iPSC-derived muscle cells from FH patients, comparing lipophilic and hydrophilic statins |
| [20531065](https://pubmed.ncbi.nlm.nih.gov/20531065/) | 2010 | Case report | South Med J | Rare severe thrombocytopenia during rosuvastatin treatment |
| [33976097](https://pubmed.ncbi.nlm.nih.gov/33976097/) | 2021 | Review | Med Lett Drugs Ther | Evinacumab for homozygous FH |

---

<!-- review:begin in-lt-20261225-rosuvastatin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Rosuvastatin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05072054](https://clinicaltrials.gov/study/NCT05072054) | Comparison of Effects of Atorvastatin Versus Rosuvastatin on Cardiac Function in Heart Failure Patients | Phase 4 | Unknown | 80 | Postgraduate Institute of Medical Education and Research, Chandigarh | 2019-10-16 – 2022-08-31 |
| [NCT03677297](https://clinicaltrials.gov/study/NCT03677297) | "Efficacy Of 1.2% Rosuvastatin Gel In The Management Of Infrabony Defects" | Phase 4 | Completed | 10 | Sukhada Deo | 2016-01-28 – 2017-11-10 |
| [NCT02715726](https://clinicaltrials.gov/study/NCT02715726) | Evaluation of Alirocumab Versus Ezetimibe on Top of Statin in Asia in High Cardiovascular Risk Patients With Hypercholesterolemia | Phase 3 | Completed | 615 | Investigational Site Number 3560017 · Investigational Site Number 3560001 · Investigational Site Number 3560003 and 14 more | 2016-07-27 – 2018-08-06 |
| [NCT06317051](https://clinicaltrials.gov/study/NCT06317051) | Optimising Metabolic Management for People With Human Immunodeficiency Virus (HIV) on Integrase Based Antiretroviral Therapy (ART) | Phase 3 | Active Not Recruiting | 300 | CART-CRS | 2024-12-16 – 2027-12 |
| [NCT02645227](https://clinicaltrials.gov/study/NCT02645227) | Platelet-rich Fibrin With 1.2% Rosuvastatin in Chronic Periodontitis Treatment | Phase 2/3 | Completed | 90 | Government Dental College and Research Institute | 2015-01 – 2015-10 |
| [NCT02800902](https://clinicaltrials.gov/study/NCT02800902) | Locally Delivered Atorvastatin & Rosuvastatin for Treatment of Furcation Defects in Chronic Periodontitis | Phase 2/3 | Completed | 90 | Government Dental College and Research Institute | 2015-05 – 2016-02 |
| [NCT02985099](https://clinicaltrials.gov/study/NCT02985099) | 1.2% Rosuvastatin Subgingivally Delivered In Chronic Periodontitis With Type 2 Diabetes Mellitus | Phase 2/3 | Completed | 80 | Government Dental College and Research Institute | 2015-11 – 2016-07 |
| [NCT03043196](https://clinicaltrials.gov/study/NCT03043196) | 1.2% Rosuvastatin Gel As A Local Agent In Smokers With Chronic Periodontitis | Phase 2/3 | Completed | 60 | Government Dental College and Research Institute | 2015-06 – 2016-04 |
| [NCT03127631](https://clinicaltrials.gov/study/NCT03127631) | A Study for Cardiovascular and Lifestyle Risk Factors in Prostate Cancer Patients | N/A | Active Not Recruiting | 5000 | Sri Ram Cancer & Superspeciality Centre, Mahatma Gandhi Hospital · Sri shanakara cancer Hospital and Research Centre · St. John's Medical College and Hospital and 1 more | 2015-10-21 – 2026-12-31 |
| [NCT02767310](https://clinicaltrials.gov/study/NCT02767310) | Study to Determine the Bioequivalence of Two Products Containing Rosuvastatin (20 mg/Tablet) | Phase 1 | Completed | 49 | Synchron Research Services Pvt. Ltd. | 2016-05 – 2016-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-rosuvastatin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 36307 | Crevast 20 Tablet | Strip of 15 tablets | Valid |
| 184168 | Rosuvas 20 Tablet | Strip of 10 tablets | Valid |
| 185310 | Rosucrest 10 Tablet | Strip of 10 tablets | Valid |
| 185384 | Rosycap CV 20 Capsule | Strip of 10 capsules | Valid |
| 185492 | Rosvas 10mg Tablet | Strip of 10 tablets | Valid |
| 185654 | Rosave CV 20mg/75mg Capsule | Strip of 10 capsules | Valid |
| 186690 | Roznyle 10 Tablet | Strip of 10 tablets | Valid |
| 188380 | Rosat 5mg Tablet | Strip of 10 tablets | Valid |
| 188608 | Rosmi 40mg Tablet | Strip of 10 tablets | Valid |
| 188736 | Rosycap-ASP 20/150 Capsule | Strip of 15 capsules | Valid |
| 189345 | Rosumed 10mg Tablet | Strip of 10 tablets | Valid |
| 189862 | Rosuline 5 Tablet | Strip of 10 tablets | Valid |
| 191412 | Rosutime 10mg Tablet | Strip of 10 tablets | Valid |
| 193515 | Rosmi 5mg Tablet | Strip of 10 tablets | Valid |
| 193934 | Rosulam 10mg Tablet | Strip of 10 tablets | Valid |
| 196202 | Rosvachem 10mg Tablet | Strip of 10 tablets | Valid |
| 199438 | Rosuvoiza 10mg/75mg Tablet | Strip of 10 tablets | Valid |
| 220713 | Truvas 20 Tablet | Strip of 10 tablets | Valid |
| 241835 | Winlip 5mg Tablet | Strip of 10 tablets | Valid |
| 244219 | Xoten C 20mg/75mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Several products carry rosuvastatin in combination with other agents (for example, the "CV" capsules), and the Indian Medicine Dataset lists a second active ingredient for them.

<!-- review:begin in-lic-20261124b-rosuvastatin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Several products carry rosuvastatin in combination with other agents (for example, the "CV" capsules), although the data classify all 20 as single-ingredient licences." Revised: the sentence said the data classify these products as single-ingredient, but the Indian Medicine Dataset lists a second active ingredient for several of them (they are fixed-dose combinations). Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-rosuvastatin-1 -->

<!-- review:begin in-lic-20261201p-rosuvastatin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-rosuvastatin-1 -->

---

<!-- review:begin in-lf-20261225-rosuvastatin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Rosuvastatin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 16 |
| Pack and dosage form | strip of 10 capsules | 2 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Pack and dosage form | strip of 15 capsules | 1 |
| Strength (first ingredient only, as recorded) | Rosuvastatin (10mg) | 8 |
| Strength (first ingredient only, as recorded) | Rosuvastatin (20mg) | 7 |
| Strength (first ingredient only, as recorded) | Rosuvastatin (5mg) | 4 |
| Strength (first ingredient only, as recorded) | Rosuvastatin (40mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-rosuvastatin-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (not from label text): liver disease, gallbladder disease, hypothyroidism, myxedema, congenital hypothyroidism, myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, substance abuse/dependence, rhabdomyolysis, nodular fasciitis, injury, proteinuria.
- **Drug Interactions:** 524 interactions are recorded. Major-level examples include **fenofibrate** and **atazanavir**. Moderate-level examples include atorvastatin, ezetimibe, bempedoic acid, amiodarone, paclitaxel, zidovudine, adalimumab, trastuzumab emtansine, alpelisib, apalutamide, asparaginase, auranofin, ethanol and sodium citrate. Minor-level examples include levonorgestrel, norethisterone and desogestrel.
- **Literature signals:** rare thrombocytopenia (case report), statin-associated incident diabetes, worsened insulin resistance in HIV-infected adults on rosuvastatin, and statin-associated muscle symptoms.

The package-insert warnings and contraindications for the Indian products have not been obtained. Please refer to the package insert for authoritative safety information.

---

## Conclusion and Next Steps

**Decision: Hold (CETP deficiency, the top-ranked prediction, and the other low-evidence predictions)**

**Rationale:**
- The top-scored prediction, cholesterol-ester transfer protein deficiency (0.9954), has no trials or literature and rests on the model score alone.
- HIV infectious disease (L2) is worth investigating as a research question, but the evidence is mostly surrogate and mixed.

**To proceed, the following is needed:**
- Package-insert warnings and contraindications from the Indian regulatory source (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Approved indication text for the Indian licences
- Paediatric dosing guidance, and a myopathy and liver-enzyme monitoring plan
- A review of the major drug interactions (fenofibrate, atazanavir) and dose adjustment in renal impairment and in Asian patients
- Any further evaluation of the HIV indication should focus on clinical outcomes rather than lipid or inflammatory surrogates

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Crestor (rosuvastatin) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=325a5d0e-9a72-4015-9fcd-1655fb504cee) |
| 2026-11-24 | Revised: the single-ingredient classification | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "All 20 registrations are valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

