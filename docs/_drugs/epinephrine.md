---
layout: default
title: Epinephrine
parent: Model Prediction Only (L5)
nav_order: 314
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Epinephrine"
predicted_indications: ["obstructive lung disease", "Rienhoff syndrome", "respiratory malformation"]
description: "Epinephrine: predicted new indication Obstructive lung disease (evidence level L5). In India: 8 listed products (8 not discontinued)"
---

# Epinephrine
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

## Epinephrine: Obstructive lung disease
{: .text-alpha }

## One-Sentence Summary

Epinephrine is a non-selective adrenergic agonist, originally used for conditions such as asthma, bronchitis, anaphylaxis, and open-angle glaucoma.
The TxGNN model predicts it may be effective for **obstructive lung disease**, with **15 clinical trials** and **20 publications** currently supporting this direction.
This is largely an extension of established use (asthma, bronchitis, emphysema) rather than a true new indication.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Obstructive lung disease |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for epinephrine: "Epinephrine acts on both alpha and beta-adrenergic receptors. Through its action on alpha-adrenergic receptors, epinephrine lessens the vasodilation and increased vascular permeability that occurs during anaphylaxis, which can lead to loss of intravascular fluid volume and hypotension." ([DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf), label version 2026-09-18; accessed 2026-11-19.) Based on known pharmacology, epinephrine stimulates both beta and alpha adrenergic receptors. Beta-2 stimulation relaxes bronchial smooth muscle and produces bronchodilation, while alpha-1 stimulation reduces mucosal edema and airway secretions.

Obstructive lung disease covers asthma and chronic obstructive pulmonary disease (COPD). Epinephrine is already associated with asthma, bronchitis, and emphysema, so this prediction is mostly an extension of established use. Evidence in the pediatric bronchiolitis subpopulation is mixed and shows limited sustained benefit.

## Clinical Trial Evidence

Fifteen trials were compiled; the 10 most relevant are listed below.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01357642](https://clinicaltrials.gov/study/NCT01357642) | Phase 3 | Completed | 373 | 12-week efficacy and safety of epinephrine HFA inhalation aerosol vs placebo and Primatene Mist in adolescents and adults with asthma |
| [NCT01476904](https://clinicaltrials.gov/study/NCT01476904) | Phase 3 | Completed | 208 | 3-month double-blind safety extension of inhaled epinephrine (E004) in asthma, giving a 6-month safety profile |
| [NCT01460511](https://clinicaltrials.gov/study/NCT01460511) | Phase 3 | Completed | 70 | 4-week placebo-controlled study of E004 in children aged 4-11 with asthma |
| [NCT01737905](https://clinicaltrials.gov/study/NCT01737905) | Phase 3 | Completed | 28 | Single-dose crossover study of E004 in children aged 4-11 with asthma |
| [NCT01705964](https://clinicaltrials.gov/study/NCT01705964) | Phase 4 | Completed | 49 | IM epinephrine as an adjunct to inhaled beta-2 agonists in severe pediatric asthma exacerbation |
| [NCT04207840](https://clinicaltrials.gov/study/NCT04207840) | Phase 4 | Completed | 28 | Systemic exposure of Primatene Mist vs IM epinephrine vs ProAir in healthy adults |
| [NCT01255709](https://clinicaltrials.gov/study/NCT01255709) | Phase 2 | Completed | 24 | Pharmacokinetics of epinephrine inhalation aerosol (E004) in healthy volunteers |
| [NCT01834820](https://clinicaltrials.gov/study/NCT01834820) | Phase 4 | Completed | 120 | Epinephrine, dexamethasone and hypertonic saline in bronchiolitis (combination design, so effect is hard to attribute) |
| [NCT00817466](https://clinicaltrials.gov/study/NCT00817466) | Phase 4 | Unknown | 500 | Optimal inhalation treatment for infants with acute bronchiolitis (results uncertain) |
| [NCT00114478](https://clinicaltrials.gov/study/NCT00114478) | N/A | Unknown | 600 | Epinephrine vs albuterol in bronchiolitis |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35093318](https://pubmed.ncbi.nlm.nih.gov/35093318/) | 2022 | RCT | The Journal of Pediatrics | Corticosteroids plus nebulized epinephrine vs standard care for duration of positive pressure support in bronchiolitis in intensive care |
| [33893229](https://pubmed.ncbi.nlm.nih.gov/33893229/) | 2021 | Network meta-analysis | Pediatrics | Comparative efficacy of bronchiolitis interventions in acute care |
| [21678340](https://pubmed.ncbi.nlm.nih.gov/21678340/) | 2011 | Systematic review (Cochrane) | Cochrane Database of Systematic Reviews | Epinephrine for bronchiolitis |
| [14974006](https://pubmed.ncbi.nlm.nih.gov/14974006/) | 2004 | Systematic review (Cochrane) | Cochrane Database of Systematic Reviews | Earlier Cochrane review of epinephrine for bronchiolitis |
| [35953216](https://pubmed.ncbi.nlm.nih.gov/35953216/) | 2022 | Review | Emergency Medicine Clinics of North America | Emergency department evaluation and management of asthma and COPD exacerbations |
| [30488718](https://pubmed.ncbi.nlm.nih.gov/30488718/) | 2019 | Review | Expert Review of Respiratory Medicine | Role of racemic epinephrine, corticosteroids, hypertonic saline and high-flow oxygen in pediatric bronchiolitis |
| [21157348](https://pubmed.ncbi.nlm.nih.gov/21157348/) | 2011 | Review | Current Opinion in Pediatrics | No bronchiolitis treatment has conclusively been shown to alter disease course |
| [23393929](https://pubmed.ncbi.nlm.nih.gov/23393929/) | 2012 | Review | Duodecim | Bronchiolitis overview; inhaled racemic epinephrine may be used when required |
| [11940264](https://pubmed.ncbi.nlm.nih.gov/11940264/) | 2002 | Review | Critical Care | Clinical review of severe asthma and status asthmaticus |
| [30856157](https://pubmed.ncbi.nlm.nih.gov/30856157/) | 2019 | Other | The Medical Letter on Drugs and Therapeutics | Return of OTC Primatene Mist |

<!-- review:begin in-lt-20261225-epinephrine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Epinephrine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02116309](https://clinicaltrials.gov/study/NCT02116309) | Randomized Trial of Rectal Indomethacin and Papillary Spray of Epinephrine Versus Rectal Indomethacin to Prevent Post-ERCP Pancreatitis | N/A | Completed | 948 | Asian Institute of gastroenterology · Apollo Gleneagles Hospitals · Post Graduate Institute of Medical Education and Research | 2014-08 – 2016-12-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-epinephrine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 150 | Adrenaline Tartrate Injection | Vial of 1 ml Injection | Valid |
| 1589 | Adrelin Injection | Vial of 1 ml Injection | Valid |
| 3008 | Adraclor Injection | Ampoule of 1 ml Injection | Valid |
| 5924 | Adroglare 1mg Injection | Vial of 1 ml Injection | Valid |
| 60793 | Dianora 1mg Injection | Vial of 2 ml Injection | Valid |
| 73617 | Epitrate Injection 1 ml | Vial of 1 ml Injection | Valid |
| 73948 | Enatrate Injection | Vial of 1 ml Injection | Valid |
| 233294 | Vasocon Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, epinephrine is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. No inhaled product is registered in India according to the compiled data.

<!-- review:begin in-lic-20261106-epinephrine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 8 registrations are valid single-ingredient injectables." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-epinephrine-1 -->

<!-- review:begin in-lf-20261225-epinephrine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Epinephrine the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 6 |
| Pack and dosage form | ampoule of 1 ml Injection | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Adrenaline (1mg) | 5 |
| Strength (first ingredient only, as recorded) | Adrenaline (NA) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-epinephrine-1 -->

## Safety Considerations

- **Contraindications (not from label text)**: hypertension, coronary artery disease, myocardial infarction, atrial fibrillation, heart conduction disease, sudden cardiac arrest, angle-closure glaucoma, diabetes mellitus and diabetic ketoacidosis, hyperthyroidism, liver and kidney disease, epilepsy, benign prostatic hyperplasia, respiratory failure, and myasthenia gravis, among others.
- **Drug Interactions**: 385 interactions were identified. Major-level interactions include **amitriptyline** and **amoxapine**. Moderate-level interactions include beta-blockers (acebutolol, atenolol, betaxolol), other beta-agonists (formoterol, salbutamol, arformoterol), stimulants (amphetamine, methylphenidate, atomoxetine), antidiabetic agents (acarbose, alogliptin, albiglutide, acetohexamide), and antipsychotics (amisulpride, aripiprazole, asenapine).

Please also refer to the package insert for label-level warnings.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several completed Phase 3 trials of inhaled epinephrine in asthma support efficacy and safety, and the use is consistent with established indications. However, the available product in India is injectable only, and the bronchiolitis evidence is mixed.

**To proceed, the following is needed:**
- Package insert warnings, contraindications, and approved indication text for the Indian licenses
- Detailed mechanism of action data
- Route and formulation assessment (inhaled vs injectable) for the obstructive lung disease use
- Cardiovascular risk screening and interaction management plan, especially for patients on tricyclic antidepressants and beta-blockers

---

### Other Predicted Indications (for reference)

| Predicted Indication | TxGNN Score | Evidence Level | Decision | Comment |
|------|------|------|------|------|
| Rienhoff syndrome | 0.9957 | L5 | Hold | No mechanistic rationale, trials, or literature; computational prediction only |
| Respiratory malformation | 0.9956 | L3 | Hold | Only a Phase 1 trial in transient tachypnea of the newborn (not a structural malformation); retrieved literature is largely off-target |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Auvi-Q (epinephrine) prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5f40988b-8365-4f7b-84d1-b88e053725cf) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

