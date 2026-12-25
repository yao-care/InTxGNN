---
layout: default
title: Posaconazole
parent: Model Prediction Only (L5)
nav_order: 687
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Posaconazole: predicted new indication Pneumocystosis (evidence level L5). Approved use: Fungal infections (chromomycosis, coccidioidomycosis, aspergillosis…"
monitor_inn: "Posaconazole"
predicted_indications: ["pneumocystosis"]
---

# Posaconazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Posaconazole: From Invasive Fungal Infections to Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Posaconazole is a triazole antifungal originally used for invasive and superficial fungal infections such as aspergillosis, candidiasis, and histoplasmosis.
The TxGNN model predicts it may be effective for **pneumocystosis** (Pneumocystis pneumonia), but the evidence is very weak: **1 clinical trial** was found (it tested a different drug, rezafungin) and the **5 publications** retrieved are general reviews, guidelines, or retrospective studies, not direct evidence for posaconazole.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Fungal infections (chromomycosis, coccidioidomycosis, aspergillosis, sporotrichosis, histoplasmosis, fusariosis, mycetoma, candidiasis, oral candidiasis, etc.). The Indian licence records contain no approved indication text. |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (18 of 18) – CDSCO approval status is not included in this data |
| Number of Listed Products | 18 (valid: 18) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for posaconazole: "Posaconazole is an azole antifungal agent. […] Posaconazole blocks the synthesis of ergosterol, a key component of the fungal cell membrane, through the inhibition of cytochrome P-450 dependent enzyme lanosterol 14α-demethylase responsible for the conversion of lanosterol to ergosterol in the fungal cell membrane. This results in an accumulation of methylated sterol precursors and a depletion of ergosterol within the cell membrane thus weakening the structure and function of the fungal cell membrane." ([DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84), label version 2026-02-13; accessed 2026-11-19.) Based on known pharmacology, posaconazole is a triazole antifungal that inhibits fungal lanosterol 14-alpha-demethylase (CYP51), which blocks ergosterol synthesis. Its efficacy against moulds and yeasts such as Aspergillus and Candida is well established.

The link to pneumocystosis is weak. *Pneumocystis jirovecii* has little or no ergosterol in its membrane and relies on cholesterol-type sterols scavenged from the host, so the azole target is largely absent. Posaconazole is not an established treatment for Pneumocystis pneumonia; first-line therapy remains trimethoprim-sulfamethoxazole.

The very high TxGNN score (0.9977) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should be read as a hypothesis-generating signal only.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT04368559](https://clinicaltrials.gov/study/NCT04368559) | Phase 3 | Completed | 602 | Rezafungin (an echinocandin) vs standard antimicrobial regimen for preventing invasive fungal disease in allogeneic blood and marrow transplant recipients. It does not test posaconazole, so it gives no direct evidence; it is useful only as disease-area context. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41232547](https://pubmed.ncbi.nlm.nih.gov/41232547/) | 2026 | Guideline/Review | The Lancet Infectious Diseases | British Society for Medical Mycology best-practice recommendations for diagnosing serious fungal diseases (diagnosis, not treatment) |
| [41362140](https://pubmed.ncbi.nlm.nih.gov/41362140/) | 2025 | Guideline | Zhonghua Jie He He Hu Xi Za Zhi | Chinese guidelines for diagnosis and management of invasive pulmonary fungal disease |
| [26901377](https://pubmed.ncbi.nlm.nih.gov/26901377/) | 2016 | Review | Swiss Medical Weekly | Overview of invasive candidiasis, aspergillosis, cryptococcosis, and Pneumocystis pneumonia; notes that mould-active posaconazole prophylaxis reduced invasive fungal disease in high-risk haemato-oncology patients |
| [21973267](https://pubmed.ncbi.nlm.nih.gov/21973267/) | 2011 | Review | Clinical Pharmacokinetics | Penetration of antifungal and other anti-infective agents into pulmonary epithelial lining fluid |
| [35596686](https://pubmed.ncbi.nlm.nih.gov/35596686/) | 2022 | Retrospective cohort | Transplant Infectious Disease | Infectious complications and antimicrobial management in acute graft-versus-host disease after liver transplantation |

None of these publications shows that posaconazole is effective for Pneumocystis pneumonia.

---

<!-- review:begin in-lt-20261225-posaconazole-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Posaconazole is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07825259](https://clinicaltrials.gov/study/NCT07825259) | A Study of Itraconazole and Posaconazole for Chronic Pulmonary Aspergillosis | Phase 3 | Not Yet Recruiting | 220 | Chest Clinic, PGIMER, Chandigarh | 2026-11-01 – 2029-12-31 |
| [NCT05468372](https://clinicaltrials.gov/study/NCT05468372) | Amphotericin Versus Posaconazole for Pulmonary Mucormycosis | Phase 2 | Completed | 82 | Postgraduate Institute of Medical Education and Research | 2022-07-01 – 2026-02-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-posaconazole-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Oral tablets, oral suspensions, and injections are available. The records contain no approved indication text.

<!-- review:begin in-lic-20261201s-posaconazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Posaconazole has 18 valid single-ingredient registrations in India, with no cancelled licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-posaconazole-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35714 | Candipoz-GR Tablet | Strip of 10 tablets | Valid |
| 142488 | Mycos-P Oral Suspension | Bottle of 105 ml Oral Suspension | Valid |
| 151535 | Noxafil Oral Suspension | Bottle of 105 ml Oral Suspension | Valid |
| 174086 | Picasa-GR Tablet | Strip of 10 tablets | Valid |
| 174772 | Posatral Tablet | Strip of 10 tablets | Valid |
| 175285 | Picasa 40mg Oral Suspension | Bottle of 105 ml Oral Suspension | Valid |
| 175459 | Posaforce 100mg Tablet | Strip of 10 tablets | Valid |
| 176277 | Picasa 300mg Injection | Vial of 16.7 ml Injection | Valid |
| 176313 | Posoxil GR 100mg Tablet | Bottle of 10 tablets | Valid |
| 176382 | Poscosafe Tablet | Strip of 10 tablets | Valid |
| 176503 | Posahit 100mg Tablet | Strip of 10 tablets | Valid |
| 176865 | Poshope Injection | Vial of 16.7 ml Injection | Valid |
| 177140 | Poscosafe Oral Suspension | Bottle of 105 ml Oral Suspension | Valid |
| 177512 | Posatral 300mg Injection | Vial of 16.7 ml Injection | Valid |
| 177939 | Poshope Oral Suspension | Bottle of 105 ml Oral Suspension | Valid |
| 178598 | Posanat 300mg Injection | Vial of 1 Injection | Valid |
| 180092 | Posahit 300mg Injection | Vial of 16.7 ml Injection | Valid |
| 180989 | Posalup Injection | Vial of 16.7 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-posaconazole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Posaconazole the data hold 18 product entries; entries not marked as discontinued: 18; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 6 |
| Pack and dosage form | vial of 16.7 ml Injection | 5 |
| Pack and dosage form | bottle of 105 ml Oral Suspension | 5 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | bottle of 10 tablets | 1 |
| Strength (first ingredient only, as recorded) | Posaconazole (100mg) | 7 |
| Strength (first ingredient only, as recorded) | Posaconazole (300mg) | 6 |
| Strength (first ingredient only, as recorded) | Posaconazole (40mg) | 4 |
| Strength (first ingredient only, as recorded) | Posaconazole (40mg/ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 18 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-posaconazole-1 -->

## Safety Considerations

- **Drug Interactions**: 269 interactions were identified in the data compiled for this report. Examples of **Major** interactions:
  - Loperamide
  - Triamcinolone
  - Budesonide

  Examples of **Moderate** interactions:
  - Acid-reducing agents: famotidine, ranitidine, cimetidine, omeprazole, rabeprazole
  - Corticosteroids: hydrocortisone, dexamethasone, betamethasone
  - Others: aprepitant, clarithromycin, saxagliptin

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for further safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score. The biological rationale is weak because Pneumocystis lacks the ergosterol target, no trial or publication directly tests posaconazole for pneumocystosis, and an effective first-line therapy (trimethoprim-sulfamethoxazole) already exists. The evidence level is L4 at best.

**To proceed, the following is needed:**
- Direct preclinical or clinical data on posaconazole against *Pneumocystis jirovecii*, including comparison with standard prophylaxis or treatment
- Package insert warnings and contraindications from Indian labelling, which are required before safety screening
- Verified mechanism of action data
- Approved indication text for the Indian registrations
- A drug-interaction management plan, given the many Major and Moderate interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data for the original record is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Noxafil (posaconazole) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b073b082-7b57-4423-8c06-4fd4263d6f84) |
| 2026-12-01 | "Posaconazole has 18 valid single-ingredient registrations in India, with no cancelled lice" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 18 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

