---
layout: default
title: Lithium Carbonate
parent: Model Prediction Only (L5)
nav_order: 495
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Lithium carbonate"
predicted_indications: ["pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia", "myosclerosis", "brachyolmia-amelogenesis imperfecta syndrome", "brachydactyly-syndactyly syndrome", "Behr syndrome", "WHIM syndrome", "combined immunodeficiency due to moesin deficiency"]
description: "Lithium Carbonate: predicted new indication Pseudoachondroplasia (evidence level L5). In India: at least 20 listed products"
---

# Lithium Carbonate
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

## Lithium Carbonate: Pseudoachondroplasia
{: .text-alpha }

## One-Sentence Summary

Lithium carbonate is a long-established mood stabiliser, originally used to treat bipolar disorder and related affective disorders.
The TxGNN model predicts it may be effective for **pseudoachondroplasia**, but there are **0 clinical trials** and **0 publications** supporting this specific prediction. It is a model-only signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pseudoachondroplasia |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of lithium carbonate as: Inositol-1(or 4)-monophosphatase 1 inhibitor; Glycogen synthase kinase-3 inhibitor ([ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826), CC BY-SA 3.0; accessed 2026-12-01.) Lithium is known to inhibit GSK-3beta and modulate Wnt signalling, which could plausibly influence cartilage and bone cell biology. This is general background knowledge, not something established by the compiled data.

Pseudoachondroplasia is a genetic skeletal dysplasia caused by COMP mutations, which lead to endoplasmic reticulum stress and retention of matrix proteins in chondrocytes. No direct link between lithium's action and this mechanism is established.

The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Several of the top-ranked predictions (pseudoachondroplasia, Hunter-Thompson acromesomelic dysplasia, brachyolmia and others) belong to the skeletal dysplasia cluster, which suggests a pattern learned by the model rather than a validated biological link.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for pseudoachondroplasia.

For reference, the only publication found among the top ten predictions is a general 2019 review of therapeutic advances in genetic skeletal disorders ([PMID 31888683](https://pubmed.ncbi.nlm.nih.gov/31888683/), Orphanet J Rare Dis). It was linked to a different predicted indication (brachyolmia-amelogenesis imperfecta syndrome) and is not direct evidence of lithium efficacy.

<!-- review:begin in-lt-20261225-lithium_carbonate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Lithium Carbonate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00261443](https://clinicaltrials.gov/study/NCT00261443) | A Study of Aripiprazole (Abilify) in Patients With Bipolar Mania | Phase 4 | Completed | 1270 | Local Institution | 2005-09 – 2009-10 |
| [NCT00931723](https://clinicaltrials.gov/study/NCT00931723) | Adult Bipolar Mania | Phase 4 | Completed | 356 | Research Site | 2009-06 – 2010-11 |
| [NCT04222816](https://clinicaltrials.gov/study/NCT04222816) | Effect of Regulated Add -on Sodium Chloride Intake on Stabilization of Serum Lithium Concentration in Bipolar Disorder | Phase 4 | Completed | 60 | Aiims Bhubaneswar | 2020-01-16 – 2022-01-07 |
| [NCT06929273](https://clinicaltrials.gov/study/NCT06929273) | A Study to Assess the Long-term Safety of KarXT for the Treatment of Manic Episodes in Bipolar-I Disorder (BALSAM-3) | Phase 3 | Recruiting | 450 | Local Institution - 0206 · GMERS Medical College and General Hospital · KLES Dr. Prabhakar Kore Hospital & M.R.C and 8 more | 2025-07-18 – 2028-06-13 |
| [NCT00868452](https://clinicaltrials.gov/study/NCT00868452) | Lurasidone - A 6-week Study of Patients With Bipolar I Depression (Add-on) | Phase 3 | Completed | 348 | SV Medical College · Vijayawada Institute of Mental Health and Neurosciences, Psychiatry · Samvedna Hospitals and 8 more | 2009-04 – 2012-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-lithium_carbonate-1 -->

## India Market Information

All are oral tablets, including immediate-release, SR, XR and CR forms. Approved indication text was not available in the licence records.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 20950 | A Lith 300mg Tablet | Strip of 10 tablets | Valid |
| 45205 | Cylith 300mg Tablet | Strip of 10 tablets | Valid |
| 49084 | Carbolith 400mg Tablet | Strip of 10 tablets | Valid |
| 53664 | Cthium 300mg Tablet | Strip of 10 tablets | Valid |
| 61148 | Deblith 400mg Tablet SR | Strip of 10 tablet sr | Valid |
| 77550 | Elcab 300mg Tablet | Strip of 10 tablets | Valid |
| 121118 | Licab XL Tablet | Strip of 10 Tablet pr | Valid |
| 122437 | Lithex 300mg Tablet | Strip of 10 tablets | Valid |
| 124852 | Lalithium 400mg Tablet XR | Strip of 10 tablet xr | Valid |
| 125438 | Lithotablet 400mg Tablet SR | Strip of 10 tablet sr | Valid |
| 125707 | Lithowel 450mg Tablet CR | Strip of 10 tablet cr | Valid |
| 126074 | LQ 400mg Tablet SR | Strip of 10 tablet sr | Valid |
| 126119 | Lc 400mg Tablet | Strip of 10 tablets | Valid |
| 126918 | Lc 300mg Tablet | Strip of 10 tablets | Valid |
| 127236 | Lithomed 300mg Tablet SR | Strip of 10 tablet sr | Valid |
| 129364 | Lithopik 300mg Tablet | Strip of 10 tablets | Valid |
| 136356 | Monolith 400mg Tablet SR | Strip of 10 tablet sr | Valid |
| 138211 | Manicarb 300mg Tablet SR | Strip of 10 tablet sr | Valid |
| 245817 | Yalithim 400mg Tablet XR | Strip of 10 tablet xr | Valid |
| 252373 | Zolith 250mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-lithium_carbonate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lithium Carbonate the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 10 |
| Pack and dosage form | strip of 10 tablet sr | 6 |
| Pack and dosage form | strip of 10 tablet xr | 2 |
| Pack and dosage form | strip of 10 tablet cr | 1 |
| Pack and dosage form | strip of 10 Tablet pr | 1 |
| Strength (first ingredient only, as recorded) | Lithium carbonate (300mg) | 9 |
| Strength (first ingredient only, as recorded) | Lithium carbonate (400mg) | 9 |
| Strength (first ingredient only, as recorded) | Lithium carbonate (450mg) | 1 |
| Strength (first ingredient only, as recorded) | Lithium carbonate (250mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lithium_carbonate-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (model-derived, not package-insert text): kidney disease, hypothyroidism (including myxedema and congenital hypothyroidism), diabetes insipidus (including central and neurohypophyseal forms), cognitive disorder, psoriasis and parapsoriasis, sudden cardiac arrest, heart conduction disease, and pyoureter.
- **Drug Interactions**: 252 interactions were recorded. Major-level examples include **bupropion** and **lorcaserin**. Moderate-level examples include metformin, pioglitazone, acarbose, alogliptin, canagliflozin, clarithromycin, metronidazole, morphine, famotidine, mesalazine, loperamide and potassium citrate. Minor-level examples include doxycycline, epinephrine and acetylsalicylic acid.
- **Additional caution**: Lithium is a known teratogen, a concern for any developmental or paediatric skeletal indication. This is general pharmacological knowledge, not drawn from the compiled data.

Please refer to the package insert for full warnings, as label-based warnings were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a computational score, with no clinical trials or literature for pseudoachondroplasia (evidence level L5). Lithium has no established mechanistic link to the COMP-related disease process. Its narrow therapeutic index, its kidney and thyroid risks, and its large interaction burden further argue against advancing without supporting data.

**To proceed, the following is needed:**
- Detailed mechanism of action data for lithium
- Preclinical evidence (for example, COMP-mutant chondrocyte or mouse models) showing that GSK-3beta/Wnt modulation has a benefit
- Package insert warnings and contraindications from the India market labels, to complete safety screening
- A risk-benefit assessment for a likely paediatric population, including teratogenicity, renal and thyroid monitoring, and serum level monitoring
- A formal literature search specific to lithium and skeletal dysplasias

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-12-01; earlier version kept in the record) | [ChEMBL CHEMBL1200826 (lithium carbonate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200826) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

