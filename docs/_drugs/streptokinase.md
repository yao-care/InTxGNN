---
layout: default
title: Streptokinase
parent: Model Prediction Only (L5)
nav_order: 791
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
monitor_inn: "Streptokinase"
drugbank_id: DB00086
predicted_indications: ["Prinzmetal angina", "hemoglobinopathy", "peripheral vascular disease", "peripheral arterial disease", "partial deletion of the short arm of chromosome 16"]
description: "Streptokinase: predicted new indication Prinzmetal angina (evidence level L5). In India: at least 20 listed products"
---

# Streptokinase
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

## Streptokinase: Prinzmetal angina
{: .text-alpha }

## One-Sentence Summary

Streptokinase is a clot-dissolving (thrombolytic) enzyme given by injection that is listed in the Indian Medicine Dataset.
Note that myocardial infarction is already an established use of streptokinase, so this is better described as confirming a known use than as true repurposing.

<!-- review:begin in-lic-20261201p-streptokinase-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Streptokinase is a clot-dissolving (thrombolytic) enzyme given by injection, marketed in India under 20 valid registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-streptokinase-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Prinzmetal angina |
| TxGNN Prediction Score | 0.9980 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of streptokinase as: Plasminogen activator ([ChEMBL CHEMBL2108147 (streptokinase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108147), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, streptokinase forms a complex with plasminogen that converts plasminogen to plasmin. Plasmin then breaks down fibrin, the protein mesh that holds a clot together.

In a heart attack, a clot blocks a coronary artery. Dissolving that clot restores blood flow and limits damage to heart muscle. This is why the mechanism fits the predicted indication directly.

The literature includes reviews of the large randomised trials (such as ISIS-2, GISSI and ISAM), which describe a survival benefit with intravenous streptokinase. Newer fibrin-specific agents and primary PCI (percutaneous coronary intervention) are now often preferred alternatives.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00000507](https://clinicaltrials.gov/study/NCT00000507) | Phase 3 | Completed | Not reported | Tested whether early intravenous streptokinase limits heart muscle damage in acute transmural MI |
| [NCT01305226](https://clinicaltrials.gov/study/NCT01305226) | Phase 3 | Completed | 120 | Double-bolus recombinant staphylokinase (THR-100) vs streptokinase in acute MI |
| [NCT00627809](https://clinicaltrials.gov/study/NCT00627809) | Phase 4 | Completed | 53 | Low-dose intracoronary streptokinase added to PCI in STEMI; effect on infarct size and left ventricular volumes |
| [NCT00000503](https://clinicaltrials.gov/study/NCT00000503) | Phase 3 | Completed | Not reported | Randomised trial of non-surgical coronary reperfusion on infarct size (likely thrombolytic-based; streptokinase use not confirmed) |
| [NCT02182011](https://clinicaltrials.gov/study/NCT02182011) | Phase 3 | Completed | 49 | Procoagulant effect of tenecteplase, alteplase and streptokinase in acute MI |
| [NCT03677466](https://clinicaltrials.gov/study/NCT03677466) | Not applicable | Completed | 60 | Intramyocardial haemorrhage in primary STEMI under different reperfusion strategies |
| [NCT02893280](https://clinicaltrials.gov/study/NCT02893280) | Not applicable | Withdrawn | 0 | Sri Lanka acute coronary syndrome audit project; no participants enrolled |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8130384](https://pubmed.ncbi.nlm.nih.gov/8130384/) | 1994 | Review | Drugs & Aging | Large randomised trials show a survival benefit from intravenous streptokinase in older MI patients (ISIS-2) |
| [2191849](https://pubmed.ncbi.nlm.nih.gov/2191849/) | 1990 | Review | Drugs | Reappraisal of intravenous streptokinase; GISSI, ISIS-2 and ISAM (over 30,000 patients) |
| [3312370](https://pubmed.ncbi.nlm.nih.gov/3312370/) | 1987 | Review | J Am Coll Cardiol | Review of randomised trials of intracoronary and intravenous streptokinase in MI |
| [10572811](https://pubmed.ncbi.nlm.nih.gov/10572811/) | 1999 | Review | J Accid Emerg Med | Outcomes of accelerated alteplase vs streptokinase in acute MI |
| [481511](https://pubmed.ncbi.nlm.nih.gov/481511/) | 1979 | Controlled trial | N Engl J Med | European trial of 24-hour streptokinase infusion vs glucose; lower six-month mortality in the streptokinase group |
| [2146913](https://pubmed.ncbi.nlm.nih.gov/2146913/) | 1990 | Meta-analysis | Ann Intern Med | Effect of intravenous streptokinase on early mortality by infarct location |
| [3396164](https://pubmed.ncbi.nlm.nih.gov/3396164/) | 1988 | Randomised trial analysis | Circulation | Western Washington trial; higher infarct artery patency with streptokinase and effects on ventricular function |
| [10163575](https://pubmed.ncbi.nlm.nih.gov/10163575/) | 1996 | Review | PharmacoEconomics | Streptokinase is as effective as alteplase given as a 3-hour infusion; economic appraisal |
| [9339259](https://pubmed.ncbi.nlm.nih.gov/9339259/) | 1997 | Review | Arch Mal Coeur Vaiss | Anti-streptokinase antibodies arise after administration |
| [10454969](https://pubmed.ncbi.nlm.nih.gov/10454969/) | 1999 | Review | Eur Heart J | Commentary "Streptokinase...never again" arguing against its continued use |

<!-- review:begin in-lt-20261225-streptokinase-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Streptokinase is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01305226](https://clinicaltrials.gov/study/NCT01305226) | A Trial Using Double-Bolus THR-100 Versus Streptokinase | Phase 3 | Completed | 120 | Sri Jayadeva Institute of Cardiology. · Narayana Hrudayalaya · Lotus Super speciality Hospita and 1 more | 2010-10 – 2011-08 |
| [NCT01977118](https://clinicaltrials.gov/study/NCT01977118) | Use of Streptokinase for Enhancement of Percutaneous Drainage of Pancreatic Necrosis | Phase 2/3 | Completed | 28 | Postgraduate Institute of Medical Education and Research | 2013-05 – 2014-12 |
| [NCT07360717](https://clinicaltrials.gov/study/NCT07360717) | To Compare the Efficacy & Safety of Ultra-Slow (24 hr) Low Dose (25 mg) Infusion of Alteplase Over Slow (24hr) Infusion of Streptokinase in Mechanical… | N/A | Completed | 100 | Dr.Sibasis Sahoo | 2024-11-01 – 2025-12-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-streptokinase-1 -->

## India Market Information

The recorded products are injections. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The data compiled for this report contain no approved indication text for any of them.

<!-- review:begin in-lic-20261201p-streptokinase-2 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient injections." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-streptokinase-2 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25099 | Allkinase 1500000IU Injection | Vial of 1 Injection | Valid |
| 32248 | Biokinase 1500000IU Injection | Vial of 1 Injection | Valid |
| 79976 | Eskinase 1.5MIU Injection | Vial of 1 ml Injection | Valid |
| 90342 | Fibrokinase 1500000IU Injection | Vial of 2 ml Injection | Valid |
| 98769 | Glaniknase Injection | Vial of 1 Injection | Valid |
| 107371 | Haemokinase Injection | Vial of 1 Injection | Valid |
| 108057 | Icikinase 1.5MIU Injection | Vial of 1 Injection | Valid |
| 116650 | Kabikinase 1.5 MIU Injection | Vial of 1 Injection | Valid |
| 116831 | Klotbuster 1500000IU Injection | Vial of 1 Injection | Valid |
| 122691 | Lupiflo 1500000IU Injection | Vial of 10 ml Injection | Valid |
| 191209 | Rthrombo 1500000IU Injection | Vial of 1 ml Injection | Valid |
| 199771 | Streptokinase 1500mg Injection | Vial of 1 Injection | Valid |
| 200746 | Stpase 1500000IU Injection | Vial of 10 ml Injection | Valid |
| 204083 | Streptase 1500000IU Injection | Vial of 1 ml Injection | Valid |
| 208080 | Streplife 1500000IU Injection | Vial of 10 ml Injection | Valid |
| 209206 | Shankinase 750000IU Injection | Vial of 1 Injection | Valid |
| 209939 | Streptase 750000IU Injection | Vial of 1 ml Injection | Valid |
| 210846 | Solonase 1.5MIU Injection | Vial of 1 Injection | Valid |
| 220461 | Thromboflux 1500000IU Injection | Vial of 10 ml Injection | Valid |
| 224478 | Thromboflux 750000IU Injection | Vial of 5 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-streptokinase-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Streptokinase the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 10 |
| Pack and dosage form | vial of 10 ml Injection | 4 |
| Pack and dosage form | vial of 1 ml Injection | 4 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Streptokinase (1500000IU) | 13 |
| Strength (first ingredient only, as recorded) | Streptokinase (750000IU) | 3 |
| Strength (first ingredient only, as recorded) | Streptokinase (1.5Million IU) | 1 |
| Strength (first ingredient only, as recorded) | Streptokinase (1.5 Million IU) | 1 |
| Strength (first ingredient only, as recorded) | Streptokinase (NA) | 1 |
| Strength (first ingredient only, as recorded) | Streptokinase (1500mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-streptokinase-1 -->

## Safety Considerations

- **Drug Interactions**: 122 interactions are recorded. Several are rated Major, mostly with other agents that affect bleeding or clotting:
  - Anticoagulants and antithrombotics: apixaban, betrixaban, bivalirudin and abciximab.
  - Other Major pairings: acalabrutinib, avapritinib, deferasirox, ibritumomab tiuxetan and tositumomab (I-131).
  - Moderate interactions include aspirin, NSAIDs (ibuprofen, ketorolac, celecoxib), aminocaproic acid, omega-3 fatty acids and ginger.
- **Guardrails from the evidence review**: bleeding and intracranial haemorrhage risk; anti-streptokinase antibodies and allergic reactions that limit repeat use; haemorrhagic infarction and septal rupture reported after thrombolysis in case-level and observational literature. Jaundice after streptokinase has also been reported in one case.

Package insert warnings and contraindications were not available in the data compiled for this report, so please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
The mechanism directly fits myocardial infarction, and several completed Phase 3 trials plus large randomised trial reviews support streptokinase in this setting. This is an established use rather than new repurposing, and the main concerns are bleeding, immunogenicity, and the availability of fibrin-specific agents and primary PCI.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator and manufacturers, which are currently missing and block formal safety screening
- Approved indication text for the Indian registrations
- Mechanism of action data from DrugBank to complete the mechanistic analysis
- A bleeding-risk and re-administration (antibody) management plan
- A comparison of streptokinase with fibrin-specific agents and primary PCI in the intended care setting

## Other Predicted Indications (Summary)

| Predicted Indication | Evidence Level | Decision | Comment |
|------|------|------|------|
| Coronary thrombosis | L1 | Proceed with Guardrails | Mechanism directly applies; the listed Phase 3 trial is in prosthetic valve thrombosis, not coronary |
| Peripheral arterial disease | L2 | Proceed with Guardrails | Literature only (Cochrane reviews, streptokinase vs urokinase); no registered trials; restrict to acute limb ischaemia |
| Peripheral vascular disease | L2 | Proceed with Guardrails | Overlaps with peripheral arterial occlusion; no registered trials |
| Septal, posteroinferior and posterolateral MI | L3 | Research Question | Subtypes of MI; no registered trials and mostly case-level literature |
| Prinzmetal angina | L5 | Hold | Mainly vasospasm, so weak mechanistic fit |
| Hemoglobinopathy | L5 | Hold | No clear mechanistic link |
| Partial deletion of the short arm of chromosome 16 | L5 | Hold | No supporting studies; likely a prediction artifact |

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL2108147 (streptokinase): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108147) |
| 2026-12-01 | "Streptokinase is a clot-dissolving (thrombolytic) enzyme given by injection, marketed in I" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "All 20 registrations are valid single-ingredient injections." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

