---
layout: default
title: Eplerenone
parent: Model Prediction Only (L5)
nav_order: 316
evidence_level: L5
indication_count: 4
monitor_inn: "Eplerenone"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome"]
last_modified_at: 2026-11-24
description: "Eplerenone: predicted new indication Pulmonary hypertension owing to lung disease and/or hypoxia (evidence level L5). Approved use: Hypertension"
---

# Eplerenone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Eplerenone: From Hypertension to Pulmonary Hypertension Owing to Lung Disease and/or Hypoxia
{: .text-alpha }

## One-Sentence Summary

Eplerenone is a selective mineralocorticoid receptor antagonist; hypertension is its original indication.
The TxGNN model predicts it may be useful for **pulmonary hypertension owing to lung disease and/or hypoxia**,
but there are **0 clinical trials** and **13 publications** (mostly preclinical or indirectly related), so this remains a research question.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (relation recorded in the knowledge graph; no approved indication text is available in the local licence records) |
| Predicted New Indication | Pulmonary hypertension owing to lung disease and/or hypoxia |
| TxGNN Prediction Score | 0.9950 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eplerenone: "Eplerenone binds to the mineralocorticoid receptor and blocks the binding of aldosterone, a component of the renin-angiotensin-aldosterone-system (RAAS). Aldosterone synthesis, which occurs primarily in the adrenal gland, is modulated by multiple factors, including angiotensin II and non-RAAS mediators such as adrenocorticotropic hormone (ACTH) and potassium." ([DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a), label version 2025-06-23; accessed 2026-11-19.) Based on known pharmacology, eplerenone is a selective mineralocorticoid receptor (MR) antagonist, so it blocks aldosterone-driven signalling, which is mechanistically plausible for the predicted indication.

Preclinical work links hypoxia to MR activation and tissue fibrosis. Chronic intermittent hypoxia drove MR-dependent renal fibrosis in rats (PMID 35346763), and eplerenone improved atrial remodelling in a similar model (PMID 35568141). In pulmonary arterial hypertension (PAH) models, hypoxia raises aldosterone synthesis in pulmonary artery endothelial cells and promotes vascular fibrosis (PMID 25001622). MR antagonists, including eplerenone, reduced pulmonary vascular remodelling in rat models (PMIDs 29499691, 35043674).

These findings give a plausible but indirect link between the original indication (hypertension, which is also an MR-related vascular condition) and hypoxia-related pulmonary vascular disease. However, none of the cited studies measures pulmonary arterial pressure or pulmonary vascular resistance in patients with pulmonary hypertension due to lung disease or hypoxia. The very high TxGNN score is a computational prediction, not clinical evidence. Because the PAH studies address a different disease classification from the predicted one, they do not count as direct evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27230560](https://pubmed.ncbi.nlm.nih.gov/27230560/) | 2016 | Clinical study | Pol Arch Med Wewn | Eplerenone in resistant hypertension with obstructive sleep apnoea; assessed effect on apnoea severity and arterial stiffness (indirect relevance) |
| [41483355](https://pubmed.ncbi.nlm.nih.gov/41483355/) | 2026 | Review | Curr Hypertens Rep | Reviews aldosterone blockade for OSA-related hypertension, blood pressure control and oxygenation |
| [35043674](https://pubmed.ncbi.nlm.nih.gov/35043674/) | 2022 | Preclinical (rat) | Am J Physiol Lung Cell Mol Physiol | Eplerenone and spironolactone in established PAH (SU5416-hypoxia model); improved interventricular dependence |
| [29499691](https://pubmed.ncbi.nlm.nih.gov/29499691/) | 2018 | Preclinical | BMC Pulm Med | Eplerenone attenuated pulmonary vascular remodelling more than right ventricular remodelling in PAH |
| [25001622](https://pubmed.ncbi.nlm.nih.gov/25001622/) | 2014 | Preclinical | Circulation | Hypoxia upregulates StAR and aldosterone synthesis in pulmonary artery endothelial cells, promoting vascular fibrosis |
| [27006450](https://pubmed.ncbi.nlm.nih.gov/27006450/) | 2016 | Preclinical | FASEB J | Aldosterone upregulates Raptor (mTORC1) in pulmonary artery smooth muscle cells, promoting PAH |
| [35568141](https://pubmed.ncbi.nlm.nih.gov/35568141/) | 2022 | Preclinical (rat) | Cardiovasc Pathol | Eplerenone improved atrial remodelling induced by chronic intermittent hypoxia |
| [35346763](https://pubmed.ncbi.nlm.nih.gov/35346763/) | 2022 | Preclinical (rat) | Exp Gerontol | Chronic intermittent hypoxia induced renal fibrosis through MR activation |
| [39707386](https://pubmed.ncbi.nlm.nih.gov/39707386/) | 2024 | Preclinical | Cell Commun Signal | Eplerenone reduced cirrhosis-associated changes in hepatocyte glucose and lipid metabolism, with hypoxia-induced MR activation |
| [29682743](https://pubmed.ncbi.nlm.nih.gov/29682743/) | 2018 | Preclinical (animal) | Br J Pharmacol | Eplerenone prevented liver decompensation in cirrhosis |

<!-- review:begin in-lt-20261225-eplerenone-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Eplerenone is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00232180](https://clinicaltrials.gov/study/NCT00232180) | A Comparison Of Outcomes In Patients In New York Heart Association (NYHA) Class II Heart Failure When Treated With Eplerenone Or Placebo In Addition T… | Phase 3 | Completed | 2743 | Pfizer Investigational Site | 2006-03 – 2012-01 |
| [NCT00147589](https://clinicaltrials.gov/study/NCT00147589) | A Study to Evaluate the Efficacy and Safety of Eplerenone in the Treatment of Hypertension in Children. | Phase 3 | Completed | 320 | Pfizer Investigational Site | 2004-09 – 2007-01 |
| [NCT00147615](https://clinicaltrials.gov/study/NCT00147615) | The Long-term Study to Evaluate the Safety of Eplerenone in the Treatment of Hypertension in Children Aged 6 to 16 Years | Phase 3 | Completed | 140 | Pfizer Investigational Site | 2004-10 – 2006-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-eplerenone-1 -->

## India Market Information

At least 20 licences are recorded, and this list may be partial. The Quick Overview and the product table under India Market Information show the current number and status of the product records. No approved indication text is available in the local records, and some product names suggest co-packaged kits.

<!-- review:begin in-lic-20261124-eplerenone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All are valid single-ingredient records." Removed: it described the products as single-ingredient (or as having no combination products), which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124-eplerenone-1 -->

<!-- review:begin in-lic-20261124b-eplerenone-1 -->

> **Review correction (2026-11-24)**: Originally stated: "No approved indication text is available in the local records, and some product names suggest co-packaged kits, so this table shows only five of them." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-eplerenone-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 58453 | Dytor E 10 Combi Kit | Strip of 20 tablets | Valid |
| 58972 | Dytor E 20 Combi Kit | Strip of 20 tablets | Valid |
| 72354 | Eptus 25 Tablet | Strip of 15 tablets | Valid |
| 72754 | Exenta 25 Tablet | Strip of 10 tablets | Valid |
| 73087 | Epnone-T 10 Tablet Combikit | Strip of 20 tablet combikit | Valid |
| 73149 | Eplehef 50 Tablet | Strip of 10 tablets | Valid |
| 73151 | Ezuric 25mg Tablet | Strip of 10 tablets | Valid |
| 73592 | Exenta T 10 Kit | Strip of 20 tablets | Valid |
| 73625 | Eplerite 50 Tablet | Strip of 10 tablets | Valid |
| 73739 | Epnone 50 Tablet | Strip of 10 tablets | Valid |
| 74269 | Exenta 50 Tablet | Strip of 10 tablets | Valid |
| 76095 | Ezuric 50mg Tablet | Strip of 10 tablets | Valid |
| 77511 | Eplomax 25mg Tablet | Strip of 10 tablets | Valid |
| 77586 | Exenta T 20 Tablet | Strip of 10 tablets | Valid |
| 79321 | Eplecard 50mg Tablet | Strip of 10 tablets | Valid |
| 173813 | Planep-T 10 Kit | Strip of 20 tablets | Valid |
| 174460 | Planep-T 20 Kit | Strip of 10 tablets | Valid |
| 174802 | Planep 50 Tablet | Strip of 15 tablets | Valid |
| 217477 | Tide E 20 Tablet Combikit | Box of 20 tablet combikit | Valid |
| 219547 | Tide E 10 Tablet Combikit | Strip of 10 tablet combikit | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-eplerenone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Eplerenone the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 11 |
| Pack and dosage form | strip of 20 tablets | 4 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Pack and dosage form | box of 20 tablet combikit | 1 |
| Pack and dosage form | strip of 10 tablet combikit | 1 |
| Pack and dosage form | strip of 20 tablet combikit | 1 |
| Strength (first ingredient only, as recorded) | Eplerenone (25mg) | 13 |
| Strength (first ingredient only, as recorded) | Eplerenone (50mg) | 7 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-eplerenone-1 -->

## Safety Considerations

- **Knowledge-graph contraindication relations** (not label text): liver disease, gallbladder disease, diabetic nephropathy, impaired renal function disease.
- **Drug Interactions**: 108 interactions are recorded. Major-level examples include aprepitant, clarithromycin, clotrimazole, and potassium products (potassium citrate, potassium bicarbonate, potassium chloride). Moderate-level examples include corticosteroids (hydrocortisone, dexamethasone, prednisone), aspirin, SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin) and bupropion.

Please refer to the package insert for warnings and contraindications from label text, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication directly studies eplerenone in pulmonary hypertension due to lung disease or hypoxia. The support is a high model score and indirect preclinical or related-condition studies, so the evidence level is L5.

**To proceed, the following is needed:**
- Clinical or well-designed preclinical studies that measure pulmonary arterial pressure and vascular resistance in this specific disease
- Detailed mechanism of action data
- Package insert warnings and contraindications from the Indian labels, including hyperkalaemia and renal-impairment risks
- Approved indication text from the local licence records, to confirm the original use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Inspra (eplerenone) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a52bedc-8e2c-4116-a296-a87770676b4a) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

