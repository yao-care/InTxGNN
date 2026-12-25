---
layout: default
title: Miglitol
parent: Model Prediction Only (L5)
nav_order: 552
evidence_level: L5
indication_count: 9
monitor_inn: "Miglitol"
predicted_indications: ["focal stiff limb syndrome", "classic stiff person syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pancreatic agenesis", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy"]
last_modified_at: 2026-11-24
description: "Miglitol: predicted new indication Focal stiff limb syndrome (evidence level L5). In India: 18 listed products (18 not discontinued)"
---

# Miglitol
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Miglitol: Focal stiff limb syndrome
{: .text-alpha }

## One-Sentence Summary

Miglitol is an oral alpha-glucosidase inhibitor, and type 2 diabetes mellitus is its original use.
The TxGNN model predicts it may be effective for **focal stiff limb syndrome**,
but there are currently **0 clinical trials** and **0 publications** supporting this direction, so the prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Focal stiff limb syndrome |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (18 of 18) – CDSCO approval status is not included in this data |
| Number of Listed Products | 18 (valid: 18) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for miglitol: "In contrast to sulfonylureas, miglitol tablets do not enhance insulin secretion. The antihyperglycemic action of miglitol results from a reversible inhibition of membrane-bound intestinal α-glucoside hydrolase enzymes. Membrane-bound intestinal α-glucosidases hydrolyze oligosaccharides and disaccharides to glucose and other monosaccharides in the brush border of the small intestine." ([DailyMed: miglitol prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f16ecb50-e54e-43e1-8789-eaf5bc94f332), label version 2022-04-01; accessed 2026-11-19.) Based on general pharmacology, miglitol is an intestinal alpha-glucosidase inhibitor that delays carbohydrate absorption and has minimal systemic exposure.

Focal stiff limb syndrome, like classic stiff person syndrome, is an autoimmune or neurological disorder involving reduced GABAergic and glycinergic inhibition (for example anti-GAD or anti-glycine receptor antibodies). No credible mechanistic link to miglitol was identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The same pattern applies to the other top-ranked predictions:

- **Classic stiff person syndrome** (score 0.9987): frequent comorbid type 1 diabetes likely inflates the score. Miglitol has no known effect on GABA signalling or autoimmunity.
- **Thiamine-responsive dysfunction syndrome** (0.9987): diabetes is a feature of the disease, but thiamine supplementation is the disease-specific treatment.
- **Opsismodysplasia** (0.9987): the INPPL1 (SHIP2) gene relates to insulin signalling, but miglitol does not act on this pathway.
- **Lipodystrophy-type conditions** (drug-induced localized, centrifugal, pressure-induced, idiopathic; 99.70–0.9973): these appear to be clustering artefacts with no link to carbohydrate absorption.
- **Pancreatic agenesis** (0.9971): patients need insulin and enzyme replacement, and miglitol cannot substitute for them.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records contain no approved-indication text.

<!-- review:begin in-lic-20261201s-miglitol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 18 valid single-ingredient licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-miglitol-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 65318 | Diamig 50mg Tablet | Strip of 10 tablets | Valid |
| 67698 | Diamig 25mg Tablet | Strip of 10 tablets | Valid |
| 76480 | Etilox 25mg Tablet | Strip of 10 tablets | Valid |
| 79261 | Elitox 50mg Tablet | Strip of 10 tablets | Valid |
| 98982 | Glock 25mg Tablet | Strip of 10 tablets | Valid |
| 100818 | Glybloc 25mg Tablet | Strip of 10 tablets | Valid |
| 101510 | Glybloc 50mg Tablet | Strip of 10 tablets | Valid |
| 135320 | Mignar 25 Tablet | Strip of 15 tablets | Valid |
| 136339 | Mignar 50 Tablet | Strip of 15 tablets | Valid |
| 137595 | Misobit 50 Tablet | Strip of 10 tablets | Valid |
| 138092 | Minerva 25mg Tablet | Strip of 10 tablets | Valid |
| 139003 | Misobit 25 Tablet | Strip of 10 tablets | Valid |
| 139263 | Migtor 25mg Tablet | Strip of 10 tablets | Valid |
| 142209 | Minerva 50mg Tablet | Strip of 10 tablets | Valid |
| 142594 | Migset 25mg Tablet | Strip of 10 tablets | Valid |
| 143524 | Miglit 50mg Tablet | Strip of 10 tablets | Valid |
| 143679 | Migtor 50mg Tablet | Strip of 10 tablets | Valid |
| 144605 | Miglit 25mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-miglitol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Miglitol the data hold 18 product entries; entries not marked as discontinued: 18; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 16 |
| Pack and dosage form | strip of 15 tablets | 2 |
| Strength (first ingredient only, as recorded) | Miglitol (25mg) | 10 |
| Strength (first ingredient only, as recorded) | Miglitol (50mg) | 8 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 18 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-miglitol-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text)**: contraindication links exist for kidney disease, pyoureter, inflammatory bowel disease, infectious disease, ulcerative colitis, hypoglycaemia and injury.
- **Drug Interactions**: 241 interactions are recorded. Examples at moderate level include phenylephrine, pseudoephedrine, epinephrine, salbutamol, formoterol, hydrochlorothiazide, acetazolamide, ethinylestradiol, estradiol, hydrocortisone, triamcinolone, alpelisib, aripiprazole, asenapine, ethanol and asparaginase. Minor-level examples include ranitidine and topical corticosteroids (hydrocortisone, alclometasone).
- **Population concern**: in conditions with exocrine pancreatic insufficiency, such as pancreatic agenesis, gastrointestinal effects and malabsorption are an unresolved concern.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication studies miglitol in focal stiff limb syndrome, and no credible mechanistic link was identified. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Established therapies already act on the relevant pathways.

**To proceed, the following is needed:**
- Mechanism of action data for miglitol
- Package insert warnings and contraindications from the India licence holders
- Any preclinical or clinical rationale linking alpha-glucosidase inhibition to GABAergic or glycinergic dysfunction
- Reassessment of lower-ranked predictions, or of other drugs, if a mechanism-based candidate is sought

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: miglitol prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f16ecb50-e54e-43e1-8789-eaf5bc94f332) |
| 2026-12-01 | "There are 18 valid single-ingredient licences." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 18 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

