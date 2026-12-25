---
layout: default
title: Tegaserod
parent: Model Prediction Only (L5)
nav_order: 810
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Tegaserod: predicted new indication Migraine disorder (evidence level L5). Approved use: Not available in the registration data"
monitor_inn: "Tegaserod"
drugbank_id: DB01079
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Tegaserod
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Tegaserod: From Gastrointestinal Motility Disorder to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Tegaserod is a serotonin 5-HT4 receptor partial agonist marketed in India as a single-ingredient oral tablet. The approved indication text is not available in the data compiled for this report.
The TxGNN model predicts it may be effective for **migraine disorder**, but there are currently **0 clinical trials** and only **1 review article** supporting this direction, so the prediction rests mainly on computational inference.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available in the registration data (the pharmacology suggests a gastrointestinal motility indication, but this is not confirmed by the data) |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9947 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of tegaserod as: Serotonin 4 (5-HT4) receptor partial agonist ([ChEMBL CHEMBL1516474 (tegaserod maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1516474), CC BY-SA 3.0; accessed 2026-12-01.) Based on known pharmacology, tegaserod is a 5-HT4 receptor partial agonist with activity at other serotonin receptors, including 5-HT2B. It acts as a prokinetic agent, increasing gastrointestinal motility.

Serotonin signalling is central to migraine biology, since triptans act on 5-HT1B/1D receptors. Gastric stasis and nausea are also common during migraine attacks. A prokinetic effect could therefore plausibly improve absorption of oral abortive drugs or relieve associated gastrointestinal symptoms.

However, 5-HT4 agonism has no established direct antimigraine mechanism. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; it does not replace clinical evidence. The second-ranked prediction, **migraine with brainstem aura** (score 0.9929), is a migraine subtype. It most likely reflects its closeness to the parent migraine disease as learned by the model rather than independent evidence, and it has no clinical trials or literature.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19220673](https://pubmed.ncbi.nlm.nih.gov/19220673/) | 2009 | Review | J Gastroenterol Hepatol | Reviews the effectiveness of prokinetic agents against diseases outside the gastrointestinal tract, including the central nervous system. It is general to the drug class and not specific to tegaserod in migraine. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 109868 | Ibsinorm 6mg Tablet | Strip of 10 tablets | Valid |
| 109966 | Ibsinorm 2mg Tablet | Strip of 10 tablets | Valid |
| 220649 | Tegod 6mg Tablet | Strip of 10 tablets | Valid |
| 221377 | Tegaspa 6mg Tablet | Strip of 10 tablets | Valid |
| 221586 | Tibs 6mg Tablet | Strip of 10 tablets | Valid |
| 222429 | Tegibs 6mg Tablet | Strip of 10 tablets | Valid |
| 223563 | Tegaser 6mg Tablet | Strip of 10 tablets | Valid |
| 224479 | Tegibs 2mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, tegaserod is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-tegaserod-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 8 registrations are valid single-ingredient oral products. None are cancelled or combination products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-tegaserod-1 -->

<!-- review:begin in-lf-20261225-tegaserod-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tegaserod the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Strength (first ingredient only, as recorded) | Tegaserod (6mg) | 6 |
| Strength (first ingredient only, as recorded) | Tegaserod (2mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tegaserod-1 -->

## Safety Considerations

- **Contraindications (from knowledge graph links, not label text)**: The TxGNN knowledge graph links tegaserod to the following conditions as contraindications:
  - Liver disease
  - Gallbladder and biliary tract disease
  - Obstructive jaundice
  - Stroke and cerebrovascular disorders
  - Cerebral infarction
  - Myocardial infarction and coronary thrombosis
  - Hemoglobinopathy
  - Ileus and intestinal obstruction
  - Diarrheal disease
  - Ischemic colitis

  The cardiovascular and cerebrovascular links are particularly relevant for migraine, because migraine patients, especially those with aura, already carry a higher stroke risk.
- **Drug Interactions**: 238 interactions were recorded. Those with a stated severity are minor, with ethinylestradiol and digoxin. Others have unclassified severity, including cyclosporine, pravastatin, valsartan, ramipril, tramadol, fluconazole, erythromycin, azithromycin, ticlopidine, pantoprazole and torasemide. Tramadol and the macrolides are worth checking if tegaserod were combined with typical migraine care.

Please refer to the package insert for label warnings, which were not available in the compiled data.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a computational score and one general review of prokinetic agents, with no clinical trials. The mechanistic link is indirect. The knowledge-graph contraindications for stroke and myocardial infarction raise a safety concern in a population at vascular risk.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indication text from the India Pharma website (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A targeted literature search on tegaserod and 5-HT4 agonists in migraine, including migraine-associated gastroparesis and nausea
- A cardiovascular and cerebrovascular risk assessment for use in migraine patients
- Early-phase clinical evidence, for example a pilot study on absorption of oral abortive drugs or relief of gastrointestinal symptoms during attacks

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All 8 registrations are valid single-ingredient oral products. None are cancelled or combi" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1516474 (tegaserod maleate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1516474) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

