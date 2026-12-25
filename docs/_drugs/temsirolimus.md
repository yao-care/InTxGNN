---
layout: default
title: Temsirolimus
parent: Model Prediction Only (L5)
nav_order: 814
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Temsirolimus"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "vulva sarcoma"]
description: "Temsirolimus: predicted new indication Liposarcoma (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Temsirolimus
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

## Temsirolimus: Liposarcoma
{: .text-alpha }

## One-Sentence Summary

Temsirolimus is an mTOR inhibitor originally used to treat renal cell carcinoma and mantle cell lymphoma.
The TxGNN model predicts it may be effective for **liposarcoma**,
with **2 clinical trials** (both in sarcoma populations, not liposarcoma-specific) and **1 publication** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Liposarcoma |
| TxGNN Prediction Score | 0.9954 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold (research question; further evidence needed) |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for temsirolimus: "Temsirolimus is an inhibitor of mTOR (mammalian target of rapamycin). Temsirolimus binds to an intracellular protein (FKBP-12), and the protein-drug complex inhibits the activity of mTOR that controls cell division. Inhibition of mTOR activity resulted in a G1 growth arrest in treated tumor cells." ([DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736), label version 2020-03-30; accessed 2026-11-19.) Based on the pathway analysis, temsirolimus inhibits mTOR (through the FKBP12 complex), a node downstream of PI3K/AKT signalling. Its efficacy in renal cell carcinoma and mantle cell lymphoma is established, and mechanistically it may be applicable to liposarcoma.

Activation of the mTOR pathway and of IGF-1R/PI3K signalling has been implicated in sarcoma growth, including liposarcoma. Blocking IGF-1R together with mTOR (as with cixutumumab plus temsirolimus) targets the compensatory feedback activation of AKT. Combining temsirolimus with a liposarcoma-active cytotoxic such as liposomal doxorubicin is also plausible.

The high TxGNN score is consistent with this pathway rationale, but it remains a computational prediction. Two other predicted indications, ovarian myxoid liposarcoma (0.9947) and vulva sarcoma (0.9909), have no supporting trials or literature and are likely extrapolations from the same sarcoma-pathway signal.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00949325](https://clinicaltrials.gov/study/NCT00949325) | Phase 1/2 | Completed | 24 | Temsirolimus (Torisel) plus liposomal doxorubicin in recurrent advanced soft tissue and bone sarcomas; aims to identify a safe dose and assess effectiveness. Population is mixed, and liposarcoma-specific results are not confirmed. |
| [NCT01614795](https://clinicaltrials.gov/study/NCT01614795) | Phase 2 | Completed | 46 | Cixutumumab plus temsirolimus in pediatric patients with recurrent or refractory solid tumours including sarcoma. Limited direct relevance to adult liposarcoma; supports the mTOR/IGF-1R combination rationale only. |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20497911](https://pubmed.ncbi.nlm.nih.gov/20497911/) | 2010 | Review | Bulletin du cancer | Review of targeted treatments for rare connective tissue tumours and sarcomas, organised by molecular subgroup. The abstract excerpt available does not describe temsirolimus-specific findings. |

<!-- review:begin in-lt-20261225-temsirolimus-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Temsirolimus is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00631371](https://clinicaltrials.gov/study/NCT00631371) | Study Comparing Bevacizumab + Temsirolimus vs. Bevacizumab + Interferon-Alfa In Advanced Renal Cell Carcinoma Subjects | Phase 3 | Completed | 791 | Vedanta Institute of Medical Sciences · Healthcare Global Enterprises Limited · Lakeshore Hospital & Research Center Limited and 7 more | 2008-04 – 2015-04 |
| [NCT01369433](https://clinicaltrials.gov/study/NCT01369433) | A Rollover Protocol to Allow Continued Access to Tivozanib (AV 951) for Subjects Enrolled in Other Tivozanib Protocols | N/A | Terminated | 225 | AVEO Investigational Site | 2010-06 – 2015-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-temsirolimus-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 210129 | Sirotem Injection | Vial of 1 ml Injection | Valid |
| 222031 | Torisel Kit | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-temsirolimus-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Temsirolimus the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 2 |
| Strength (first ingredient only, as recorded) | Temsirolimus (25mg/ml) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-temsirolimus-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (mTOR inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions; follow institutional antineoplastic handling policy |

## Safety Considerations

- **Drug Interactions**: 540 interactions were identified in the interaction databases. Examples of those rated **Major**: amphotericin B (including the lipid complex), dexamethasone, and clarithromycin. Examples rated **Moderate** include hydrocortisone, other corticosteroids (triamcinolone, betamethasone, budesonide), aprepitant, cimetidine, mesalazine, balsalazide, and several antidiabetic drugs (acarbose, metformin, pioglitazone, alogliptin, albiglutide, canagliflozin, dapagliflozin, chlorpropamide).
- **Knowledge-graph contraindication signals** (from the TxGNN knowledge graph, not from label text, so they should be verified against the package insert):
  - Metabolic: hyperglycaemia, diabetes mellitus, diabetic ketoacidosis, hyperlipidaemia (including familial)
  - Organ function: kidney disease, liver disease, gallbladder disease, hyperbilirubinaemia (including Gilbert syndrome), interstitial lung disease
  - Cerebrovascular: stroke, cerebrovascular disorder, cerebral infarction
  - Central nervous system tumours: brain cancer and several astrocytoma, glioblastoma and oligodendroglial tumour types

Package insert warnings and contraindications were not available for this report; please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Temsirolimus has a plausible mTOR/PI3K pathway rationale for liposarcoma and a very high model score. However, the only supporting trials are a small mixed-sarcoma Phase 1/2 study and a paediatric Phase 2 study, with no liposarcoma-specific efficacy data and no confirmatory trials. The package insert safety review is also incomplete, so the case is best treated as a research question rather than a candidate for advancement.

**To proceed, the following is needed:**
- Liposarcoma-specific results (subgroup data) from NCT00949325 and related sarcoma studies
- Package insert warnings and contraindications from the India licence holders, to complete safety screening
- Detailed mechanism of action data
- A review of the knowledge-graph contraindication signals (metabolic, hepatic, pulmonary, cerebrovascular) against label text, and a drug-interaction management plan (especially with dexamethasone, clarithromycin, and amphotericin B)
- Preclinical or translational evidence of mTOR pathway dependence in liposarcoma subtypes

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: temsirolimus prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1c207bed-10e3-46f0-ad2c-69d5e5c97736) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

