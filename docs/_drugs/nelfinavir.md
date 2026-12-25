---
layout: default
title: Nelfinavir
parent: Model Prediction Only (L5)
nav_order: 585
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
description: "Nelfinavir: predicted new indication Simian immunodeficiency virus infection (evidence level L5). Approved use: HIV infectious disease, AIDS"
monitor_inn: "Nelfinavir"
predicted_indications: ["simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
---

# Nelfinavir
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Nelfinavir: From HIV Infection to Simian Immunodeficiency Virus Infection
{: .text-alpha }

## One-Sentence Summary

Nelfinavir is an HIV-1 protease inhibitor originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **simian immunodeficiency virus (SIV) infection**,
but there are **no registered clinical trials** and only **3 publications** (all in vitro or indirect), so the evidence is preclinical at best.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease, AIDS |
| Predicted New Indication | Simian immunodeficiency virus infection |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Nelfinavir is an HIV-1 protease inhibitor. According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for nelfinavir: "Nelfinavir is an inhibitor of the HIV-1 protease. […] Nelfinavir is an inhibitor of the HIV-1 protease. Inhibition of the viral protease prevents cleavage of the gag and gag-pol polyprotein resulting in the production of immature, non-infectious virus." ([DailyMed: Viracept (nelfinavir mesylate) prescribing information, AGOURON](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e72c2bc6-9462-4a2e-8e1d-b97592376cbd), label version 2025-12-11; accessed 2026-11-19.) Based on known information, nelfinavir belongs to the protease inhibitor class and its efficacy in HIV infection is established.

SIV is a closely related lentivirus with a homologous protease, so a protease-inhibition rationale is plausible. The retrieved literature consists of in vitro susceptibility work on HIV-2, SIV and SHIV against anti-HIV-1 compounds. This is indirect, preclinical evidence only.

The high score mostly reflects similarity to the original HIV indication rather than a new therapeutic opportunity. SIV infection is a non-human primate model, not a human clinical indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro susceptibility study | Antiviral Therapy | Tested 16 approved anti-HIV drugs and one experimental drug against HIV-2, SIV and SHIV strains to guide treatment and post-exposure prophylaxis |
| [12234864](https://pubmed.ncbi.nlm.nih.gov/12234864/) | 2002 | In vitro study | Antimicrob Agents Chemother | Diketo integrase inhibitor L-708,906 inhibited HIV-1, HIV-2 and SIV (mac251) replication; combination with nelfinavir was subsynergistic. Not specific to nelfinavir |
| [12176326](https://pubmed.ncbi.nlm.nih.gov/12176326/) | 2002 | In vitro study | Current Biology | New class of HIV integrase inhibitors blocking viral replication in cell culture. Not specific to nelfinavir |

<!-- review:begin in-lt-20261225-nelfinavir-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Nelfinavir is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT03256916](https://clinicaltrials.gov/study/NCT03256916) | Radiosensitizing Effect of Nelfinavir in Locally Advanced Carcinoma of Cervix | Phase 3 | Completed | 348 | Tata Memorial Centre | 2018-01-16 – 2024-05-28 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-nelfinavir-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 155565 | Nel 250mg Tablet | Strip of 10 tablets | Valid |
| 156773 | Neivex 250mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-nelfinavir-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Nelfinavir the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 2 |
| Strength (first ingredient only, as recorded) | Nelfinavir (250mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-nelfinavir-1 -->

## Safety Considerations

- **Contraindications (from the TxGNN model (deep learning), not label text; these may reflect similarities the model learned between related diseases, not biological evidence)**: anxiety disorder, neurotic disorder, dysthymic disorder, liver disease, gallbladder disease, hyperglycemia, diabetes mellitus, diabetic ketoacidosis, hemophilia, diarrheal disease.
- **Drug Interactions**: 254 interactions were identified in total. Examples from the interactions reviewed:
  - **Major**: rabeprazole, omeprazole, loperamide, triamcinolone, budesonide
  - **Moderate**: acarbose, metformin, alogliptin, albiglutide, canagliflozin, chlorpropamide, hydrocortisone, dexamethasone, betamethasone, alosetron, aprepitant
  - **Minor**: famotidine, ranitidine

Please also refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is indirect in vitro work, with no clinical trials. SIV infection is an animal model rather than a human indication, so the high TxGNN score reflects similarity to HIV rather than a new opportunity. The other predictions are weaker still: feline AIDS is a veterinary indication with no evidence, a rare neurodevelopmental disorder has no clear mechanistic link, and obsolete familial combined hyperlipidemia points toward possible harm, since protease inhibitors are known to cause dyslipidemia.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator, to enable safety screening
- Detailed mechanism of action data (MOA)
- Identification of a human-relevant indication, for example by reviewing other predictions or established off-target effects of nelfinavir
- Direct nelfinavir susceptibility data in SIV or relevant models, if this direction is pursued

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Viracept (nelfinavir mesylate) prescribing information, AGOURON](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e72c2bc6-9462-4a2e-8e1d-b97592376cbd) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

