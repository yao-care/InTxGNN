---
layout: default
title: Fosinopril
parent: Model Prediction Only (L5)
nav_order: 381
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Fosinopril"
predicted_indications: ["malignant hypertensive renal disease", "pulmonary hypertension with unclear multifactorial mechanism", "pulmonary hypertension owing to lung disease and/or hypoxia", "Braddock syndrome"]
description: "Fosinopril: predicted new indication Malignant hypertensive renal disease (evidence level L5). In India: 4 listed products (4 not discontinued)"
---

# Fosinopril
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

## Fosinopril: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

Fosinopril is an ACE inhibitor originally used to treat hypertension.
The TxGNN model predicts it may be effective for **malignant hypertensive renal disease**,
but currently there are **no registered clinical trials** and **no relevant publications** supporting this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (4 of 4) – CDSCO approval status is not included in this data |
| Number of Listed Products | 4 (valid: 4) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosinopril: "In animals and humans, fosinopril sodium is hydrolyzed by esterases to the pharmacologically active form, fosinoprilat, a specific competitive inhibitor of angiotensin-converting enzyme (ACE). ACE is a peptidyl dipeptidase that catalyzes the conversion of angiotensin I to the vasoconstrictor substance, angiotensin II." ([DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35), label version 2023-11-27; accessed 2026-11-19.) Based on known information, fosinopril belongs to the ACE inhibitor class, its efficacy in hypertension is established, and it may mechanistically be applicable to malignant hypertensive renal disease.

Malignant hypertensive kidney disease involves severe blood pressure elevation and activation of the renin-angiotensin-aldosterone system (RAAS). Blocking angiotensin-converting enzyme is therefore biologically plausible. However, this prediction is essentially an extension of the approved hypertension indication rather than a true repurposing.

Other high-scoring predictions in the same list are:
- **Malignant renovascular hypertension** (0.9987): plausible because renal hypoperfusion drives RAAS activation, but caution is needed in bilateral renal artery stenosis because of the risk of acute kidney injury.
- **Pulmonary hypertension (unclear multifactorial mechanism, and due to lung disease/hypoxia)** (0.9987): the link is indirect, and ACE inhibitors have no established benefit here. Systemic vasodilation may also cause hypotension.
- **Braddock syndrome** (0.9981): no mechanistic rationale could be established; the score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature supports the top-ranked prediction. For the fourth-ranked prediction (pulmonary hypertension owing to lung disease and/or hypoxia), two publications were retrieved, and neither supports efficacy:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9923037](https://pubmed.ncbi.nlm.nih.gov/9923037/) | 1998 | Case report | Rev Mal Respir | Two patients on enalapril or fosinopril for hypertension developed hypoxic eosinophilic pneumonia; a safety signal, not a benefit |
| [31105790](https://pubmed.ncbi.nlm.nih.gov/31105790/) | 2019 | Preclinical (bioinformatics) | Exp Ther Med | Gene expression analysis in mouse mesangial cells related to diabetic nephropathy; unrelated to pulmonary hypertension |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 88071 | Fovas 20mg Tablet | Strip of 10 tablets | Valid |
| 88802 | Fovas 10mg Tablet | Strip of 10 tablets | Valid |
| 89526 | Fosinace 20mg Tablet | Strip of 10 tablets | Valid |
| 89754 | Fosinace 10mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-fosinopril-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fosinopril the data hold 4 product entries; entries not marked as discontinued: 4; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 4 |
| Strength (first ingredient only, as recorded) | Fosinopril (20mg) | 2 |
| Strength (first ingredient only, as recorded) | Fosinopril (10mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 4 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fosinopril-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: kidney disease, liver disease, pancreatitis, gallbladder disease, angioedema (including hereditary and ACE-inhibitor-related forms), systemic lupus erythematosus, diabetes mellitus and diabetic ketoacidosis, potassium deficiency, neutropenia/agranulocytosis, aortic stenosis and aortic valve disease, hypotensive disorder, hyperparathyroidism, hepatic coma/encephalopathy, connective tissue disease, and bone disease.
- **Drug Interactions**: 183 interactions were recorded. Major-level interactions include **potassium bicarbonate** and **potassium citrate** (risk of hyperkalaemia). Moderate-level interactions include corticosteroids (hydrocortisone, betamethasone, budesonide, triamcinolone, dexamethasone), antidiabetic drugs (metformin, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide), acetylsalicylic acid, morphine, bupropion, and dronabinol.
- **Special caution**: in bilateral renal artery stenosis (relevant to the renovascular prediction), ACE inhibition carries a risk of acute kidney injury. A published case report also links ACE inhibitors to hypoxic eosinophilic pneumonia.

Package insert warnings and contraindications were not available; please refer to the package insert for the official safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction scores highly in the model (0.9987), but there are no clinical trials or supporting literature, so the evidence level is L5. It is also largely an extension of the approved hypertension indication rather than a new therapeutic direction.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma website (a blocking gap for safety screening)
- Mechanism of action data (e.g. from DrugBank)
- A targeted search for clinical studies of ACE inhibitors in malignant hypertension and hypertensive nephropathy
- Approved indication text for the four marketed products
- A review of the safety profile in renal impairment and renal artery stenosis, given the long list of kidney-related and other contraindicated conditions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fosinopril Sodium (fosinopril) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fc38f1bb-f175-4a81-8ed9-c8701efdea35) |
| 2026-12-25 | Registration facts for India (counted over 4 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

