---
layout: default
title: Fludrocortisone
parent: Model Prediction Only (L5)
nav_order: 361
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Fludrocortisone: predicted new indication Primary cutaneous T-cell lymphoma (evidence level L5). Approved use: Not stated in the licence data compiled for this report"
monitor_inn: "Fludrocortisone"
predicted_indications: ["primary cutaneous T-cell lymphoma", "cystic teratoma", "spinal cord dermoid cyst", "dermoid cyst of ovary", "disease of orbital part of eye adnexa", "eye disease", "disease of orbital region", "exostosis"]
---

# Fludrocortisone
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Fludrocortisone: From Mineralocorticoid Replacement to Primary Cutaneous T-Cell Lymphoma
{: .text-alpha }

## One-Sentence Summary

Fludrocortisone is an oral corticosteroid with mainly mineralocorticoid activity, marketed in India as single-ingredient tablets.
The TxGNN model's top prediction is **primary cutaneous T-cell lymphoma**, but it is supported by **no clinical trials and no publications**, so it is a model prediction only.
The best-supported direction among the other predictions is **eye disease**, with **0 clinical trials** and **22 publications**, most of them indirect.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data compiled for this report |
| Predicted New Indication | Primary cutaneous T-cell lymphoma |
| TxGNN Prediction Score | 0.9958 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for fludrocortisone: "Corticosteroids are thought to act at least in part, by controlling the rate of synthesis of proteins. Although there are a number of instances in which the synthesis of specific proteins is known to be induced by corticosteroids, the links between the initial actions of the hormones and the final metabolic effects have not been completely elucidated. […] The physiologic action of fludrocortisone acetate is similar to that of hydrocortisone." ([DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2), label version 2026-06-24; accessed 2026-11-19.) Based on known information, fludrocortisone is a mineralocorticoid with some glucocorticoid activity. It is used clinically for conditions such as adrenal insufficiency and orthostatic hypotension, as seen in the literature compiled for this report.

For primary cutaneous T-cell lymphoma, the link is speculative. Glucocorticoid-mediated lymphocyte apoptosis could plausibly matter in T-cell malignancies. However, fludrocortisone's glucocorticoid potency is low, and corticosteroids used for this lymphoma are other agents. The high score (0.9958) reflects model similarity only, and no trial or publication supports it.

The other predictions are weaker still:
- **Cystic teratoma, spinal cord dermoid cyst, dermoid cyst of ovary, exostosis:** No plausible mechanistic link was found. These are structural or developmental lesions, typically managed surgically. The predictions probably reflect TxGNN model (deep learning) artifacts.
- **Disease of orbital part of eye adnexa, disease of orbital region:** Only a generic corticosteroid anti-inflammatory rationale exists, not specific to fludrocortisone.
- **Eye disease:** This has indirect and preclinical support (see Literature Evidence) and is the most credible of the predicted directions.

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for the top predicted indication, primary cutaneous T-cell lymphoma, or for any other predicted indication in the data compiled for this report.

---

## Literature Evidence

No literature was found for primary cutaneous T-cell lymphoma. The table below covers the most relevant publications for the best-supported alternative, **eye disease** (rank 6). Most other retrieved papers are reviews or case reports on autonomic, endocrine or renal conditions that mention fludrocortisone for its established uses, not for eye disease.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36161841](https://pubmed.ncbi.nlm.nih.gov/36161841/) | 2022 | Phase 1B study | BMJ Open Ophthalmol | Safety and tolerability of single intravitreal fludrocortisone acetate (1 mg and 2 mg) in geographic atrophy secondary to age-related macular degeneration |
| [34509498](https://pubmed.ncbi.nlm.nih.gov/34509498/) | 2021 | Preclinical | Exp Eye Res | Fludrocortisone showed anti-inflammatory and neuroprotective effects on Müller cell cytokine responses in retinal degeneration models |
| [11008895](https://pubmed.ncbi.nlm.nih.gov/11008895/) | 1999 | Clinical study (small) | Int Ophthalmol | Evaluated fludrocortisone for systemic hypotension in primary open-angle glaucoma patients, targeting a vascular risk factor rather than the eye disease directly |
| [17998043](https://pubmed.ncbi.nlm.nih.gov/17998043/) | 2007 | Review | Surv Ophthalmol | Non-IOP-lowering glaucoma approaches; notes fludrocortisone is used by some physicians to avoid blood pressure dips |
| [23430676](https://pubmed.ncbi.nlm.nih.gov/23430676/) | 2013 | Review | Klin Monbl Augenheilkd | Similar review of non-IOP-lowering glaucoma therapy, including salt and fludrocortisone |
| [31994621](https://pubmed.ncbi.nlm.nih.gov/31994621/) | 2019 | Review/case | Rev Assoc Med Bras | Autoimmune polyglandular syndrome type 2 (Addison's disease with thyroid disease and/or type 1 diabetes) |
| [15934882](https://pubmed.ncbi.nlm.nih.gov/15934882/) | 2005 | Review | Expert Opin Pharmacother | Pharmacological treatments for familial dysautonomia, a disorder with ophthalmological involvement |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 84139 | Floricot Tablet | Strip of 10 tablets | Valid |
| 85156 | Fludrol Tablet | Strip of 10 tablets | Valid |
| 136024 | Minocort Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, fludrocortisone is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-fludrocortisone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three registrations are valid single-ingredient oral products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-fludrocortisone-1 -->

---

<!-- review:begin in-lf-20261225-fludrocortisone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fludrocortisone the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 3 |
| Strength (first ingredient only, as recorded) | Fludrocortisone (100mcg) | 2 |
| Strength (first ingredient only, as recorded) | Fludrocortisone (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fludrocortisone-1 -->

## Safety Considerations

- **Drug Interactions:** 446 interactions were identified. Notable examples:
  - **Major:** Bupropion.
  - **Moderate:** Antidiabetic agents (acarbose, pioglitazone, alogliptin, linagliptin, canagliflozin, dapagliflozin, empagliflozin, chlorpropamide, albiglutide, dulaglutide), amphotericin B, aprepitant, acetylsalicylic acid, clarithromycin, bisacodyl, picosulfuric acid, and the anabolic steroids oxandrolone and oxymetholone.
- **Ocular considerations:** For any eye-related hypothesis, known corticosteroid ocular risks (raised intraocular pressure, cataract) must be weighed.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, primary cutaneous T-cell lymphoma, has no trials or literature and only a speculative mechanism, and the other model-only predictions lack plausible mechanisms. Eye disease is the only direction with indirect or preclinical support (a Phase 1B safety study and preclinical retinal work), and it has no efficacy evidence, so it is best treated as a research question rather than a candidate to advance.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications for the Indian products (a blocking gap for safety screening)
- Detailed mechanism of action data
- A focused hypothesis for the eye direction (for example, retinal degeneration neuroprotection or glaucoma with systemic hypotension), with efficacy data beyond the Phase 1B safety study
- Any preclinical or clinical evidence for primary cutaneous T-cell lymphoma, if that direction is to be pursued
- An assessment of route compatibility, since the marketed forms are oral tablets while the ocular studies used intravitreal administration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fludrocortisone acetate prescribing information, Major Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=933e28ef-05e8-419e-a786-21eab67f33a2) |
| 2026-12-01 | "All three registrations are valid single-ingredient oral products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

