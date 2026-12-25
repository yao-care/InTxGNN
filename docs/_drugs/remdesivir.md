---
layout: default
title: Remdesivir
parent: Model Prediction Only (L5)
nav_order: 733
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Remdesivir: predicted new indication Multiple endocrine neoplasia (evidence level L5). Approved use: Not stated in the Indian licence records compiled for this report"
monitor_inn: "Remdesivir"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
---

# Remdesivir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Remdesivir: From an Unspecified Original Indication to Multiple Endocrine Neoplasia
{: .text-alpha }

## One-Sentence Summary

Remdesivir is a nucleotide analog antiviral that inhibits viral RNA polymerase and is marketed in India as an injectable product. The TxGNN model predicts it may be effective for **multiple endocrine neoplasia**, but there are **0 clinical trials** and **0 publications** supporting this prediction, so it rests on model output alone and the evidence is weak.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the Indian licence records compiled for this report |
| Predicted New Indication | Multiple endocrine neoplasia |
| TxGNN Prediction Score | 0.9950 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for remdesivir: "Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type." ([DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca), label version 2026-07-29; accessed 2026-11-19.) From general knowledge, remdesivir is a nucleotide analog prodrug that inhibits viral RNA-dependent RNA polymerase, and its established use is against RNA viruses such as SARS-CoV-2.

Multiple endocrine neoplasia is a hereditary tumour syndrome (for example, MEN1 or RET mutations). Remdesivir has no known target in its pathophysiology, so no plausible mechanistic link can be identified. The high TxGNN score appears to be a TxGNN model (deep learning) artefact rather than a pharmacological signal. No supporting trials or literature were found.

Other predictions were also reviewed. The most biologically plausible, **HIV infection** (score 0.9932, L4), has only a theoretical rationale. Remdesivir is not an established antiretroviral, and the retrieved literature concerns COVID-19, not HIV. The remaining predictions (simian immunodeficiency virus infection, feline AIDS, homozygous familial hypercholesterolaemia, Prinzmetal angina, leprosy, antithrombin deficiency type 2, a rare neurodevelopmental disorder, and cytomegalovirus infection) also lack a convincing mechanism or direct evidence.

## Clinical Trial Evidence

Currently no related clinical trials are registered for multiple endocrine neoplasia.

For reference, one trial was retrieved for the second-ranked prediction (HIV infection). It is only weakly relevant:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04385719](https://clinicaltrials.gov/study/NCT04385719) | Phase 2 | Completed | 24 | Pharmacokinetic study in healthy Ugandan volunteers of how tenofovir/lamivudine or atazanavir/ritonavir affect remdesivir blood levels. It does not assess efficacy in HIV. |

## Literature Evidence

Currently no related literature is available for multiple endocrine neoplasia.

For the HIV-infection prediction, the retrieved publications are almost all about COVID-19 and are not direct evidence for HIV. The most notable are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33264556](https://pubmed.ncbi.nlm.nih.gov/33264556/) | 2021 | RCT | N Engl J Med | Interim WHO Solidarity trial of repurposed antivirals, including remdesivir, in hospitalised COVID-19 |
| [38675889](https://pubmed.ncbi.nlm.nih.gov/38675889/) | 2024 | RCT | Viruses | No remdesivir resistance observed in the Phase 3 SIMPLE trials in severe and moderate COVID-19 |
| [34696838](https://pubmed.ncbi.nlm.nih.gov/34696838/) | 2021 | Review | The Enzymes | Mechanisms of nucleotide analogs inhibiting viral RNA replication, comparing SARS-CoV-2 RdRp with HIV reverse transcriptase |
| [36347057](https://pubmed.ncbi.nlm.nih.gov/36347057/) | 2022 | Review | Topics in Antiviral Medicine | CROI 2022 update on antiviral advances for HIV, COVID-19 and viral hepatitis |

<!-- review:begin in-lt-20261225-remdesivir-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Remdesivir is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Apollo Main Hospital · Apollo First Med Hospital · Apollo Vanagaram Hospital and 1 more | 2016-04-11 – 2029-02 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-remdesivir-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35394 | Cipremi Injection | Vial of 1 Injection | Valid |
| 60746 | Desrem Injection | Vial of 1 Injection | Valid |
| 185844 | Remdac Injection | Vial of 1 Injection | Valid |
| 187652 | Remwin 100mg Injection | Vial of 1 Injection | Valid |
| 189883 | Remdiz 100mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, remdesivir is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-remdesivir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient products, and all are injectables." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-remdesivir-1 -->

<!-- review:begin in-lf-20261225-remdesivir-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Remdesivir the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 5 |
| Strength (first ingredient only, as recorded) | Remdesivir (100mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-remdesivir-1 -->

## Safety Considerations

**Drug Interactions**: The interaction screening returned 100 interactions in total. The 20 retrieved are all rated Moderate, including:
- Antibiotics: doxycycline, minocycline, tetracycline, clarithromycin, levofloxacin, vancomycin, kanamycin, neomycin
- Antifungals: amphotericin B (including the lipid complex)
- Antidiabetics: acarbose, pioglitazone
- Aminosalicylates: mesalazine, balsalazide, olsalazine
- Others: bupropion, naltrexone, chenodeoxycholic acid, oxandrolone, oxymetholone

For other warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The multiple endocrine neoplasia prediction has no clinical trial or literature support (L5) and no plausible mechanistic link to a viral polymerase inhibitor. The high TxGNN score alone does not justify further investment.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator or manufacturers
- Mechanism of action data from DrugBank
- Original approved indication text for the Indian licences
- Preclinical or mechanistic evidence linking remdesivir to MEN-related pathways, if this indication is to be pursued
- Alternatively, redirect evaluation to a more plausible antiviral indication, such as HIV infection, with direct efficacy data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-01 | "All five registrations are valid single-ingredient products, and all are injectables." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

