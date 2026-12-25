---
layout: default
title: Rifaximin
parent: Model Prediction Only (L5)
nav_order: 740
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Rifaximin"
predicted_indications: ["oral candidiasis", "commissural lip fistula", "osteoradionecrosis of the mandible", "oral leukoedema", "burning mouth syndrome", "candidiasis"]
description: "Rifaximin: predicted new indication Oral candidiasis (evidence level L5). In India: at least 20 listed products"
---

# Rifaximin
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

## Rifaximin: Oral candidiasis
{: .text-alpha }

## One-Sentence Summary

Rifaximin is a non-absorbed oral antibiotic, originally used for hepatic encephalopathy and hepatic coma.
The TxGNN model predicts it may be effective for **oral candidiasis**, but the only supporting item is **1 publication**, and it points toward a possible harm signal rather than a benefit. There are **no registered clinical trials**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Oral candidiasis |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for rifaximin: "Rifaximin is an antibacterial drug. […] Rifaximin is a semi-synthetic derivative of rifampin and acts by binding to the beta-subunit of bacterial DNA-dependent RNA polymerase blocking one of the steps in transcription. This results in inhibition of bacterial protein synthesis and consequently inhibits the growth of bacteria." ([DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b), label version 2025-08-27; accessed 2026-11-19.) Based on known information, rifaximin is a non-absorbed oral antibacterial that acts mainly in the gut and alters gut microbiota. Its efficacy in hepatic encephalopathy is the basis of its original use, but its link to oral candidiasis is hard to justify mechanistically.

The one linked publication (2021) reports that rifaximin use **favoured micafungin-resistant Candida infections** in patients receiving allogeneic hematopoietic cell transplants. This suggests that altering gut microbiota may promote fungal overgrowth, which is opposite to the predicted therapeutic direction. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence of a treatment effect.

The other top-ranked predictions (commissural lip fistula, osteoradionecrosis of the mandible, burning mouth syndrome, oral leukoedema) have no trials or literature and no plausible mechanism. Candidiasis (rank 6, score 0.9915) has two observational publications, both indicating increased infection risk rather than benefit.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [34180023](https://pubmed.ncbi.nlm.nih.gov/34180023/) | 2021 | Cohort | Annals of Hematology | In allogeneic stem cell transplant recipients given rifaximin prophylaxis, use of rifaximin favoured micafungin-resistant Candida infections. This is a harm signal, not a benefit. |

<!-- review:begin in-lt-20261225-rifaximin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Rifaximin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06538077](https://clinicaltrials.gov/study/NCT06538077) | BCAA vs. Rifaximin in Patients With Cirrhosis for Secondary Prophylaxis of HE | Phase 4 | Recruiting | 336 | PGIMER | 2025-02-01 – 2027-08 |
| [NCT05297448](https://clinicaltrials.gov/study/NCT05297448) | Evaluation of Rifaximin SSD for Delaying Encephalopathy Decompensation in Patients With Cirrhosis | Phase 3 | Completed | 517 | Bausch Site 352 · Bausch Site 350 · Bausch Site 356 and 3 more | 2022-08-03 – 2026-02-24 |
| [NCT06058572](https://clinicaltrials.gov/study/NCT06058572) | Effect of Rifaximin on Gut Bacterial Flora Post Stem Cell Transplant in Patients With Acute Leukemia | Phase 2 | Recruiting | 166 | Actrec Tmc | 2024-08-02 – 2027-08-02 |
| [NCT04302402](https://clinicaltrials.gov/study/NCT04302402) | Multi-dimensional Clinical and Pathophysiological Profiles of Patients With Functional Dyspepsia and Effect of Gut Microbiota Manipulation Using Rifax… | Phase 2 | Unknown | 132 | Department of Critical Care Medicine, SGPGIMS · Sanjay Gandhi Postgraduate Institute of Medical Sciences (SGPGIMS) | 2020-03 – 2023-03 |
| [NCT06199843](https://clinicaltrials.gov/study/NCT06199843) | Efficacy of Rifaximin vs Norfloxacin for Secondary Prophylaxis of SBP (NORRIF Trial) | N/A | Unknown | 280 | Dr Jaya Benjamin | 2024-01-05 – 2024-12-31 |
| [NCT01218568](https://clinicaltrials.gov/study/NCT01218568) | Rifaximin Plus Lactulose Versus Lactulose Alone for the Treatment of Hepatic Encephalopathy: a Double Blind Randomized Trial | N/A | Completed | 120 | Institute of Liver & Biliary Sciences (ILBS) | 2010-10 – 2012-10 |
| [NCT04910815](https://clinicaltrials.gov/study/NCT04910815) | Feasibility of a New Diagnostic Device to Assess Small Intestinal Dysbiosis in Routine Clinical Setting. | N/A | Completed | 110 | Sanjay Gandhi Postgraduate Institute of Medical Sciences | 2021-07-14 – 2025-08-01 |
| [NCT06743464](https://clinicaltrials.gov/study/NCT06743464) | Effect of Perioperative Oral Rifaximin on Early Graft Dysfunction in Adult Living Donor Liver Transplant | N/A | Unknown | 100 | Insitute of Liver and Biliary Sciences | 2024-12-01 – 2025-12-31 |
| [NCT06808009](https://clinicaltrials.gov/study/NCT06808009) | Goal Directed Ammonia Lowering Therapy in Hyperammonemic ACLF Patients With no Overt HE to Reduce Major Adverse Liver Related Outcomes (GOAL Trial) | N/A | Not Yet Recruiting | 90 | Institute of Liver & Biliary Sciences (ILBS) | 2025-02-05 – 2026-02-28 |
| [NCT01676597](https://clinicaltrials.gov/study/NCT01676597) | Efficacy of Pentoxifylline and Rifaximin Combination in Pentoxifylline Refractory Clinical and Subclinical Hepatopulmonary Syndrome | N/A | Unknown | 80 | Institute of Liver and Biliary Sciences | 2012-09 – 2014-09 |
| [NCT02321371](https://clinicaltrials.gov/study/NCT02321371) | Effect of Goal Directed Ammonia Lowering Therapy in Acute on Chronic Liver Failure Patients With Hepatic Encephalopathy. | N/A | Completed | 73 | Institute of Liver & Biliary Sciences | 2014-10-19 – 2016-01-31 |
| [NCT02265484](https://clinicaltrials.gov/study/NCT02265484) | To Study the Efficacy of Bromocriptine in Patients With Hepatic/Cirrhosis Related Parkinsonism | N/A | Completed | 50 | Institute of Liver & Biliary Sciences | 2013-11 – 2015-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-rifaximin-1 -->

## India Market Information

All are oral tablets. The data compiled for this report contains no approved indication text for any of them.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 87988 | Freximin M 200mg/400mg Tablet | Strip of 10 tablets | Valid |
| 151880 | Nordys 550mg Tablet | Strip of 10 tablets | Valid |
| 184191 | Rcifax 400 Tablet | Strip of 10 tablets | Valid |
| 184595 | Rifakem 550 Tablet | Strip of 10 tablets | Valid |
| 185439 | Rifarex 400mg Tablet | Strip of 10 tablets | Valid |
| 185961 | Rifaset 550 Tablet | Strip of 10 tablets | Valid |
| 185993 | Rifabiz 200 Tablet | Strip of 10 tablets | Valid |
| 186286 | Rifagi 400mg Tablet | Strip of 10 tablets | Valid |
| 187844 | Rifafrnd 400mg Tablet | Strip of 10 tablets | Valid |
| 188092 | Rexinim 400 Tablet | Strip of 10 tablets | Valid |
| 188373 | Riface 400mg Tablet | Strip of 10 tablets | Valid |
| 188905 | Rifafix 550mg Tablet | Strip of 10 tablets | Valid |
| 190172 | Rifagod 400mg Tablet | Strip of 10 tablets | Valid |
| 190688 | Rifatouch 200mg Tablet | Strip of 10 tablets | Valid |
| 191055 | Rifintra 400mg Tablet | Strip of 10 tablets | Valid |
| 191975 | Rifasat 200mg Tablet | Strip of 10 tablets | Valid |
| 192547 | Rifanid 400mg Tablet | Strip of 10 tablets | Valid |
| 192686 | Rifawar 400mg Tablet | Strip of 10 tablets | Valid |
| 193587 | Rifinim 200mg Tablet | Strip of 10 tablets | Valid |
| 197363 | Rifaxent 200mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-rifaximin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Rifaximin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Rifaximin (400mg) | 10 |
| Strength (first ingredient only, as recorded) | Rifaximin (200mg) | 6 |
| Strength (first ingredient only, as recorded) | Rifaximin (550mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-rifaximin-1 -->

## Safety Considerations

- **Knowledge-graph contraindications** (from drug-disease graph edges, not label text): *Clostridium difficile* colitis; perinatal necrotizing enterocolitis.
- **Drug Interactions**: 69 interactions were identified. Examples include:
  - **Major**: live cholera vaccine (*Vibrio cholerae* CVD 103-HgR strain).
  - **Moderate**: warfarin, cyclosporine, tolvaptan, daclatasvir, ledipasvir, and several oncology agents (alpelisib, apalutamide, brigatinib, cabozantinib, capmatinib, darolutamide, encorafenib, enasidenib).
- **Fungal infection signal**: Observational literature links rifaximin use to Candida infections, including micafungin-resistant strains, in transplant recipients. This should be treated as a safety concern.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score, but the only supporting literature suggests rifaximin may promote Candida infection rather than treat it. There are no clinical trials, and a non-absorbed gut antibiotic has no clear mechanism against oral candidiasis. Evidence is insufficient to proceed.

**To proceed, the following is needed:**
- Mechanism of action data to assess any plausible link to oral candidiasis
- Package insert warnings and contraindications for the India products (currently missing and blocking safety screening)
- Approved indication text for the India registrations
- Prospective or controlled studies showing a therapeutic benefit, not just a risk association
- Consideration of reframing the hypothesis as a safety question (fungal overgrowth risk with rifaximin use)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xifaxan (rifaximin) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7afafa63-3236-4212-9589-045db6b01c0b) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

