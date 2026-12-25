---
layout: default
title: Propofol
parent: High Evidence (L1-L2)
nav_order: 707
evidence_level: L2
indication_count: 5
last_modified_at: 2026-11-24
description: "Propofol: predicted new indication Migraine disorder (evidence level L2). Approved use: Not stated in the India licence data compiled for this report (propof…"
monitor_inn: "Propofol"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "Prinzmetal angina", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Propofol
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **5** 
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

## Propofol: From General Anesthesia and Sedation to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Propofol is an intravenous anesthetic that is listed in the Indian Medicine Dataset.
The TxGNN model predicts it may be effective for **migraine disorder**, supported by **3 clinical trials** (one completed Phase 2/3 trial) and **20 publications**, including several randomized trials and systematic reviews of low-dose propofol for acute migraine in the emergency department.

<!-- review:begin in-lic-20261201p-propofol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Propofol is an intravenous anesthetic that is marketed in India under 20 valid registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-propofol-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India licence data compiled for this report (propofol is generally used as an intravenous anesthetic/sedative) |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9969 |
| Evidence Level | L2 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

Propofol is a positive allosteric modulator of the GABA-A receptor. Enhanced GABAergic inhibition may dampen trigeminovascular pain signalling and cortical hyperexcitability. Preclinical work also shows that propofol hemisuccinate suppresses cortical spreading depression, the proposed correlate of migraine aura.

The approved use of propofol (anesthesia and sedation) and the predicted use (abortive treatment of refractory migraine) share a central nervous system, inhibitory-neurotransmission mechanism. In practice, sub-anesthetic doses have been used for refractory migraine, mainly in the emergency department under monitored conditions. This rationale rests on the literature and mechanistic analysis. According to the Mechanism of Action section of the US FDA-approved prescribing information for propofol: "The mechanism of action, like all general anesthetics, is poorly understood. However, propofol is thought to produce its sedative/anesthetic effects by the positive modulation of the inhibitory function of the neurotransmitter GABA through the ligand-gated GABA A receptors." ([DailyMed: Diprivan (propofol) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3105799-a4b6-f3f4-e6e2-b2b29bbdb538), label version 2025-09-11; accessed 2026-11-20.)

Other predicted indications are much weaker. Migraine with brainstem aura has only indirect, preclinical, and general-migraine evidence. Prinzmetal angina is linked only to case reports of coronary spasm during anesthesia, which is a possible safety signal and not a therapeutic rationale. Nephrogenic syndrome of inappropriate antidiuresis has no identifiable mechanistic link, and Tourette syndrome evidence concerns only sedation during deep brain stimulation surgery. These four were not pursued further.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01604785](https://clinicaltrials.gov/study/NCT01604785) | Phase 2/3 | Completed | 74 | Low-dose propofol as abortive therapy for pediatric migraine in the emergency department; full design (randomization, comparator) not confirmed in the available data |
| [NCT02485418](https://clinicaltrials.gov/study/NCT02485418) | Not applicable | Completed | 40 | Low-dose propofol infusion as an abortive agent in pediatric migraine; evaluates efficacy, safe dosing limits, and duration of effect |
| [NCT02492295](https://clinicaltrials.gov/study/NCT02492295) | Not applicable | Terminated | 12 | Low-dose propofol for severe refractory migraine in adult emergency department patients; early termination and tiny enrollment limit its value |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33070469](https://pubmed.ncbi.nlm.nih.gov/33070469/) | 2021 | RCT (double-blind) | Emerg Med Australas | Propofol vs placebo for early resolution of acute migraine in adult ED patients (1-hour headache resolution) |
| [29456086](https://pubmed.ncbi.nlm.nih.gov/29456086/) | 2018 | RCT | J Emerg Med | Low-dose propofol for pediatric migraine; potential efficacy with favorable side effects and shorter length of stay |
| [32705801](https://pubmed.ncbi.nlm.nih.gov/32705801/) | 2020 | Pilot RCT | Emerg Med Australas | Procedural-sedation-dose IV propofol vs standard therapy for initial migraine management in the ED |
| [35402989](https://pubmed.ncbi.nlm.nih.gov/35402989/) | 2022 | Double-blind RCT | Arch Acad Emerg Med | Propofol + granisetron vs propofol + metoclopramide for symptom control in acute migraine |
| [35573713](https://pubmed.ncbi.nlm.nih.gov/35573713/) | 2022 | RCT | Arch Acad Emerg Med | Sumatriptan + propofol vs sumatriptan alone in acute migraine |
| [31621134](https://pubmed.ncbi.nlm.nih.gov/31621134/) | 2020 | Systematic review | Acad Emerg Med | Safety and efficacy of propofol for acute migraine in the ED; evidence limited |
| [41321235](https://pubmed.ncbi.nlm.nih.gov/41321235/) | 2026 | Guideline | Headache | 2025 American Headache Society update on parenteral treatments for acute migraine in the ED |
| [39364614](https://pubmed.ncbi.nlm.nih.gov/39364614/) | 2024 | Systematic review / network analysis | Headache | Effectiveness of parenteral agents in reducing relapse after severe acute migraine |
| [27454834](https://pubmed.ncbi.nlm.nih.gov/27454834/) | 2016 | Review | Expert Rev Neurother | Drug profile of sub-anesthetic propofol in super-refractory migraine |
| [10759925](https://pubmed.ncbi.nlm.nih.gov/10759925/) | 2000 | Clinical report | Headache | Early report of unique effectiveness of IV propofol in intractable migraine at an outpatient headache center |

<!-- review:begin in-lt-20261225-propofol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Propofol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT08002059](https://clinicaltrials.gov/study/NCT08002059) | Comparison of Target-Controlled Infusion - Total Intravenous Anaesthesia With Propofol Versus Inhalational Anaesthesia With Isoflurane on Post-operati… | Phase 4 | Recruiting | 160 | Tata Main Hospital | 2026-12-10 – 2028-12-31 |
| [NCT07359508](https://clinicaltrials.gov/study/NCT07359508) | Effect of Desflurane v/s Propofol on the Optic Nerve Sheath Diameter | Phase 4 | Completed | 146 | AIIMS | 2024-01-10 – 2025-07-15 |
| [NCT01356121](https://clinicaltrials.gov/study/NCT01356121) | Trial Comparing Sedation for Endoscopy With Propofol Versus Midazolam in Cirrhotics | Phase 4 | Unknown | 120 | Prof Barjesh Chander Sharma | 2010-11 – 2011-07 |
| [NCT02987218](https://clinicaltrials.gov/study/NCT02987218) | Comparison of Neuroprotection by Propofol and Desflurane for POCD Following Subarachnoid Hemorrhage Surgery | Phase 4 | Completed | 100 | Postgraduate institute of medical education and research | 2015-07 – 2016-11 |
| [NCT03146104](https://clinicaltrials.gov/study/NCT03146104) | Comparison of Total Intravenous Anesthesia vs. Inhalational Anesthesia in Acute Subdural Hematoma Patients | Phase 4 | Completed | 90 | Preethi.J | 2017-08-01 – 2018-12-27 |
| [NCT02599168](https://clinicaltrials.gov/study/NCT02599168) | Effect of Dexmedetomidine on Propofol Requirement During Anesthesia | Phase 4 | Completed | 80 | Sir Ganga Ram Hospital | 2015-12-05 – 2017-03-20 |
| [NCT02776189](https://clinicaltrials.gov/study/NCT02776189) | Dexmedetomidine Verses Propofol for Paediatric MRI Brain | Phase 4 | Completed | 70 | Lokmanya Tilak Municipal General Hospital and Lokmanya Tilak Municipal Medical College | 2012-10 – 2014-03 |
| [NCT02867930](https://clinicaltrials.gov/study/NCT02867930) | Comparative Effects of Dexmedetomidine and Ketofol for Sedation in Patients Undergoing Trans-esophageal Echocardiography | Phase 4 | Completed | 50 | Postgraduate Institute of Medical Education and Research | 2016-06 – 2016-12-30 |
| [NCT05305313](https://clinicaltrials.gov/study/NCT05305313) | Evaluation of Propofol Dosing Based on Total Body Weight Using Closes-loop Anaesthesia Delivery System | Phase 4 | Recruiting | 46 | Nitin Sethi | 2022-04-19 – 2027-11-10 |
| [NCT03099616](https://clinicaltrials.gov/study/NCT03099616) | Automated Closed Loop Propofol Anaesthesia Versus Desflurane Inhalation Anaesthesia In Bariatric Surgery | Phase 4 | Completed | 40 | Sir Ganga Ram Hospital | 2017-04-04 – 2019-12-02 |
| [NCT03109119](https://clinicaltrials.gov/study/NCT03109119) | Does Sevoflurane Cause Genomic Damage | Phase 4 | Unknown | 30 | Jubilee Mission Medical College and Research Institute | 2018-09-01 – 2019-12 |
| [NCT03307551](https://clinicaltrials.gov/study/NCT03307551) | Evaluation of Automated Propofol Delivery in Patients Undergoing Thoracic Surgery | Phase 4 | Completed | 30 | Sir Ganga Ram Hospital | 2017-10-31 – 2019-06-25 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 24 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-propofol-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 49327 | Critifol Injection | Vial of 10 ml Injection | Valid |
| 85645 | Fresofol 1% Injection | Vial of 20 ml Injection | Valid |
| 104743 | Hyprovan 200 Injection | Vial of 20 ml Injection | Valid |
| 105270 | Hypro Melt 200mg Injection | Vial of 20 ml Injection | Valid |
| 109227 | Indifol 100 Injection | Vial of 10 ml Injection | Valid |
| 109648 | Indifol 200 Injection | Vial of 20 ml Injection | Valid |
| 136438 | Mct Rof Injection | Vial of 20 ml Injection | Valid |
| 151095 | Neorof 1% Injection | Vial of 20 ml Injection | Valid |
| 153272 | Neorof 1% Injection | Vial of 10 ml Injection | Valid |
| 174042 | Propofol 1% Infusion | Bottle of 50 ml Infusion | Valid |
| 176433 | Profol Spiva 10mg Injection | Vial of 50 ml Injection | Valid |
| 177108 | Profol 1% Infusion | Bottle of 50 ml Infusion | Valid |
| 189216 | Rofol 1% Injection | Vial of 20 ml Injection | Valid |
| 190070 | Rapifol 10mg Injection | Vial of 20 ml Injection | Valid |
| 194798 | Rapifol 10mg Infusion | Bottle of 50 ml Infusion | Valid |
| 216862 | Troypofol 10mg Injection | Vial of 20 ml Injection | Valid |
| 218596 | Troypofol 10mg Injection | Vial of 10 ml Injection | Valid |
| 219036 | Troypofol-Mct 10mg Injection | Vial of 20 ml Injection | Valid |
| 219642 | Troypofol Injection | Vial of 50 ml Injection | Valid |
| 247726 | Zyfol 10mg Injection | Vial of 20 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The recorded products are injectable or infusion forms. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-propofol-2 -->

> **Review correction (2026-12-01)**: Originally stated: "These are 5 of 20 valid single-ingredient registrations; all are injectable or infusion forms." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-propofol-2 -->

<!-- review:begin in-lf-20261225-propofol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Propofol the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 20 ml Injection | 11 |
| Pack and dosage form | vial of 10 ml Injection | 4 |
| Pack and dosage form | bottle of 50 ml Infusion | 3 |
| Pack and dosage form | vial of 50 ml Injection | 2 |
| Strength (first ingredient only, as recorded) | Propofol (10mg) | 11 |
| Strength (first ingredient only, as recorded) | Propofol (1%) | 6 |
| Strength (first ingredient only, as recorded) | Propofol (200mg) | 2 |
| Strength (first ingredient only, as recorded) | Propofol (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-propofol-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (drug-disease associations in the model's knowledge graph, not label text): epilepsy, hypotensive disorder, respiratory failure, intracranial arteriosclerosis, inherited lipid metabolism disorder, and familial hyperlipidemia.
- **Drug interactions**: 228 interactions were identified. Most listed are Moderate, including morphine, opium, ondansetron, granisetron, dolasetron, clarithromycin, levofloxacin, cisapride, famotidine, and loperamide. Metronidazole is rated Minor.
- **Other safety signal**: Case reports describe coronary spasm and unmasked vasospastic angina during propofol anesthesia, which warrants cardiovascular caution.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
A completed Phase 2/3 trial, several randomized trials, and multiple systematic reviews support low-dose propofol for acute migraine, and it is already marketed in India. However, trial sizes are small, the evidence is mostly in emergency department settings, and propofol requires monitored administration, so this is best treated as a research question and not a routine indication.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-registered products (currently unavailable and a blocking gap for safety screening)
- Detailed mechanism-of-action data from DrugBank
- Full design and results of NCT01604785 (randomization, blinding, comparator, outcomes)
- Larger, well-powered randomized trials with defined dosing and relapse outcomes
- A monitored-setting protocol (staff, equipment, hypotension and respiratory depression management) and screening for cardiovascular risk, epilepsy, and respiratory compromise
- An interaction-management plan for concomitant opioids and QT-prolonging antiemetics

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Note that the data compiled for this report do not include a formal mechanism-of-action entry, so this rationale rests on the literature and mechanistic analysis" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Diprivan (propofol) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3105799-a4b6-f3f4-e6e2-b2b29bbdb538) |
| 2026-12-01 | "Propofol is an intravenous anesthetic that is marketed in India under 20 valid registratio" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "These are 5 of 20 valid single-ingredient registrations; all are injectable or infusion fo" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

