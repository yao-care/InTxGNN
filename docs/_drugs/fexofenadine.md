---
layout: default
title: Fexofenadine
parent: Model Prediction Only (L5)
nav_order: 351
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Fexofenadine: predicted new indication Rosacea conjunctivitis (evidence level L5). Approved use: Allergic rhinitis (also vasomotor rhinitis, atopic…"
monitor_inn: "Fexofenadine"
predicted_indications: ["rosacea conjunctivitis"]
---

# Fexofenadine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Fexofenadine: From Allergic Rhinitis to Rosacea Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Fexofenadine is a peripheral H1-receptor antagonist (antihistamine), originally used for allergic rhinitis, allergic conjunctivitis and idiopathic urticaria.
The TxGNN model predicts it may be effective for **rosacea conjunctivitis**, but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis (also vasomotor rhinitis, atopic, papillary and vernal conjunctivitis, idiopathic urticaria) |
| Predicted New Indication | Rosacea conjunctivitis |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of fexofenadine as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618), CC BY-SA 3.0; accessed 2026-12-01.) Based on known pharmacology, fexofenadine is a selective peripheral H1-receptor antagonist. Its efficacy in allergic and other forms of conjunctivitis is already recognised, and it may be mechanistically applicable to rosacea conjunctivitis.

The plausible link is symptomatic. H1 blockade could relieve histamine-mediated ocular itching, redness and hyperaemia that may accompany ocular rosacea. Fexofenadine is also not antimuscarinic, so it does not cause the tear-film drying seen with first-generation antihistamines.

The link is weak, however. Ocular rosacea is driven mainly by meibomian gland dysfunction, tear-film instability, bacterial or *Demodex*-related inflammation and neurovascular dysregulation. Antihistamines are not an established treatment for these mechanisms, and oral fexofenadine has no anti-inflammatory or antimicrobial action relevant to them. Any benefit would probably be limited to relieving an allergic-like component. The very high TxGNN score is a computational prediction and not clinical evidence.

## India Market Information

The recorded fexofenadine products are oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not available for these registrations.

<!-- review:begin in-lic-20261201p-fexofenadine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Fexofenadine has 20 valid single-ingredient registrations in India, all oral tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-fexofenadine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 11102 | Alfexo 120mg Tablet | Strip of 10 tablets | Valid |
| 11185 | Afexdine 180mg Tablet | Strip of 10 tablets | Valid |
| 21717 | Astodine 180mg Tablet | Strip of 10 tablets | Valid |
| 76564 | Eligra 120mg Tablet | Strip of 10 tablets | Valid |
| 85413 | Ffn-Pil 180mg Tablet | Strip of 5 tablets | Valid |
| 85706 | Fexor 180mg Tablet | Strip of 10 tablets | Valid |
| 87134 | Fexotavo 180mg Tablet | Strip of 10 tablets | Valid |
| 87564 | Faxdin 120mg Tablet | Strip of 10 tablets | Valid |
| 88789 | Fexomax 120mg Tablet | Strip of 10 tablets | Valid |
| 89643 | Fenorest 180mg Tablet | Strip of 10 tablets | Valid |
| 90504 | Fexotech 120 Tablet | Strip of 10 tablets | Valid |
| 90925 | Faxodas 120mg Tablet | Strip of 6 tablets | Valid |
| 91945 | Fexise 180mg Tablet | Strip of 10 tablets | Valid |
| 92135 | Fexosep 120 Tablet | Strip of 10 tablets | Valid |
| 92582 | Fenexo 180mg Tablet | Strip of 10 tablets | Valid |
| 93422 | Fextree 120mg Tablet | Strip of 10 tablets | Valid |
| 105335 | Histos 180 Tablet | Strip of 10 tablets | Valid |
| 105589 | Histagra 120mg Tablet | Strip of 10 tablets | Valid |
| 110792 | Intrafen 180 Tablet | Strip of 6 tablets | Valid |
| 198418 | Rebafex 180 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

- **Contraindications (from the TxGNN model (deep learning), not label text; may reflect similarities the model learned between related diseases, not biological evidence)**: The model links fexofenadine with caution in the following conditions:
  - Cardiovascular: hypertension and hypertensive disorder; coronary artery disease, coronary atherosclerosis, arteriosclerosis and atherosclerosis.
  - Metabolic and endocrine: diabetes mellitus and diabetic ketoacidosis; hyperthyroidism, Graves disease and thyrotoxicosis.
  - Renal, urinary and ocular: kidney disease and pyoureter; benign prostatic hyperplasia; angle-closure (closed-angle) glaucoma.
- **Drug Interactions**: 473 interactions are recorded. Examples classed as **Moderate**:
  - Antacids: magnesium hydroxide, aluminum hydroxide, magaldrate and magnesium carbonate.
  - Other drugs: eliglustat, eluxadoline and rolapitant.

  Examples classed as **Minor** are clarithromycin, miconazole and clotrimazole. Several other interactions (for example cimetidine, famotidine, epinephrine and doxycycline) have no assigned severity level.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications (Evidence Level L5). The mechanistic link is limited to symptomatic itch and redness relief, and antihistamines do not address the main causes of ocular rosacea.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma source, which are required before safety screening
- Mechanism of action data from DrugBank
- A literature and trial search on antihistamines in ocular rosacea, to find any real-world or preclinical support
- A review of route compatibility, since the predicted indication may favour topical ocular delivery and only oral tablets are registered in India
- Early-stage studies, for example of symptom relief in ocular rosacea patients with an allergic component, before any further investment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Fexofenadine has 20 valid single-ingredient registrations in India, all oral tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200618 (fexofenadine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200618) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

