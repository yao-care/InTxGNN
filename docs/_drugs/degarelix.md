---
layout: default
title: Degarelix
parent: Model Prediction Only (L5)
nav_order: 240
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Degarelix: predicted new indication hypertrichosis (disease) (evidence level L5). Approved use: Not stated in the India license data"
monitor_inn: "Degarelix"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "malformation syndrome with odontal and/or periodontal component", "isolated genetic hair shaft abnormality", "allergic urticaria", "cold urticaria", "familial male-limited precocious puberty", "centra precocious puberty 1", "familial isolated trichomegaly"]
---

# Degarelix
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

## Degarelix: From Prostate Cancer to hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Degarelix is a GnRH receptor antagonist marketed in India as an injectable. The data compiled for this report do not list an approved indication text for it. The TxGNN model predicts it may be effective for **hypertrichosis**, but there are **0 clinical trials** and **0 publications** supporting this prediction, so it is a model-only signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India license data (see note below) |
| Predicted New Indication | Hypertrichosis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (13 of 13) – CDSCO approval status is not included in this data |
| Number of Listed Products | 13 (valid: 13) |
| Recommended Decision | Hold |

Note: the license records contain no approved-indication text. Degarelix is generally known as a GnRH antagonist used in androgen-deprivation therapy for advanced prostate cancer, but this is background knowledge and is not confirmed by the data compiled for this report.

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for degarelix: "Degarelix is a GnRH receptor antagonist. It binds reversibly to the pituitary GnRH receptors, thereby reducing the release of gonadotropins and consequently testosterone." ([DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b), label version 2024-01-30; accessed 2026-11-19.) Based on known pharmacology, degarelix is a GnRH receptor antagonist. It suppresses LH and FSH and thereby lowers gonadal androgen production.

The link to hypertrichosis is weak. Hypertrichosis is generally non-androgen-dependent hair overgrowth, so suppressing androgens has no clear mechanistic rationale. The very high TxGNN score (0.9999) comes from the TxGNN model (deep learning) and is not backed by any clinical or literature evidence. It may reflect similarities the model learned between related diseases, not biological evidence.

The other top predictions share this problem. Most are hair, congenital malformation or urticaria conditions with no plausible GnRH link. Two reproductive endocrine candidates are more biologically adjacent:
- **Central precocious puberty** (score 0.9967): GnRH-dependent, so antagonism is mechanistically plausible. However, GnRH agonists are already the standard of care, degarelix is unstudied in children, and there is no evidence in the data.
- **Familial male-limited precocious puberty** (score 0.9984): caused by activating LHCGR mutations that act independent of GnRH, so efficacy is doubtful.

These two are flagged as research questions rather than holds.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-degarelix-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Degarelix is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02726009](https://clinicaltrials.gov/study/NCT02726009) | A Trial to Evaluate Safety of Firmagon® (Degarelix) in Indian Patients Diagnosed With Advanced Hormone-dependent Prostate Cancer | Phase 4 | Completed | 230 | S. P Medical College and AG of Hospitals · Krishna Institute of Medical Sciences · Bodyline Hospitals and 16 more | 2016-05 – 2020-05-15 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-degarelix-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. No approved-indication text is recorded for any of them.

<!-- review:begin in-lic-20261201s-degarelix-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Thirteen valid single-ingredient registrations exist." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-degarelix-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 60011 | Degapride 80mg Injection | Vial of 1 Injection | Valid |
| 60257 | Deghor 80 Injection | Vial of 1 Injection | Valid |
| 61482 | Deghor 120 Injection | Vial of 1 Injection | Valid |
| 61501 | Degapride 120mg Injection | Vial of 1 Injection | Valid |
| 62425 | Degalix 80 Injection | Vial of 1 Injection | Valid |
| 63578 | Degrinta 120mg Injection | Vial of 1 Injection | Valid |
| 64238 | Degrinta 80mg Injection | Vial of 1 Injection | Valid |
| 64296 | Degarel 80mg Injection | Vial of 1 Injection | Valid |
| 64690 | Degalix 120 Injection | Vial of 1 Injection | Valid |
| 64981 | Degalyn 120 Injection | Vial of 2 injections | Valid |
| 66283 | Degalyn 80 Injection | Vial of 1 Injection | Valid |
| 84652 | Firmagon 80mg Injection | Vial of 1 Injection | Valid |
| 85113 | Firmagon 120mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-degarelix-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Degarelix the data hold 13 product entries; entries not marked as discontinued: 13; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 12 |
| Pack and dosage form | vial of 2 injections | 1 |
| Strength (first ingredient only, as recorded) | Degarelix (80mg) | 7 |
| Strength (first ingredient only, as recorded) | Degarelix (120mg) | 6 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 13 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-degarelix-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Hormonal therapy (GnRH antagonist), not a conventional cytotoxic |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Contraindications (not label text)**: long QT syndrome, familial long QT syndrome, torsades de pointes, liver disease, gallbladder disease, potassium deficiency disease.
- **Drug Interactions**: 217 interactions were found in total. The 20 retrieved include:
  - **Major**: cisapride and dolasetron, both relevant to QT prolongation.
  - **Moderate**: clarithromycin, levofloxacin, ondansetron, granisetron, palonosetron, famotidine, loperamide, and several laxatives and bowel-preparation agents (bisacodyl, picosulfuric acid, polyethylene glycol with electrolytes, lactulose, lactitol, magnesium citrate, magnesium hydroxide, castor oil, glycerin, mineral oil).
  - **Minor**: metronidazole.
- **Hypersensitivity**: injection-site reactions and rare hypersensitivity are known with degarelix. This argues for caution in allergic conditions such as urticaria.

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All ten predictions are supported only by the TxGNN model (deep learning) score, with no clinical trials or literature. Most have no plausible mechanistic link to GnRH antagonism. Central precocious puberty is the only biologically plausible candidate, and it already has an established GnRH agonist standard of care.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma source (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Approved indication text for the India registrations, to confirm the original indication
- For central precocious puberty, a focused literature and trial search, plus an assessment of pediatric safety and of advantages over GnRH agonists
- A QT-risk review, given the knowledge-graph contraindication signals and the major QT-related interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b) |
| 2026-12-01 | "Thirteen valid single-ingredient registrations exist." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 13 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

