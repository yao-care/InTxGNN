---
layout: default
title: Tyrosine
parent: Model Prediction Only (L5)
nav_order: 874
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Tyrosine: predicted new indication Cauda equina syndrome (evidence level L5). Approved use: Not stated in the registration records"
monitor_inn: "tyrosine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "angle-closure glaucoma", "hyperthyroidism", "postural orthostatic tachycardia syndrome", "hyperthyroxinemia", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "traumatic glaucoma", "aqueous misdirection", "neovascular glaucoma"]
---

# Tyrosine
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

## Tyrosine: From Thyroid Hormone Replacement Products to Cauda Equina Syndrome
{: .text-alpha }

## One-Sentence Summary

The data compiled for this report list tyrosine (DrugBank DB00135) under Indian registrations, most of them thyroid hormone tablets. The registration records contain no approved-indication text, so the original indication cannot be confirmed from them. The TxGNN model predicts **cauda equina syndrome** as the top new indication, but **no clinical trials and no relevant publications** support it. This is a computational prediction only.

<!-- review:begin in-lic-20261201p-tyrosine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The data compiled for this report list tyrosine (DrugBank DB00135) under 20 valid single-ingredient Indian registrations, most of them thyroid hormone tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-tyrosine-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the registration records |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Tyrosine is an amino acid and a precursor of catecholamines (dopamine, norepinephrine) and of thyroid hormones, but the data compiled for this report do not describe a mechanism for any specific therapeutic use.

Cauda equina syndrome is a compressive disorder of the lumbosacral nerve roots. No plausible pathway links tyrosine supplementation to this condition, and there are no trials or literature. The high score (rank 3450) should be treated as a model output that has not been validated.

Other predictions in the list have a somewhat stronger biological connection, but none has supporting efficacy data:

- **Hyperthyroidism and hyperthyroxinemia:** Tyrosine is a structural precursor of thyroid hormones. Giving more substrate would not be expected to treat excess hormone, and could theoretically be counterproductive.
- **Postural orthostatic tachycardia syndrome:** Catecholamine involvement is plausible. The only evidence is a case report of alpha-methyl-p-tyrosine, a tyrosine hydroxylase inhibitor, which acts in the opposite direction to tyrosine.
- **Resistance to thyroid hormone (receptor beta mutation):** This is a receptor-level defect, so more precursor would not be expected to correct it.
- **Glaucoma subtypes and aqueous misdirection:** No therapeutic link to tyrosine is shown.
- **Obsolete neurogenic bladder:** Catecholamines play a role in bladder control in principle, but there are no data, and the disease term is obsolete.

---

## Clinical Trial Evidence

No trials are registered for the top-ranked indication, cauda equina syndrome. Among the other predictions, only one trial was found:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT06264544](https://clinicaltrials.gov/study/NCT06264544) | NA | Not yet recruiting | 150 | Zinc, selenium and L-tyrosine supplement versus placebo for preventing thyrotoxicosis in adults with elevated TPOAb and the SEPP1 r25191G/A polymorphism (for hyperthyroidism, rank 4). This tests a combination, so tyrosine's contribution cannot be isolated, and no efficacy data exist. |

---

## Literature Evidence

No literature was found for cauda equina syndrome. The table below shows the most relevant papers retrieved for other predicted indications. None evaluates tyrosine as a treatment.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39063020](https://pubmed.ncbi.nlm.nih.gov/39063020/) | 2024 | Case report | Int J Mol Sci | Chronic fatigue syndrome case with a positive response to alpha-methyl-p-tyrosine, a tyrosine hydroxylase inhibitor (linked to POTS). It acts opposite to tyrosine. |
| [42812246](https://pubmed.ncbi.nlm.nih.gov/42812246/) | 2026 | Cohort | Front Med | Plasma amino acid alterations in early primary angle-closure glaucoma. This is an association only, not a treatment effect. |
| [27758063](https://pubmed.ncbi.nlm.nih.gov/27758063/) | 2017 | Cohort | Clin Exp Ophthalmol | Serum autoantibodies after acute angle-closure glaucoma attack. |
| [35087972](https://pubmed.ncbi.nlm.nih.gov/35087972/) | 2021 | Review | Rom J Ophthalmol | Review of neovascular glaucoma etiopathogenesis and treatment, centered on VEGF inhibition. |
| [15135777](https://pubmed.ncbi.nlm.nih.gov/15135777/) | 2004 | Review | Growth Horm IGF Res | Molecular mechanisms of end-organ hormone resistance. |
| [10579356](https://pubmed.ncbi.nlm.nih.gov/10579356/) | 1999 | Preclinical | Endocrinology | Three novel thyroid hormone receptor beta mutations (S314) impairing ligand binding in resistance to thyroid hormone. |
| [19169471](https://pubmed.ncbi.nlm.nih.gov/19169471/) | 2008 | Case report | Arq Bras Endocrinol Metabol | E449X thyroid hormone receptor beta mutation with autoimmune thyroid disease and neuropsychomotor involvement. |
| [22644448](https://pubmed.ncbi.nlm.nih.gov/22644448/) | 2012 | Review | Jpn J Ophthalmol | General review of retinal remodeling (linked to traumatic glaucoma). |

---

<!-- review:begin in-lt-20261225-tyrosine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tyrosine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05236946](https://clinicaltrials.gov/study/NCT05236946) | Observation or Upfront Cranial RT in Oncogene Mutated NSCLC With Asymptomatic BM: A Phase III RCT | Phase 3 | Recruiting | 190 | Tata Memorial Hospital | 2020-11-10 – 2026-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tyrosine-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The registration records contain no approved-indication text.

<!-- review:begin in-lic-20261201p-tyrosine-2 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations and no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-tyrosine-2 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 73934 | Euthyrox 12.5mcg Tablet | Bottle of 100 tablets | Valid |
| 106228 | Healtroxin 75mcg Tablet | Bottle of 120 tablets | Valid |
| 106750 | Hormonorm 25mcg Tablet | Bottle of 100 tablets | Valid |
| 122253 | Lethyrox 100 Tablet | Bottle of 100 tablets | Valid |
| 123597 | L-Thyroid 25mcg Tablet | Strip of 100 tablets | Valid |
| 158233 | Nek 25mcg Tablet | Bottle of 100 tablets | Valid |
| 214823 | Thyrox 50 Tablet | Bottle of 100 tablets | Valid |
| 215622 | Thyrox 37.5mcg Tablet | Bottle of 100 tablets | Valid |
| 216173 | Thyronorm 50mcg Tablet | Bottle of 30 tablets | Valid |
| 216209 | Thyrocip 100 Tablet | Bottle of 120 tablets | Valid |
| 218336 | Thirozex 125mcg Tablet | Bottle of 120 tablets | Valid |
| 220784 | Thyrocut 12.5 Tablet | Strip of 100 tablets | Valid |
| 223080 | Thyroloc 100mcg Tablet | Bottle of 120 tablets | Valid |
| 223205 | Thyrotek 50mcg Tablet | Bottle of 100 tablets | Valid |
| 223847 | Thyrovan 100mcg Tablet | Bottle of 100 tablets | Valid |
| 225942 | Thyrorich 150mcg Tablet | Bottle of 100 tablets | Valid |
| 226260 | Thyrosoft 50mcg Tablet | Strip of 100 tablets | Valid |
| 227050 | Thylomat 50mcg Tablet | Bottle of 100 tablets | Valid |
| 227725 | Thyroblu 100mcg Tablet | Bottle of 100 tablets | Valid |
| 229120 | Thyrokinz 50 Tablet | Bottle of 100 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral tablets.

---

<!-- review:begin in-lf-20261225-tyrosine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tyrosine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 100 tablets | 12 |
| Pack and dosage form | bottle of 120 tablets | 4 |
| Pack and dosage form | strip of 100 tablets | 3 |
| Pack and dosage form | bottle of 30 tablets | 1 |
| Strength (first ingredient only, as recorded) | Thyroxine (50mcg) | 6 |
| Strength (first ingredient only, as recorded) | Thyroxine (100mcg) | 5 |
| Strength (first ingredient only, as recorded) | Thyroxine (25mcg) | 3 |
| Strength (first ingredient only, as recorded) | Thyroxine (12.5mcg) | 2 |
| Strength (first ingredient only, as recorded) | Thyroxine (125mcg) | 1 |
| Strength (first ingredient only, as recorded) | Thyroxine (75mcg) | 1 |
| Strength (first ingredient only, as recorded) | Other items: 2 | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tyrosine-1 -->

## Safety Considerations

Please refer to the package insert for safety information. No warnings, contraindications, or drug interaction records were available in the data compiled for this report, and the knowledge-graph contraindication list is empty.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, cauda equina syndrome, has a high model score but no trials, no literature, and no plausible mechanism. The same is true of the other nine predictions. The only trial found tests a multi-component supplement and has not started recruiting. Package insert safety data are also missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the marketed products, which are a blocking gap for safety screening
- Confirmed original indication and mechanism of action data (for example from DrugBank)
- A mechanistic rationale or preclinical evidence linking tyrosine to the proposed indication
- Results from NCT06264544, with analysis separating tyrosine's effect from the other components, if the hyperthyroidism direction is pursued
- Route and formulation compatibility assessment for any new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "The data compiled for this report list tyrosine (DrugBank DB00135) under 20 valid single-i" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "There are 20 valid single-ingredient registrations and no cancelled ones." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

