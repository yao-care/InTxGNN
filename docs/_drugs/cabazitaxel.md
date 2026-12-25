---
layout: default
title: Cabazitaxel
parent: Model Prediction Only (L5)
nav_order: 127
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Cabazitaxel: predicted new indication Female breast carcinoma (evidence level L5). Approved use: Not stated in the available data"
monitor_inn: "Cabazitaxel"
predicted_indications: ["female breast carcinoma", "sickle cell-hemoglobin c disease syndrome", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin E disease syndrome", "HIV infectious disease", "hyperthyroidism", "neuroblastoma", "rheumatoid arthritis"]
---

# Cabazitaxel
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

## Cabazitaxel: From Cancer Treatment to Female Breast Carcinoma
{: .text-alpha }

## One-Sentence Summary

Cabazitaxel is a taxane-class cytotoxic injection marketed in India, and the data compiled for this report do not state its approved indication text.
The TxGNN model predicts it may be effective for **female breast carcinoma**, but **no clinical trials** are registered in the data and the supporting **literature (20 publications)** is mostly preclinical formulation work and reviews. The only clinical studies are the Phase II GENEVIEVE trial and a Phase I/II combination study.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available data (licence records contain no indication text) |
| Predicted New Indication | Female breast carcinoma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cabazitaxel: "Cabazitaxel is a microtubule inhibitor. Cabazitaxel binds to tubulin and promotes its assembly into microtubules while simultaneously inhibiting disassembly. This leads to the stabilization of microtubules, which results in the inhibition of mitotic and interphase cellular functions." ([DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa), label version 2025-10-07; accessed 2026-11-19.) Based on known pharmacology, cabazitaxel is a taxane that stabilises microtubules and causes mitotic arrest. The supporting literature describes it as a weaker substrate for the P-glycoprotein efflux pump than paclitaxel and docetaxel, so it may retain activity in taxane-resistant tumours.

Taxanes (paclitaxel, docetaxel) are already established in breast cancer treatment. A drug of the same class that is less affected by efflux-mediated resistance is a plausible candidate for breast cancer, especially after prior taxane exposure.

This link is mechanistic and class-based. The clinical evidence for cabazitaxel itself in breast cancer is limited to early-phase and one randomised Phase II study (see below), so the prediction should be treated as a research question rather than a confirmed new use.

## Clinical Trial Evidence

Currently no related clinical trials are registered in the compiled data.

The literature section below does describe two clinical studies identified through publications.

## Literature Evidence

Listed in priority order (clinical studies first, then reviews, then preclinical work).

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [28768217](https://pubmed.ncbi.nlm.nih.gov/28768217/) | 2017 | Randomised Phase II | Eur J Cancer | GENEVIEVE: neoadjuvant cabazitaxel vs weekly paclitaxel in HER2-negative (triple-negative or luminal B) operable breast cancer, with pathological complete response as the primary endpoint |
| [38663168](https://pubmed.ncbi.nlm.nih.gov/38663168/) | 2024 | Randomised Phase II (long-term follow-up) | ESMO Open | Long-term outcomes of GENEVIEVE; earlier pCR differences were reported and long-term effects were being assessed |
| [21339064](https://pubmed.ncbi.nlm.nih.gov/21339064/) | 2011 | Phase I/II | Eur J Cancer | Cabazitaxel plus capecitabine in metastatic breast cancer progressing after anthracycline and taxane; assessed maximum tolerated dose, safety, pharmacokinetics and activity |
| [25416788](https://pubmed.ncbi.nlm.nih.gov/25416788/) | 2015 | Review / resistance study | Mol Cancer Ther | Cabazitaxel was less cross-resistant than paclitaxel and docetaxel in multidrug-resistant models, including MCF-7 breast cancer variants |
| [21076710](https://pubmed.ncbi.nlm.nih.gov/21076710/) | 2010 | Review | Drugs Today | Cabazitaxel has a favourable pharmacokinetic and safety profile and reduced susceptibility to P-gp-mediated resistance; neutropenia and neuropathy are main toxicities |
| [33753567](https://pubmed.ncbi.nlm.nih.gov/33753567/) | 2021 | Preclinical | J Immunother Cancer | Cabazitaxel's effect on macrophages improves CD47-targeted immunotherapy in triple-negative breast cancer |
| [30529259](https://pubmed.ncbi.nlm.nih.gov/30529259/) | 2019 | Preclinical | J Control Release | Cabazitaxel-loaded nanoparticles gave complete remission in 6 of 8 tumours in a patient-derived breast cancer xenograft, better than free drug |
| [30521787](https://pubmed.ncbi.nlm.nih.gov/30521787/) | 2019 | Preclinical | Chem Phys Lipids | Cabazitaxel and thymoquinone co-loaded lipospheres as a synergistic combination for breast cancer |
| [33360926](https://pubmed.ncbi.nlm.nih.gov/33360926/) | 2021 | Preclinical | Colloids Surf B | Cabazitaxel-loaded nanostructured lipid carriers evaluated against breast cancer cell lines |
| [28504249](https://pubmed.ncbi.nlm.nih.gov/28504249/) | 2017 | Preclinical | Acta Pharmacol Sin | Cabazitaxel-loaded polymeric micelles for treating breast cancer metastasis |

<!-- review:begin in-lt-20261225-cabazitaxel-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Cabazitaxel is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02074137](https://clinicaltrials.gov/study/NCT02074137) | Evaluation of Safety of Cabazitaxel (Jevtana) in Patients With Metastatic Hormone Refractory Prostate Cancer | Phase 4 | Completed | 10 | Investigational Site Number 356005 · Investigational Site Number 356003 · Investigational Site Number 356002 | 2014-07 – 2016-03 |
| [NCT01254279](https://clinicaltrials.gov/study/NCT01254279) | Early Access to Cabazitaxel in Patients With Metastatic Hormone Refractory Prostate Cancer Previously Treated With a Docetaxel-containing Regimen | Phase 3 | Completed | 984 | Investigational Site Number 356004 · Investigational Site Number 356006 · Investigational Site Number 356001 and 2 more | 2010-12 – 2014-12 |
| [NCT00417079](https://clinicaltrials.gov/study/NCT00417079) | XRP6258 Plus Prednisone Compared to Mitoxantrone Plus Prednisone in Hormone Refractory Metastatic Prostate Cancer | Phase 3 | Completed | 755 | sanofi-aventis India | 2007-01 – 2009-09 |
| [NCT07611110](https://clinicaltrials.gov/study/NCT07611110) | AZD2265 Compared With Standard of Care in PSMA-positive Metastatic Castration-resistant Prostate Cancer (VECTRA-01) | Phase 3 | Recruiting | 670 | Research Site | 2026-05-04 – 2030-06-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-cabazitaxel-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 17021 | Arbaz 60mg Injection | Vial of 1.5 ml Injection | Valid |
| 42803 | Cabaxan Injection | Vial of 1.5 ml Injection | Valid |
| 44045 | Cazat Injection | Vial of 1.5 ml Injection | Valid |
| 48705 | Cabazirix 60mg Injection | Vial of 1 Injection | Valid |
| 52984 | Cabocyta 60mg Injection | Vial of 1.5 ml Injection | Valid |
| 114237 | Jevtana Injection | Vial of 1.5 ml Injection | Valid |
| 116548 | Kabanat Injection | Vial of 1.5 ml Injection | Valid |
| 181297 | Procabazi 60mg/ml Injection | Vial of 1.5 ml Injection | Valid |
| 250150 | Z-Texel Injection | Vial of 1.5 ml Powder for Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-cabazitaxel-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Nine valid single-ingredient registrations exist in total." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-cabazitaxel-1 -->

<!-- review:begin in-lf-20261225-cabazitaxel-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cabazitaxel the data hold 9 product entries; entries not marked as discontinued: 9; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1.5 ml Injection | 7 |
| Pack and dosage form | vial of 1.5 ml Powder for Injection | 1 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Strength (first ingredient only, as recorded) | Cabazitaxel (60mg/ml) | 5 |
| Strength (first ingredient only, as recorded) | Cabazitaxel (60mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 9 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cabazitaxel-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (taxane, microtubule inhibitor) |
| Myelosuppression Risk | High (neutropenia is a leading toxicity; the knowledge graph also links the drug to thrombocytopenia, leukopenia, anaemia and agranulocytosis as contraindicated conditions) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver function (bilirubin), renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Disease-level contraindication signals (from a knowledge graph, not label text)**: kidney disease, liver disease, gallbladder disease, hyperbilirubinaemia (including hereditary forms and Gilbert syndrome), thrombocytopenia, neutropenia, agranulocytosis, leukopenia, anaemia and macrocytic anaemia, and pyoureter.
- **Drug Interactions** (100 interactions recorded; examples shown):
  - **Major**: deferiprone, samarium (153Sm) lexidronam
  - **Moderate**: aprepitant, clarithromycin, clotrimazole, metronidazole, miconazole, rosuvastatin, simvastatin, tinidazole, troglitazone, cobicistat, deferasirox, ticagrelor, chloroquine, disulfiram

Please refer to the package insert for official warnings and contraindications, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible and one randomised Phase II study exists in HER2-negative breast cancer, but there are no registered trials in the data, no approved-indication text, and no package insert safety information. The evidence is at the L4 level and the product carries substantial myelosuppression risk.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian products (a blocking gap for safety screening)
- Approved indication text from the Indian licences
- Mechanism of action data from DrugBank
- Review of the full GENEVIEVE results (pCR and long-term outcomes) and of the Phase I/II combination data
- Search for registered breast cancer trials of cabazitaxel
- A safety and monitoring plan for myelosuppression, hepatic impairment and interacting drugs (especially CYP3A-related interactions)

The other predicted indications (sickle cell syndromes, HIV, hyperthyroidism, neuroblastoma, rheumatoid arthritis) have no trials or literature in the data and no evident mechanistic rationale, so they are not recommended for further evaluation at this stage.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa) |
| 2026-12-01 | "Nine valid single-ingredient registrations exist in total." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 9 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

