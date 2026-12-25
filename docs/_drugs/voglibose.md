---
layout: default
title: Voglibose
parent: Model Prediction Only (L5)
nav_order: 896
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Voglibose"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "autoimmune oophoritis", "diffuse alopecia areata", "IDDM 1", "Wolman disease with hypolipoproteinemia and acanthocytosis", "familial apolipoprotein C-II deficiency", "cholesteryl ester storage disease", "opsismodysplasia"]
description: "Voglibose: predicted new indication Hypotrichosis simplex of the scalp (evidence level L5). In India: at least 20 listed products"
---

# Voglibose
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

## Voglibose: Hypotrichosis simplex of the scalp
{: .text-alpha }

## One-Sentence Summary

Voglibose is an alpha-glucosidase inhibitor originally used to treat type 2 diabetes mellitus.
The highest-ranked prediction with any supporting data is **type 1 diabetes mellitus** (the TxGNN model's top-ranked prediction, hypotrichosis simplex of the scalp, has no evidence behind it). Support is limited: **0 clinical trials** and **3 publications**, only one of which is a small clinical study.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypotrichosis simplex of the scalp |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 (type 1 diabetes mellitus); L5 for the other predictions |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold (type 1 diabetes mellitus is a research question only) |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of voglibose as: Alpha glucosidase inhibitor ([ChEMBL CHEMBL476960 (voglibose): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476960), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, voglibose inhibits alpha-glucosidase enzymes in the intestinal lumen. This delays carbohydrate digestion and absorption and blunts the rise in blood glucose after meals.

Type 1 and type 2 diabetes differ in cause, but both involve post-meal glucose spikes. Delayed carbohydrate absorption could therefore be a useful add-on to insulin in type 1 diabetes. A small 2000 study reported that voglibose taken before the evening meal reduced nocturnal hypoglycaemia in insulin-dependent patients on intensive insulin therapy. This is a narrower, adjunctive use within the same disease area rather than a truly new indication, and the signal is weak.

Most other high-scoring predictions have no plausible mechanism. Examples are the hair disorders (hypotrichosis simplex of the scalp, congenital hypotrichosis milia, diffuse alopecia areata), autoimmune oophoritis, and rare lysosomal or skeletal disorders (Wolman disease, cholesteryl ester storage disease, opsismodysplasia). Voglibose's listed Gaucher disease link likely explains the lysosomal storage disease predictions, but voglibose does not act on lysosomal acid lipase.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10778865](https://pubmed.ncbi.nlm.nih.gov/10778865/) | 2000 | Clinical study (small, 10 patients) | Metabolism | Voglibose 0.3 mg taken before the evening meal for 5 days was assessed for its effect on nocturnal hypoglycaemia in insulin-dependent diabetic patients on intensive insulin therapy; the title reports improvement |
| [39723258](https://pubmed.ncbi.nlm.nih.gov/39723258/) | 2024 | Review | Frontiers in Pharmacology | Reviews the effect of anti-diabetic drugs on dental implant outcomes in type 1 and type 2 diabetes; only indirectly relevant |
| [9778959](https://pubmed.ncbi.nlm.nih.gov/9778959/) | 1998 | Case report | Nihon Ronen Igakkai Zasshi | A 79-year-old woman with slowly progressive insulin-dependent diabetes, rheumatoid arthritis and Hashimoto disease; limited relevance |

<!-- review:begin in-lt-20261225-voglibose-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Voglibose is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02097342](https://clinicaltrials.gov/study/NCT02097342) | Effect of Linagliptin on Insulin Sensitivity and Pancreatic Beta Cell Function in Patients With Type 2 Diabetes Mellitus | Phase 4 | Unknown | 30 | Postgraduate Institute of Medical Education & Research | 2013-12 – 2015-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-voglibose-1 -->

## India Market Information

Voglibose is sold as oral tablets by many manufacturers. The registration records do not include approved indication text.

<!-- review:begin in-lic-20261124c-voglibose-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Voglibose is sold as single-ingredient oral tablets by many manufacturers." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-voglibose-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25009 | Aedig 0.2mg Tablet | Strip of 10 tablets | Valid |
| 32436 | Bosvo 0.3 Tablet | Strip of 10 tablets | Valid |
| 158493 | Nivogli 0.3mg Tablet | Strip of 10 tablets | Valid |
| 182050 | Prevog Fast 0.2mg Tablet MD | Strip of 10 tablet md | Valid |
| 182128 | Provog 0.2mg Tablet | Strip of 10 tablets | Valid |
| 195666 | Recebose 0.2mg Tablet | Strip of 10 tablets | Valid |
| 205946 | Sysvog 0.2mg Tablet | Strip of 10 tablets | Valid |
| 233839 | Vogo 0.2 Tablet | Strip of 15 tablets | Valid |
| 233934 | Vitaglic MV Tablet | Strip of 10 tablets | Valid |
| 235116 | Voglibase 0.3mg Tablet MD | Strip of 10 tablet md | Valid |
| 236512 | Vogstar 0.3mg Tablet | Strip of 10 tablets | Valid |
| 236769 | Vogliver 0.3mg Tablet | Strip of 10 tablets | Valid |
| 236965 | Volimed 02 Tablet | Strip of 10 tablets | Valid |
| 237440 | Vogi MD 0.2mg Tablet | Strip of 10 tablets | Valid |
| 238963 | Vogway 0.3mg Tablet | Strip of 10 tablets | Valid |
| 239642 | Voglisure 0.2mg Tablet MD | Strip of 10 tablet md | Valid |
| 239702 | Voglimera 0.3mg Tablet | Strip of 10 tablets | Valid |
| 240378 | Volpha 0.2mg Tablet MD | Strip of 10 tablet md | Valid |
| 240403 | Vogliauk 0.2mg Tablet | Strip of 10 tablets | Valid |
| 240517 | Vogwill 0.2mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-voglibose-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Voglibose the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 15 |
| Pack and dosage form | strip of 10 tablet md | 4 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Strength (first ingredient only, as recorded) | Voglibose (0.2mg) | 13 |
| Strength (first ingredient only, as recorded) | Voglibose (0.3mg) | 7 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-voglibose-1 -->

## Safety Considerations

- **Disease associations flagged as contraindications in the knowledge graph** (these are not label text): peripheral nervous system disease, peripheral neuropathy, and impaired renal function.

Please refer to the package insert for full safety information, including warnings and drug interactions.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only prediction with any supporting data is type 1 diabetes mellitus (L3), and that rests on one small, older study, an indirect review and a case report. All other predictions, including the top-scoring hypotrichosis simplex of the scalp, have no trials, no literature and no plausible mechanism, so they should not be pursued. Type 1 diabetes mellitus is best treated as a research question about adjunctive use, not a new indication.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India registration documents (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A controlled trial or systematic review of voglibose as an add-on to insulin in type 1 diabetes, with nocturnal hypoglycaemia as an outcome
- A safety review of hypoglycaemia risk with insulin, and of use in patients with renal impairment or peripheral neuropathy

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL476960 (voglibose): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476960) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

