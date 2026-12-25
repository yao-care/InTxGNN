---
layout: default
title: Tropicamide
parent: Model Prediction Only (L5)
nav_order: 871
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
description: "Tropicamide: predicted new indication Cauda equina syndrome (evidence level L5). Approved use: Cycloplegia"
monitor_inn: "Tropicamide"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome"]
---

# Tropicamide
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

## Tropicamide: From Cycloplegia to Cauda Equina Syndrome
{: .text-alpha }

## One-Sentence Summary

Tropicamide is a topical antimuscarinic eye drop, originally used for cycloplegia and short-acting pupil dilation (mydriasis) for eye examination.
The TxGNN model predicts it may be effective for **cauda equina syndrome**, but **no clinical trials and no publications** currently support this direction. The prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Cycloplegia |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9953 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (14 of 14) – CDSCO approval status is not included in this data |
| Number of Listed Products | 14 (valid: 14) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for tropicamide: "This anticholinergic preparation blocks the responses of the sphincter muscle of the iris and the ciliary muscle to cholinergic stimulation, dilating the pupil (mydriasis). The stronger preparation (1%) also paralyzes accommodation." ([DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d), label version 2023-02-15; accessed 2026-11-19.) Based on known information, tropicamide is a topical antimuscarinic (anticholinergic) agent. Pharmacology data show it acts on muscarinic receptors M2, M3, M4 and M5, and its efficacy in cycloplegia and mydriasis is established.

The model's link to cauda equina syndrome is probably driven by the shared antimuscarinic drug class and the bladder dysfunction that often follows this condition. Antimuscarinics can reduce detrusor overactivity. However, cauda equina syndrome typically causes an underactive bladder with urinary retention, where anticholinergics would be unhelpful or even harmful.

Tropicamide is also an ophthalmic preparation with minimal systemic exposure, so a plausible systemic mechanism is lacking. The link is purely computational and biologically weak.

Two other predictions were also reviewed, and both have the same evidence level (L5) and a Hold recommendation:
- **Obsolete neurogenic bladder (score 0.9913):** Muscarinic antagonism is a validated mechanism for neurogenic detrusor overactivity, so the class-level rationale is credible. Tropicamide has no bladder-selective profile or established dosing for this use, the disease term is obsolete in the ontology, and better-characterized antimuscarinics already exist.
- **Irritable bowel syndrome (score 0.9912):** Antispasmodic antimuscarinics are used for IBS cramping, which supports a class-level rationale. Tropicamide has no oral or systemic formulation or gastrointestinal data, and approved antispasmodics already cover this niche.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

In the Indian Medicine Dataset, tropicamide is recorded as eye drops. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available in the data compiled for this report.

<!-- review:begin in-lic-20261106-tropicamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Tropicamide has 14 valid single-ingredient registrations, all ophthalmic eye drops." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-tropicamide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 7953 | Auromide 1% Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 9675 | Appamide 10 mg/5 mg Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 9880 | Ahlmide P Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 66223 | Dilatine Eye Drop | Packet of 3 ml Eye Drop | Valid |
| 141425 | Meptrop Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 163729 | Optimide Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 215295 | Tropicacyl Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 215914 | Tropac Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 219022 | Tropicamet Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 219472 | Tropico Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 220232 | Tmide Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 220587 | Trophtha Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 221489 | Tropind Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 224585 | Tropeen 1% Eye Drop | Bottle of 5 ml Eye Drop | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-tropicamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tropicamide the data hold 14 product entries; entries not marked as discontinued: 14; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 5 ml Eye Drop | 7 |
| Pack and dosage form | packet of 5 ml Eye Drop | 6 |
| Pack and dosage form | packet of 3 ml Eye Drop | 1 |
| Strength (first ingredient only, as recorded) | Tropicamide (1% w/v) | 12 |
| Strength (first ingredient only, as recorded) | Tropicamide (NA) | 1 |
| Strength (first ingredient only, as recorded) | Tropicamide (10mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 14 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tropicamide-1 -->

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text):** The following conditions are linked to contraindication edges for tropicamide: hypertension and hypertensive disorder, open-angle, angle-closure and closed-angle glaucoma, ocular hypertension, diabetes mellitus, diabetic ketoacidosis, sudden cardiac arrest, heart conduction disease, hyperthyroidism, Graves disease, thyrotoxicosis, myocardial ischemia and coronary artery disease.
- **Drug Interactions:** 10 interacting drugs were identified, but severity levels are unclassified. They are atropine, potassium chloride, vancomycin, simvastatin, prednisolone, famotidine, warfarin, lidocaine, fluconazole and brimonidine. Pharmacology data also list muscarinic receptor binding at M2, M3, M4 and M5.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predictions for cauda equina syndrome, neurogenic bladder and irritable bowel syndrome have high model scores but no clinical trials or publications. The mechanistic link is weak for an ophthalmic, minimally absorbed drug. For cauda equina syndrome, the likely bladder-retention picture makes an antimuscarinic potentially harmful.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from Indian regulatory sources, which are currently missing and block safety screening
- Detailed mechanism of action data (for example from DrugBank)
- Preclinical or pharmacokinetic evidence that a systemically active, safe dose can be achieved for any non-ophthalmic use
- A review of whether the prediction is clinically meaningful for cauda equina syndrome, or whether neurogenic bladder or IBS is a more sensible direction, given that established antimuscarinics already exist for those

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mydriacyl (tropicamide) prescribing information, Alcon Laboratories, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0d4f4a2e-eb00-4c65-b3fa-baf5738d468d) |
| 2026-12-25 | Registration facts for India (counted over 14 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

