---
layout: default
title: Carfilzomib
parent: Model Prediction Only (L5)
nav_order: 148
evidence_level: L5
indication_count: 5
last_modified_at: 2026-11-24
description: "Carfilzomib: predicted new indication Melanoma (evidence level L5). Approved use: Plasma cell myeloma"
monitor_inn: "Carfilzomib"
predicted_indications: ["CMM7", "pediatric leptomeningeal melanoma", "epithelioid cell uveal melanoma", "vulvar melanoma (disease)", "melanoma"]
---

# Carfilzomib
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Carfilzomib: From Plasma Cell Myeloma to Melanoma
{: .text-alpha }

## One-Sentence Summary

Carfilzomib is an irreversible proteasome inhibitor, originally used to treat plasma cell myeloma (multiple myeloma).
The TxGNN model predicts it may be effective for **melanoma** and several melanoma subtypes.
However, **no clinical trials** are registered for this direction, and the only direct support is **one preclinical cell-line study**, so the evidence is still at the hypothesis stage.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Plasma cell myeloma |
| Predicted New Indication | Melanoma (the top-ranked prediction is "CMM7", a poorly defined entity; the best-supported prediction is melanoma) |
| TxGNN Prediction Score | 0.9937 for the top-ranked prediction (CMM7); 0.9903 for melanoma |
| Evidence Level | L5 for melanoma (preclinical only); L5 for the other predicted melanoma subtypes |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for carfilzomib: "Carfilzomib is a tetrapeptide epoxyketone proteasome inhibitor that irreversibly binds to the N-terminal threonine-containing active sites of the 20S proteasome, the proteolytic core particle within the 26S proteasome. Carfilzomib had antiproliferative and proapoptotic activities in vitro in solid and hematologic tumor cells." ([DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6), label version 2025-06-18; accessed 2026-11-19.) Based on known pharmacology, carfilzomib is an irreversible proteasome inhibitor. Its efficacy in plasma cell myeloma is established, and mechanistically it may be applicable to melanoma.

Blocking the proteasome causes misfolded and pro-apoptotic proteins to accumulate, which can push cancer cells toward programmed cell death. Myeloma cells are particularly dependent on this pathway, and melanoma cells may share part of this dependence. This link is plausible but unverified.

The only direct support is a 2021 laboratory study (PMID 33671902) in mouse B16-F1 melanoma cells. It reported that carfilzomib combined with bortezomib increased apoptosis. Results from mouse cell lines cannot be assumed to apply to human patients, and no human efficacy or safety data in melanoma were found.

Other predicted subtypes carry additional concerns:
- **Pediatric leptomeningeal melanoma**: carfilzomib has limited central nervous system penetration, and pediatric safety data are lacking.
- **Epithelioid cell uveal melanoma**: uveal melanoma is biologically distinct from cutaneous melanoma, so cell-line findings may not transfer.
- **Vulvar melanoma**: no mucosal melanoma-specific data are available.
- **CMM7**: the disease entity is not clearly defined in the supplied data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Literature for the melanoma prediction (all preclinical or computational; none are clinical studies):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33671902](https://pubmed.ncbi.nlm.nih.gov/33671902/) | 2021 | In vitro preclinical study | Biology | Carfilzomib combined with bortezomib enhanced apoptosis in B16-F1 melanoma cells, with activation of several caspases |
| [36134605](https://pubmed.ncbi.nlm.nih.gov/36134605/) | 2023 | Computational study | J Biomol Struct Dyn | Docking and simulation study of repurposing clinical drugs against kinase targets across ten cancer types, including melanoma |
| [31540997](https://pubmed.ncbi.nlm.nih.gov/31540997/) | 2019 | Preclinical mechanistic study (indirect) | Mol Cancer Res | ZFAND2A (AIRAP-like) gene regulates cell survival in human melanoma through cIAP2; indirect relevance |
| [27016342](https://pubmed.ncbi.nlm.nih.gov/27016342/) | 2016 | Preclinical mechanistic study (indirect) | Matrix Biol | Bortezomib and carfilzomib raised heparanase expression via NF-κB in tumour cells, which may promote aggressive tumour behaviour; indirect relevance |

No literature was found for the other predicted subtypes (CMM7, pediatric leptomeningeal melanoma, epithelioid cell uveal melanoma, vulvar melanoma).

<!-- review:begin in-lt-20261225-carfilzomib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Carfilzomib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03934684](https://clinicaltrials.gov/study/NCT03934684) | Study to Evaluate Safety Tolerability & Efficacy of Kyprolis (Carfilzomib) in Relapsed or Refractory Multiple Myeloma | Phase 4 | Completed | 101 | Yashoda Hospital · Apollo Hospital · M S Ramaiah Memorial Hospital and 14 more | 2019-09-16 – 2025-06-27 |
| [NCT05572515](https://clinicaltrials.gov/study/NCT05572515) | A Study Comparing Teclistamab Monotherapy Versus Pomalidomide, Bortezomib, Dexamethasone (PVd) or Carfilzomib, Dexamethasone (Kd) in Participants With… | Phase 3 | Active Not Recruiting | 614 | Fortis Memorial Research Institute · Bhagwan Mahaveer Cancer Hospital & Research Centre · Deenanath Mangeshkar Hospital and Research Centre | 2023-03-29 – 2031-08-31 |
| [NCT05552976](https://clinicaltrials.gov/study/NCT05552976) | A Study to Evaluate Mezigdomide in Combination With Carfilzomib and Dexamethasone (MeziKD) Versus Carfilzomib and Dexamethasone (Kd) in Participants W… | Phase 3 | Active Not Recruiting | 606 | Local Institution - 0167 · Local Institution - 0161 · Local Institution - 0168 and 8 more | 2023-01-10 – 2029-07-25 |
| [NCT06232707](https://clinicaltrials.gov/study/NCT06232707) | A Study to Evaluate Efficacy and Safety of Alnuctamab Compared to Standard of Care Regimens in Participants With Relapsed or Refractory Multiple Myelo… | Phase 3 | Withdrawn | 0 | Local Institution - 0370 · Local Institution - 0362 · Local Institution - 0403 and 2 more | 2024-05-03 – 2030-09-21 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-carfilzomib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 36183 | Carfilnat Injection | Vial of 1 Injection | Valid |
| 38691 | Carzomib 60mg Injection | Vial of 1 Injection | Valid |
| 116250 | Kyprolis 60mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, carfilzomib is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-carfilzomib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three registrations are valid single-agent injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-carfilzomib-1 -->

<!-- review:begin in-lf-20261225-carfilzomib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Carfilzomib the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 3 |
| Strength (first ingredient only, as recorded) | Carfilzomib (60mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-carfilzomib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (proteasome inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert; typically CBC, liver and renal function |
| Handling Protection | Follow institutional cytotoxic drug handling regulations |

## Safety Considerations

- **Drug Interactions**: 227 interactions were recorded in the DDInter database. Examples of those flagged **Major**:
  - Anabolic steroids: oxandrolone, oxymetholone, stanozolol
  - Deferiprone
  - Samarium (153Sm) lexidronam
  - Haemostatic and coagulation products: aminocaproic acid, recombinant antihemophilic factor, von Willebrand factor, avatrombopag, human C1-esterase inhibitor, recombinant factor VIIa, coagulation factor X, conestat alfa
- Examples flagged **Moderate**: metronidazole, tinidazole, naltrexone, rosuvastatin, simvastatin, palifermin, strontium chloride Sr-89.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction scores are high, but the evidence is limited to one mouse cell-line study and indirect or computational papers, with no clinical trials. The top-ranked prediction (CMM7) is not clearly defined, and the other subtypes have specific biological or pharmacological concerns. Melanoma overall is best treated as a research question rather than a candidate for development.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-registered products
- Mechanism of action data
- Clarification of what "CMM7" refers to
- Further preclinical work in human melanoma models, including single-agent carfilzomib and comparison with existing melanoma therapies
- Assessment of carfilzomib exposure in the target tissue (especially central nervous system and uveal sites)
- A review of drug interaction risks, particularly for the major interactions listed above, before any clinical study

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Kyprolis (carfilzomib) prescribing information, Onyx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ea66eb30-e665-4693-99a1-a9d3b4bbe2d6) |
| 2026-12-01 | "All three registrations are valid single-agent injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

