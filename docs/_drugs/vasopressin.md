---
layout: default
title: Vasopressin
parent: Model Prediction Only (L5)
nav_order: 884
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Vasopressin: predicted new indication Congenital prothrombin deficiency (evidence level L5). Approved use: Not stated in the available India license data"
monitor_inn: "Vasopressin"
predicted_indications: ["congenital prothrombin deficiency", "drug-induced osteoporosis"]
---

# Vasopressin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Vasopressin: From Vasopressor Use to Congenital Prothrombin Deficiency
{: .text-alpha }

## One-Sentence Summary

Vasopressin is a peptide hormone marketed in India as an injectable. The data compiled for this report do not list an approved indication for it.
The TxGNN model predicts it may be effective for **congenital prothrombin deficiency**, but there are **no registered clinical trials** and only **3 indirect publications** (a review and two case reports), none specific to this condition.
This is a model-only prediction with weak supporting evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available India license data |
| Predicted New Indication | Congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L5 (indirect mechanistic and case-level literature only; no trials) |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for vasopressin: "Vasopressin causes vasoconstriction by binding to V 1 receptors on vascular smooth muscle coupled to the Gq/11-phospholipase C-phosphatidyl-inositol-triphosphate pathway, resulting in the release of intracellular calcium. In addition, vasopressin stimulates antidiuresis via stimulation of V 2 receptors which are coupled to adenyl cyclase." ([DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8), label version 2026-04-21; accessed 2026-11-19.) Vasopressin and its analogue desmopressin (DDAVP) are known to raise plasma factor VIII and von Willebrand factor by V2 receptor-mediated release from endothelial stores. This makes the drug relevant to factor VIII and combined factor V/VIII deficiencies.

Prothrombin (factor II) is not known to be released through this pathway. The high TxGNN score is therefore most likely driven by network proximity to other coagulation disorders rather than a direct mechanism. The link to prothrombin deficiency should be regarded as weak and speculative.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21115138](https://pubmed.ncbi.nlm.nih.gov/21115138/) | 2011 | Review | Autoimmunity Reviews | Acquired hemophilia A: diagnosis, causes, clinical spectrum and treatment options; not specific to prothrombin deficiency |
| [2607619](https://pubmed.ncbi.nlm.nih.gov/2607619/) | 1989 | Case report | Rinsho Ketsueki | DDAVP given in a patient with congenital combined factor V and factor VIII deficiency |
| [1942544](https://pubmed.ncbi.nlm.nih.gov/1942544/) | 1991 | Case report | Rinsho Ketsueki | Cesarean section managed with factor VIII concentrate in a pregnant woman with combined factor V and VIII deficiency |

All three publications are indirect. None studies vasopressin in prothrombin deficiency.

---

<!-- review:begin in-lt-20261225-vasopressin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Vasopressin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05315557](https://clinicaltrials.gov/study/NCT05315557) | Efficacy and Safety of Vasopressin Versus Terlipressin as a Second Vasopressor in Critically Ill Cirrhotics With Septic Shock- the VITEL-C Trial | N/A | Unknown | 100 | Institute of Liver & Biliary Sciences | 2022-04-05 – 2023-03-31 |
| [NCT04190004](https://clinicaltrials.gov/study/NCT04190004) | Effect of Intranasal Vasopressin on Cooperative Behavior in Schizophrenia | N/A | Completed | 30 | National Institute of Mental Health and Neurosciecnes | 2018-01-01 – 2018-11-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-vasopressin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 13073 | Argipress 20units Injection | Ampoule of 5 injections | Valid |
| 35572 | Cpressin P 20IU Injection | Vial of 1 ml Injection | Valid |
| 49205 | Cevas 40IU Injection | Vial of 1 ml Injection | Valid |
| 175541 | Petresin 20IU Injection | Ampoule of 1 ml Injection | Valid |
| 181438 | Press UP 20IU Injection | Vial of 1 ml Injection | Valid |
| 234045 | Vasopar 20IU Injection | Vial of 1 ml Injection | Valid |
| 235028 | Vascel 20IU Injection | Vial of 1 ml Injection | Valid |
| 236001 | Vasmed Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, vasopressin is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-vasopressin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight valid single-ingredient registrations exist in total." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-vasopressin-1 -->

---

<!-- review:begin in-lf-20261225-vasopressin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Vasopressin the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 6 |
| Pack and dosage form | ampoule of 1 ml Injection | 1 |
| Pack and dosage form | ampoule of 5 injections | 1 |
| Strength (first ingredient only, as recorded) | Vasopressin (20IU) | 6 |
| Strength (first ingredient only, as recorded) | Vasopressin (40IU) | 1 |
| Strength (first ingredient only, as recorded) | Vasopressin (20units) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-vasopressin-1 -->

## Safety Considerations

**Drug Interactions:** The interaction screen identified 121 potential interactions. Examples from the screened list:
- **Major:** dolasetron, cisapride, papaverine, macimorelin
- **Moderate:** famotidine, epinephrine, loperamide, chlorpropamide, clarithromycin, levofloxacin, ondansetron, granisetron, palonosetron, promethazine, cilostazol, heparin
- **Minor:** metronidazole

Package insert warnings and contraindications were not available. Please refer to the package insert for further safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score alone. No clinical trials exist, the literature is indirect, and the known mechanism (factor VIII and von Willebrand factor release) does not extend to prothrombin. Package insert safety data are also missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the marketed Indian products
- Approved indication text for the Indian licenses
- Detailed mechanism of action data
- Direct evidence, such as preclinical or clinical studies, of vasopressin in prothrombin (factor II) deficiency
- Comparison with established treatments such as prothrombin complex concentrates

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vasostrict (vasopressin) prescribing information, Par Health USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1147beb-743e-4c62-8927-91192447f8b8) |
| 2026-12-01 | "Eight valid single-ingredient registrations exist in total." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

