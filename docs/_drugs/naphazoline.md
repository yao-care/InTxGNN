---
layout: default
title: Naphazoline
parent: Model Prediction Only (L5)
nav_order: 578
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Naphazoline: predicted new indication Hypotrichosis simplex of the scalp (evidence level L5). Approved use: Temporary relief of eye redness (vasoconstrictor eye drop). The licen…"
monitor_inn: "Naphazoline"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "alopecia", "primary hereditary glaucoma", "hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "open-angle glaucoma", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
---

# Naphazoline
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Naphazoline: From Ocular Redness Relief to Hypotrichosis Simplex of the Scalp
{: .text-alpha }

## One-Sentence Summary

Naphazoline is a topical alpha-adrenergic vasoconstrictor, marketed in India as an eye drop that temporarily reduces eye redness.
The TxGNN model predicts it may be effective for **hypotrichosis simplex of the scalp**, but **no clinical trials and no publications** support this prediction, so it rests on model output alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Temporary relief of eye redness (vasoconstrictor eye drop). The licence records contain no approved indication text; this is taken from pharmacology data compiled for this report. |
| Predicted New Indication | Hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9983 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of naphazoline as: Adrenergic receptor alpha agonist ([ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706), CC BY-SA 3.0; accessed 2026-12-01.) Pharmacology records show that naphazoline binds alpha-1A, alpha-2A and alpha-2C adrenoceptors. It is a vasoconstrictor that narrows swollen blood vessels in the eye.

**The prediction is not mechanistically supported.** Hypotrichosis simplex of the scalp is a genetic disorder of hair development. A vasoconstrictor has no known way to change its underlying pathology. If anything, constricting scalp vessels could reduce follicle perfusion.

The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Supporting this view, the other top-ranked predictions include both hair-loss conditions (congenital hypotrichosis, alopecia areata, alopecia) and hair-overgrowth conditions (hypertrichosis). They also include unrelated congenital malformation syndromes. These predictions contradict one another, which suggests nonspecific scoring.

The one prediction with some ophthalmic plausibility is open-angle glaucoma. Alpha-agonists such as brimonidine lower intraocular pressure. Naphazoline is not an established IOP-lowering agent, however, and the retrieved paper does not study it.

## Literature Evidence

For the lead prediction, hypotrichosis simplex of the scalp, no related literature is currently available.

The only paper retrieved for any top-ranked prediction concerns a different drug class:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1295525](https://pubmed.ncbi.nlm.nih.gov/1295525/) | 1992 | Other (laser/corticosteroid study) | Aust N Z J Ophthalmol | Compared topical steroids and a non-steroid medication after argon laser trabeculoplasty for peripheral anterior synechiae and IOP. It does not study naphazoline and was retrieved for open-angle glaucoma (rank 8), not the lead prediction. |

## Clinical Trial Evidence

Currently no related clinical trials are registered for hypotrichosis simplex of the scalp, or for any of the other top 10 predicted indications.

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. All are ophthalmic products. The records contain no approved indication text.

<!-- review:begin in-lic-20261124-naphazoline-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Naphazoline has 20 valid single-ingredient registrations and no combination or cancelled registrations." Removed: it described the products as single-ingredient (or as having no combination products), which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124-naphazoline-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 85690 | Frinzy Plus Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 109468 | Ilin MC Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 109918 | Ilin Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 123377 | Life OK Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 137052 | Mil Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 141538 | Microsol Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 141671 | Medikul Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 142759 | Medikul C Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 151757 | Nefcoz Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 152122 | Nazol Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 152409 | Nezolin Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 154253 | Naphace Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 156983 | Nizoline Z Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 162589 | Optizee Plus Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 164326 | Opti Zee Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 165472 | Ocucel A Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 191011 | Red Rid Plus Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 193349 | Reecool Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 233961 | V-Kul Sterile Eye Drops | Packet of 10 ml Ophthalmic Solution | Valid |
| 250653 | Zicon Eye Drop | Packet of 5 ml Eye Drop | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-naphazoline-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Naphazoline the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | packet of 10 ml Eye Drop | 13 |
| Pack and dosage form | packet of 5 ml Eye Drop | 4 |
| Pack and dosage form | bottle of 10 ml Eye Drop | 2 |
| Pack and dosage form | packet of 10 ml Ophthalmic Solution | 1 |
| Strength (first ingredient only, as recorded) | Naphazoline (0.056%) | 9 |
| Strength (first ingredient only, as recorded) | Naphazoline (NA) | 9 |
| Strength (first ingredient only, as recorded) | Naphazoline (0.05%) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-naphazoline-1 -->

## Safety Considerations

- **Contraindications (not label text):** The following conditions are listed as cautions for naphazoline:
  - hypertension and other cardiovascular or heart disease
  - hyperglycaemia, diabetes mellitus and diabetic ketoacidosis
  - angle-closure glaucoma
  - hyperthyroidism, Graves disease and thyrotoxicosis
  - eye infections and conjunctivitis
- **Glaucoma concern:** Sympathomimetic vasoconstrictors can cause mydriasis and are used cautiously in narrow-angle glaucoma. This matters for the glaucoma-related predictions (primary hereditary glaucoma and open-angle glaucoma).
- **Drug interactions:** No drug-drug interactions were identified. The compiled data lists only pharmacological targets: alpha-1A, alpha-2A and alpha-2C adrenoceptors in humans, and the Taar4 gene in mouse.

Package insert warnings and contraindications could not be obtained, so please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical trials or literature. It also has no plausible mechanism, and vasoconstriction could be counterproductive for hair follicles. The drug is marketed in India only as an ophthalmic product, and the available safety data are limited.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory records (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Preclinical or mechanistic evidence that an alpha-adrenergic agonist can affect hair follicle biology
- Route compatibility assessment, since only ophthalmic products are marketed and any scalp use would need a new formulation
- If the project is redirected, a targeted literature search on alpha-agonists and intraocular pressure, with attention to the angle-closure risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1706 (naphazoline hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1706) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

