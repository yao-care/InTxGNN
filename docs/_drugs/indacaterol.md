---
layout: default
title: Indacaterol
parent: Model Prediction Only (L5)
nav_order: 430
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Indacaterol"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "headache disorder", "trigeminal autonomic cephalalgia", "paratenonitis", "calcific tendinitis", "hypertrichosis (disease)", "bronchial disease", "myositis", "anaphylaxis", "Ambras type hypertrichosis universalis congenita"]
description: "Indacaterol: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). In India: 9 listed products (9 not discontinued)"
---

# Indacaterol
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

## Indacaterol: Nephrogenic syndrome of inappropriate antidiuresis
{: .text-alpha }

## One-Sentence Summary

Indacaterol is an ultra-long-acting beta2-agonist bronchodilator, marketed in India for obstructive airway disease. The TxGNN model predicts it may be effective for **Bronchial Disease**, with **22 clinical trials** and **20 publications** currently supporting this direction. This largely reflects the drug's existing respiratory use (asthma and COPD) rather than a true repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Proceed with Guardrails |

Note: The data compiled for this report predicted 10 candidate indications. Bronchial disease is the only one with clinical trial and literature support. The other nine (for example nephrogenic syndrome of inappropriate antidiuresis, headache disorder, anaphylaxis and myositis) have no trials or publications and remain at Hold. Bronchial disease is therefore the focus of this report.

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of indacaterol as: Beta-2 adrenergic receptor agonist ([ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842), CC BY-SA 3.0; accessed 2026-12-01.) From known pharmacology, indacaterol is an ultra-long-acting beta2-adrenergic agonist. It relaxes airway smooth muscle through cAMP-mediated signalling, which produces sustained bronchodilation with once-daily dosing.

Bronchial disease is a broad category that includes obstructive airway conditions such as asthma and COPD. Bronchodilation is a direct mechanistic fit for these conditions, so the prediction is biologically plausible. Phase 3 trials of indacaterol-containing combinations (indacaterol/mometasone, and indacaterol/glycopyrronium/mometasone) in asthma, together with Phase 2 dose-finding studies, support the link.

Two caveats apply. First, this is essentially the drug's established respiratory use, not a new therapeutic area. Second, much of the Phase 3 evidence comes from fixed-dose combinations, so those results cannot be attributed to indacaterol alone.

---

## Clinical Trial Evidence

The 10 most relevant of the 22 registered trials are listed below, prioritised by relevance grade and trial phase.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | Phase 3 | Completed | 2216 | 52-week study of indacaterol/mometasone (QMF149) versus mometasone alone in poorly controlled asthma |
| [NCT00529529](https://clinicaltrials.gov/study/NCT00529529) | Phase 3 | Completed | 805 | 26-week safety study of indacaterol 300 and 600 µg versus salmeterol in moderate to severe persistent asthma |
| [NCT01079130](https://clinicaltrials.gov/study/NCT01079130) | Phase 3 | Completed | 511 | 14-day bronchodilator efficacy of indacaterol versus placebo and salmeterol in persistent asthma |
| [NCT04259164](https://clinicaltrials.gov/study/NCT04259164) | Phase 3 | Completed | 28 | Glycopyrronium added to indacaterol/mometasone, anti-inflammatory effect on the allergen-induced late asthmatic response |
| [NCT00403637](https://clinicaltrials.gov/study/NCT00403637) | Phase 2/3 | Completed | 45 | Single doses of indacaterol 150, 300 and 600 µg versus placebo and formoterol in persistent asthma |
| [NCT00545272](https://clinicaltrials.gov/study/NCT00545272) | Phase 2 | Completed | 392 | 14-day dose-ranging of four indacaterol doses in adults and adolescents with persistent asthma |
| [NCT01609478](https://clinicaltrials.gov/study/NCT01609478) | Phase 2 | Completed | 335 | 12-week study of indacaterol acetate 75 and 150 µg in persistent asthma, supporting dose selection for QMF149 |
| [NCT01156844](https://clinicaltrials.gov/study/NCT01156844) | Phase 2 | Completed | 191 | Three dosing regimens of indacaterol maleate versus placebo in persistent asthma |
| [NCT02892019](https://clinicaltrials.gov/study/NCT02892019) | Phase 2 | Completed | 79 | Indacaterol acetate 75 and 150 µg in children aged 6 to 11 with asthma |
| [NCT04206761](https://clinicaltrials.gov/study/NCT04206761) | Phase 3 | Withdrawn | 0 | Xenon MRI study of triple therapy (QVM149); withdrawn with no participants enrolled, so it provides no evidence |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [32653074](https://pubmed.ncbi.nlm.nih.gov/32653074/) | 2020 | RCT (Phase 3, IRIDIUM) | Lancet Respir Med | Once-daily single-inhaler mometasone-indacaterol-glycopyrronium versus mometasone-indacaterol or fluticasone-salmeterol in inadequately controlled asthma |
| [34783265](https://pubmed.ncbi.nlm.nih.gov/34783265/) | 2022 | RCT-classified review | Expert Rev Respir Med | Inhaled indacaterol/glycopyrronium/mometasone fixed-dose combination in moderate to severe asthma |
| [33871819](https://pubmed.ncbi.nlm.nih.gov/33871819/) | 2021 | Review | Drugs | Review of indacaterol/glycopyrronium/mometasone (Enerzair Breezhaler) in asthma |
| [31425937](https://pubmed.ncbi.nlm.nih.gov/31425937/) | 2019 | Review | Respir Med | Ultra-LABAs in asthma, which are prescribed only alongside an inhaled corticosteroid |
| [22611179](https://pubmed.ncbi.nlm.nih.gov/22611179/) | 2012 | Review | Pharmacol Rev | Pharmacology and therapeutics of bronchodilators in airway disorders |
| [23348973](https://pubmed.ncbi.nlm.nih.gov/23348973/) | 2013 | Review | Am J Respir Crit Care Med | Beta2-agonist therapy in lung disease |
| [19609496](https://pubmed.ncbi.nlm.nih.gov/19609496/) | 2009 | Review | Adv Ther | Indacaterol as a once-daily LABA producing rapid, sustained bronchodilation in COPD and asthma |
| [22499359](https://pubmed.ncbi.nlm.nih.gov/22499359/) | 2012 | Review | Pharmacotherapy | Indacaterol as an ultra-long-acting beta2-agonist for COPD |
| [40887869](https://pubmed.ncbi.nlm.nih.gov/40887869/) | 2025 | Pharmacology study | Pharmacol Res Perspect | Molecular pharmacological comparison of short, long and ultra-long-acting beta2-agonists |
| [25176969](https://pubmed.ncbi.nlm.nih.gov/25176969/) | 2014 | Review | Eur Respir Rev | Long-acting bronchodilators in COPD, including indacaterol and indacaterol/glycopyrronium |

---

<!-- review:begin in-lt-20261225-indacaterol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Indacaterol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00845728](https://clinicaltrials.gov/study/NCT00845728) | Exacerbation Study | Phase 3 | Completed | 3439 | Novartis Investigative Site | 2009-03 – 2012-07 |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT00463567](https://clinicaltrials.gov/study/NCT00463567) | 26 Week Efficacy, Safety and Tolerability Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 2/3 | Completed | 2059 | Novartis Investigator Site | 2007-04 – 2008-08 |
| [NCT00877383](https://clinicaltrials.gov/study/NCT00877383) | Efficacy and Safety of Indacaterol Plus Tiotropium Versus Tiotropium Alone in Patients With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 1142 | Novartis Investigator Site · Novartis Investigative Site | 2009-04 – 2010-02 |
| [NCT00821093](https://clinicaltrials.gov/study/NCT00821093) | Safety and Efficacy of Indacaterol Once Daily Versus Salmeterol Twice Daily in Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 1123 | Novartis Investigator Site | 2009-01 – 2009-10 |
| [NCT00567996](https://clinicaltrials.gov/study/NCT00567996) | Efficacy and Safety of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) Using Salmeterol as Active Control | Phase 3 | Completed | 1002 | Novartis Investigator Site | 2007-11 |
| [NCT00792805](https://clinicaltrials.gov/study/NCT00792805) | Efficacy and Safety of Indacaterol in Adults (40 Years and Above) With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 563 | Novartis Investigative Site | 2008-11 – 2010-02 |
| [NCT00677807](https://clinicaltrials.gov/study/NCT00677807) | Safety, Tolerability and Efficacy of Indacaterol in Patients With Moderate-to-severe Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 415 | Novartis Investigator Site · Novartis Investigative Site | 2008-05 – 2009-03 |
| [NCT00794157](https://clinicaltrials.gov/study/NCT00794157) | Confirmatory Study of Indacaterol in Patients With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 347 | Novartis Investigative Site · Novartis Investigator Site · Novartis Investigative Center | 2008-11 – 2009-10 |
| [NCT00410501](https://clinicaltrials.gov/study/NCT00410501) | Evaluation of Pharmacokinetic Interaction of Indacaterol With Ketoconazole in Healthy Adult Subjects | Phase 1 | Completed | 20 | Novartis | 2006-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-indacaterol-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 107811 | Indamet 160 Capsule | Bottle of 15 capsules | Valid |
| 107965 | Indamet 320 Capsule | Bottle of 15 capsules | Valid |
| 108589 | Indamet 80 Capsule | Bottle of 15 capsules | Valid |
| 120933 | Loftair Capsule | Strip of 10 capsules | Valid |
| 121159 | Loftair-L Capsule with Inhaler | Packet of 1 Kit | Valid |
| 150680 | Nistami Ecopack | Box of 30 capsules | Valid |
| 163214 | Onbrez 150mcg Breezhaler | Packet of 1 Kit | Valid |
| 164416 | Onbrez 300mcg Breezhaler | Packet of 1 Kit | Valid |
| 200125 | Sequadra Inhaler | Box of 1 Kit | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-indacaterol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 9 registrations are valid single-ingredient licences." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-indacaterol-1 -->

<!-- review:begin in-lic-20261124b-indacaterol-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The remaining four are Loftair-L Capsule with Inhaler, Indamet 80 Capsule, Indamet 320 Capsule and Sequadra Inhaler." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-indacaterol-1 -->

---

<!-- review:begin in-lf-20261225-indacaterol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Indacaterol the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 15 capsules | 3 |
| Pack and dosage form | packet of 1 Kit | 3 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Pack and dosage form | box of 30 capsules | 1 |
| Pack and dosage form | box of 1 Kit | 1 |
| Strength (first ingredient only, as recorded) | Indacaterol (150mcg) | 4 |
| Strength (first ingredient only, as recorded) | Indacaterol (110mcg) | 4 |
| Strength (first ingredient only, as recorded) | Indacaterol (300mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-indacaterol-1 -->

## Safety Considerations

- **Disease associations from the knowledge graph (not label text):** The drug-disease contraindication links in the knowledge graph include hypertension, long QT syndrome and other heart conduction disease, sudden cardiac arrest, coronary artery disease, epilepsy, diabetes mellitus and diabetic ketoacidosis, hyperglycaemia, potassium deficiency, and thyrotoxicosis (hyperthyroidism, Graves disease). These are cautions to verify against the label, not confirmed contraindications.
- **Drug Interactions:** The interaction screening found 440 interacting drugs. Examples of moderate interactions include epinephrine, clarithromycin, and the antidiabetic drugs metformin, pioglitazone, alogliptin, saxagliptin, canagliflozin, dapagliflozin and chlorpropamide. Minor interactions include several corticosteroids (hydrocortisone, dexamethasone, budesonide and others) and aprepitant.

Please refer to the package insert for warnings and contraindications, since label text was not available in the compiled data.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Multiple completed Phase 2 and Phase 3 trials, plus a Phase 3 RCT publication, support indacaterol-based therapy in airway disease, and the mechanism is a direct fit. However, the evidence largely reflects the drug's existing respiratory use, and the key Phase 3 data come from combination products.

**To proceed, the following is needed:**
- Confirmation of the approved indications on the Indian licences, since the indication text is blank
- Package insert warnings and contraindications for the Indian products
- Detailed mechanism of action data
- Clarification of what "bronchial disease" adds beyond the existing asthma and COPD indications
- Separation of indacaterol monotherapy effects from combination-product data
- A cardiovascular, metabolic and QT safety review, given the knowledge-graph cautions and the large number of interacting drugs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1789842 (indacaterol maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1789842) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

