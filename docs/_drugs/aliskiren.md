---
layout: default
title: Aliskiren
parent: Model Prediction Only (L5)
nav_order: 34
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Aliskiren: predicted new indication Pulmonary hypertension with unclear multifactorial mechanism (evidence level L5). Approved use: Hypertension / hypertensive disorder"
monitor_inn: "Aliskiren"
predicted_indications: ["pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease", "cerebrovascular disorder"]
---

# Aliskiren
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

## Aliskiren: From Hypertension to Pulmonary Hypertension with Unclear Multifactorial Mechanism
{: .text-alpha }

## One-Sentence Summary

Aliskiren is a direct renin inhibitor originally used to treat hypertension.
The TxGNN model predicts it may be effective for **pulmonary hypertension owing to lung disease and/or hypoxia**, but **no clinical trials** and only **4 mostly preclinical publications** currently support this direction.
Among the seven predicted indications, the most developed evidence is for **cerebrovascular disorder** (1 terminated Phase 2/3 trial and 12 publications).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension / hypertensive disorder |
| Predicted New Indication | Pulmonary hypertension owing to lung disease and/or hypoxia (rank 2; rank 1 is pulmonary hypertension with unclear multifactorial mechanism) |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

*Note: Rank 1 (pulmonary hypertension with unclear multifactorial mechanism) has no trials or publications (L5). This report focuses on rank 2, which has the more informative evidence, and summarises the other predictions at the end.*

## Why is This Prediction Reasonable?

Aliskiren is a direct renin inhibitor. It blocks the first, rate-limiting step of the renin-angiotensin-aldosterone system (RAAS), which lowers angiotensin II production. This description reflects the drug's known class. According to the Mechanism of Action section of the US FDA-approved prescribing information for aliskiren: "Renin is secreted by the kidney in response to decreases in blood volume and renal perfusion. Renin cleaves angiotensinogen to form the inactive decapeptide angiotensin I (Ang I). Ang I is converted to the active octapeptide angiotensin II (Ang II) by ACE and non-ACE pathways." ([DailyMed: aliskiren prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f3fd2503-25ef-4660-a29a-f62c491e28fb), label version 2022-12-30; accessed 2026-11-19.)

Hypertension and pulmonary hypertension are both vascular pressure disorders, and RAAS activation may contribute to pulmonary vascular remodelling. Animal studies show that intermittent hypoxia drives angiotensin II-mediated effects. Aliskiren reduced hypoxia-induced atrial remodelling in rats (PMID 32982180), and intermittent hypoxia causes sympathoexcitation through circulating angiotensin II (PMID 29645283).

These findings support RAAS involvement in hypoxia-related pathology. However, they come from animal and in vitro models, mostly address atrial remodelling or autonomic effects rather than pulmonary vascular disease, and include no human data. The high TxGNN score is likely driven by overlap with the approved hypertension indication.

## Clinical Trial Evidence

Currently no related clinical trials registered for this indication.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [32982180](https://pubmed.ncbi.nlm.nih.gov/32982180/) | 2020 | Preclinical (animal) | Drug Des Devel Ther | Investigates aliskiren's role in atrial remodelling in a chronic intermittent hypoxia rat model |
| [29645283](https://pubmed.ncbi.nlm.nih.gov/29645283/) | 2018 | Preclinical (animal) | J Physiol | Sympathoexcitation after intermittent hypoxia is mediated by circulating angiotensin II; RAS inhibition prevents these effects |
| [39133776](https://pubmed.ncbi.nlm.nih.gov/39133776/) | 2024 | Preclinical (in vitro) | Am J Physiol Regul Integr Comp Physiol | Tests angiotensin release from brain slices; indirect relevance |
| [26502369](https://pubmed.ncbi.nlm.nih.gov/26502369/) | 2016 | Preclinical (mechanistic) | Transplantation | Calcineurin inhibitors upregulate local renal renin and VEGF; indirect relevance |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 187625 | Rasilez 150mg Tablet FC | Strip of 7 Tablet FC | Valid |
| 189755 | Rasilez 300mg Tablet FC | Strip of 7 Tablet FC | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, aliskiren is recorded as oral tablets (Rasilez). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-aliskiren-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are valid single-ingredient products from Novartis India Ltd (oral tablets)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-aliskiren-1 -->

## Safety Considerations

Safety information from the knowledge graph (not package insert text) lists the following diseases as contraindication-related for aliskiren:

- **Angioedema**: including hereditary, acquired, and RAAS-blocker-induced forms
- **Liver and biliary disease**: liver failure, liver disease, hepatic coma/encephalopathy, pancreatitis, gallbladder disease, neonatal jaundice
- **Renal and electrolyte disorders**: impaired renal function, anuria, renal artery obstruction, potassium deficiency, hypercalcaemia, nephrocalcinosis, phosphorus metabolism disease, hyperparathyroidism, osteitis fibrosa
- **Metabolic disorders**: diabetes mellitus, diabetic ketoacidosis, gout, hyperuricaemia
- **Haematological disorders**: neutropenia, agranulocytosis
- **Other**: hypotensive disorder, systemic lupus erythematosus (including paediatric)

**Drug interactions:** 114 interactions were identified; those listed are all moderate severity. Examples include:
- Corticosteroids (hydrocortisone, prednisolone, prednisone, dexamethasone, betamethasone, budesonide)
- SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin, ertugliflozin)
- Potassium supplements (potassium chloride, bicarbonate, citrate, gluconate)
- Aspirin, aprepitant, clarithromycin, clotrimazole, miconazole, eliglustat

Literature from the ALTITUDE trial also raised concerns about combining aliskiren with ACE inhibitors or ARBs in diabetic patients (hypotension, stroke, hyperkalaemia, renal events). Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score is very high, but there are no clinical trials and the supporting literature is entirely preclinical and mostly indirect, with no pulmonary vascular data. The prediction is likely driven by overlap with the approved hypertension indication.

**Summary of other predicted indications:**

| Rank | Predicted Indication | Evidence Level | Decision |
|------|------|------|------|
| 1 | Pulmonary hypertension with unclear multifactorial mechanism | L5 | Hold |
| 3 | Malignant renovascular hypertension | L4 | Hold |
| 4 | Malignant hypertensive renal disease | L5 | Hold |
| 5 | Braddock syndrome | L5 | Hold |
| 6 | Chronic pulmonary heart disease | L4 | Hold |
| 7 | Cerebrovascular disorder | L5 | Research Question |

Cerebrovascular disorder has the strongest support: animal studies show neuroprotection (PMIDs 21124781, 27180190, 21859961), and trial NCT01417104 (ALPINE, Phase 2/3, terminated, 71 participants, surrogate MRI plaque endpoint) tested aliskiren in atherosclerosis. Human evidence for stroke treatment is indirect.

**To proceed, the following is needed:**
- Mechanism of action data and package insert warnings and contraindications (currently unavailable)
- Preclinical studies in pulmonary vascular models (e.g. hypoxia-induced pulmonary hypertension) to test the RAAS hypothesis directly
- A safety plan addressing the contraindication signals above, especially angioedema, renal impairment, hyperkalaemia, and combination use with ACE inhibitors/ARBs in diabetic patients
- For cerebrovascular disorder: a prospective trial with clinical stroke or cognitive endpoints

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism of action data is not available in the data compiled for this report, so this description reflects the drug's known class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: aliskiren prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f3fd2503-25ef-4660-a29a-f62c491e28fb) |
| 2026-12-01 | "Both licences are valid single-ingredient products from Novartis India Ltd (oral tablets)." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

