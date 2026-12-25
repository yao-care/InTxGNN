---
layout: default
title: Bendamustine
parent: High Evidence (L1-L2)
nav_order: 96
evidence_level: L1
indication_count: 10
monitor_inn: "Bendamustine"
predicted_indications: ["mantle cell lymphoma", "chronic myelogenous leukemia, BCR-ABL1 positive", "Hodgkins lymphoma", "small intestinal Burkitt lymphoma", "small intestinal mucosa-associated lymphoid tissue lymphoma", "thyroid gland mucosa-associated lymphoid tissue lymphoma", "breast mucosa-associated lymphoid tissue lymphoma", "tonsillar lymphoma", "MALT lymphoma", "relapsing-remitting multiple sclerosis"]
last_modified_at: 2026-11-24
description: "Bendamustine: predicted new indication mantle cell lymphoma (evidence level L1). In India: at least 20 listed products"
---

# Bendamustine
{: .fs-9 }

Evidence Level: **L1** | Predicted Indications: **10** 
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

## Bendamustine: Alkylating agent with purine-analog-like properties → mantle cell lymphoma
{: .text-alpha }

## One-Sentence Summary

Bendamustine is an alkylating chemotherapy drug that damages DNA in rapidly dividing B-cell lymphoma cells.
The TxGNN model predicts it may be effective for **mantle cell lymphoma**,
with **40 clinical trials** and **20 publications** compiled for this prediction, including several completed Phase 3 randomized trials.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | mantle cell lymphoma |
| TxGNN Prediction Score | 0.9963 |
| Evidence Level | L1 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for bendamustine: "Bendamustine is a bifunctional mechlorethamine derivative containing a purine-like benzimidazole ring. Mechlorethamine and its derivatives form electrophilic alkyl groups. These groups form covalent bonds with electron-rich nucleophilic moieties, resulting in interstrand DNA crosslinks." ([DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f), label version 2026-10-28; accessed 2026-11-19.) Based on known pharmacology, bendamustine is an alkylating agent with purine-analog-like properties. It produces DNA cross-links and triggers apoptosis in proliferating B-cell lymphoma cells.

Mantle cell lymphoma is a mature B-cell neoplasm, closely related to the other B-cell lymphomas that bendamustine is used for. Bendamustine plus rituximab (BR) is an established backbone regimen, and newer trials add BTK inhibitors (ibrutinib, acalabrutinib, orelabrutinib) on top of it. This fits the mechanistic logic behind the model's prediction.

## Clinical Trial Evidence

Trials that studied mantle cell lymphoma directly include several Phase 3 randomized studies. The most relevant are listed below.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00991211](https://clinicaltrials.gov/study/NCT00991211) | Phase 3 | Completed | 549 | First-line bendamustine + rituximab vs CHOP + rituximab in advanced indolent lymphoma and MCL (non-inferiority on progression-free survival) |
| [NCT00877006](https://clinicaltrials.gov/study/NCT00877006) | Phase 3 | Completed | 447 | BRIGHT study: BR vs R-CHOP/R-CVP in first-line indolent NHL or MCL |
| [NCT01776840](https://clinicaltrials.gov/study/NCT01776840) | Phase 3 | Completed | 523 | Ibrutinib added to BR in newly diagnosed MCL, patients 65 and older |
| [NCT02972840](https://clinicaltrials.gov/study/NCT02972840) | Phase 3 | Active, not recruiting | 635 | Acalabrutinib + BR vs placebo + BR in untreated MCL |
| [NCT06363994](https://clinicaltrials.gov/study/NCT06363994) | Phase 3 | Recruiting | 476 | Orelabrutinib + BR vs BR in treatment-naive MCL |
| [NCT06084936](https://clinicaltrials.gov/study/NCT06084936) | Phase 3 | Recruiting | 182 | Glofitamab vs investigator's choice (BR or R-lenalidomide) in relapsed/refractory MCL |
| [NCT00891839](https://clinicaltrials.gov/study/NCT00891839) | Phase 2 | Completed | 45 | BR in relapsed/refractory MCL |
| [NCT04115631](https://clinicaltrials.gov/study/NCT04115631) | Phase 2 | Active, not recruiting | 360 | BR with or without high-dose cytarabine and acalabrutinib in untreated MCL, age 70 or younger |
| [NCT03834688](https://clinicaltrials.gov/study/NCT03834688) | Phase 2 | Completed | 33 | BR plus venetoclax in untreated MCL over age 60 |
| [NCT00612183](https://clinicaltrials.gov/study/NCT00612183) | Phase 2 | Completed | 56 | Bendamustine in indolent B-cell NHL or MCL |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23433739](https://pubmed.ncbi.nlm.nih.gov/23433739/) | 2013 | RCT | Lancet | Phase 3 non-inferiority trial: BR vs R-CHOP as first-line treatment in indolent and mantle-cell lymphomas |
| [24591201](https://pubmed.ncbi.nlm.nih.gov/24591201/) | 2014 | RCT | Blood | BRIGHT study: BR vs R-CHOP/R-CVP in treatment-naive indolent NHL or MCL |
| [30811293](https://pubmed.ncbi.nlm.nih.gov/30811293/) | 2019 | Cohort | J Clin Oncol | BRIGHT 5-year follow-up of BR vs R-CHOP/R-CVP |
| [35657079](https://pubmed.ncbi.nlm.nih.gov/35657079/) | 2022 | RCT | N Engl J Med | Ibrutinib added to BR in untreated MCL |
| [40311141](https://pubmed.ncbi.nlm.nih.gov/40311141/) | 2025 | RCT | J Clin Oncol | Acalabrutinib added to BR in untreated MCL |
| [41052510](https://pubmed.ncbi.nlm.nih.gov/41052510/) | 2025 | RCT | Lancet | ENRICH: ibrutinib-rituximab vs immunochemotherapy (R-CHOP or BR) in untreated MCL, age 60 and older |
| [32126141](https://pubmed.ncbi.nlm.nih.gov/32126141/) | 2020 | Cohort | Blood Adv | Rituximab/bendamustine then rituximab/cytarabine induction in transplant-eligible MCL |
| [40975105](https://pubmed.ncbi.nlm.nih.gov/40975105/) | 2025 | Phase 2 | Lancet Haematol | Rituximab, bendamustine, cytarabine followed by venetoclax in older patients with high-risk MCL |
| [41132246](https://pubmed.ncbi.nlm.nih.gov/41132246/) | 2025 | Review | HemaSphere | EHA-EU MCL network guidelines for diagnosis and treatment |
| [26755518](https://pubmed.ncbi.nlm.nih.gov/26755518/) | 2016 | Review | J Clin Oncol | Review of MCL, noting bendamustine's benefit in older patients |

<!-- review:begin in-lt-20261225-bendamustine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Bendamustine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06911502](https://clinicaltrials.gov/study/NCT06911502) | A Study to Compare the Efficacy and Safety of Golcadomide in Combination With Rituximab (Golca + R) vs Investigator's Choice in Participants With Rela… | Phase 3 | Recruiting | 400 | Local Institution - 0139 · Local Institution - 0141 · Local Institution - 0142 and 2 more | 2025-07-28 – 2030-07-31 |
| [NCT01232556](https://clinicaltrials.gov/study/NCT01232556) | A Study Of Inotuzumab Ozogamicin Plus Rituximab For Relapsed/Refractory Aggressive Non-Hodgkin Lymphoma Patients Who Are Not Candidates For Intensive… | Phase 3 | Terminated | 338 | Kodlikeri Memorial Hospital · Sahyadri Clinical Research and Development Center · OEC Record Management Company Pvt. Ltd., and 1 more | 2011-04-04 – 2014-03-28 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-bendamustine-1 -->

## India Market Information

Bendamustine single-ingredient injections are marketed in India. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-bendamustine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The data compiled for this report show 20 valid single-ingredient licences and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-bendamustine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26605 | Bendit 100mg Injection | Vial of 1 Injection | Valid |
| 28013 | Benzz 100mg Injection | Vial of 1 ml Injection | Valid |
| 28278 | Bimode 100mg Injection | Vial of 20 ml Injection | Valid |
| 29876 | Bendamax 100 Injection | Vial of 1 Injection | Valid |
| 30431 | Bendawel 100mg Injection | Vial of 1 Injection | Valid |
| 30525 | Bizisa Injection | Vial of 1 Injection | Valid |
| 30555 | Benzz 45mg Injection | Vial of 1 Injection | Valid |
| 32113 | Bendashil 100mg Injection | Vial of 1 Injection | Valid |
| 32899 | Bedamax 100 Injection | Vial of 1 Powder for Injection | Valid |
| 82869 | Endamust 100mg Injection | Vial of 1 Injection | Valid |
| 99668 | Genmus 100mg Injection | Vial of 1 Injection | Valid |
| 127505 | Leuben Injection | Vial of 1 Powder for Injection | Valid |
| 129230 | Lymphtor 100mg Injection | Vial of 1 Injection | Valid |
| 141241 | Maxtorin 100mg Injection | Vial of 20 ml Injection | Valid |
| 143778 | MyMust Injection | Vial of 1 Powder for Injection | Valid |
| 154736 | Nexben 100mg Injection | Vial of 1 Injection | Valid |
| 156531 | Neomustin Injection | Vial of 1 Injection | Valid |
| 179879 | Purplz 100mg Injection | Vial of 1 Injection | Valid |
| 193644 | Ribomustin Injection | Vial of 1 ml Powder for Injection | Valid |
| 245158 | Xnta 100mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-bendamustine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Bendamustine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 13 |
| Pack and dosage form | vial of 1 Powder for Injection | 3 |
| Pack and dosage form | vial of 20 ml Injection | 2 |
| Pack and dosage form | vial of 1 ml Injection | 1 |
| Pack and dosage form | vial of 1 ml Powder for Injection | 1 |
| Strength (first ingredient only, as recorded) | Bendamustine (100mg) | 19 |
| Strength (first ingredient only, as recorded) | Bendamustine (45mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-bendamustine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent) |
| Myelosuppression Risk | High; neutropenia, thrombocytopenia and anaemia are listed as concerns in the data compiled for this report |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC with differential, liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Conditions of concern:** Liver failure, kidney disease, liver disease, gallbladder disease, thrombocytopenia, neutropenia, agranulocytosis, anaemia and macrocytic anaemia are flagged as contraindication-type concerns.
- **Drug Interactions:** 178 interactions were identified. Major-level examples include deferiprone and samarium (153Sm) lexidronam. Moderate-level examples include omeprazole, esomeprazole, cimetidine, caffeine, mercaptopurine, chloramphenicol and ticlopidine.

Please also refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several completed Phase 3 randomized trials (including NCT00991211 and NCT00877006) directly study bendamustine-based therapy in mantle cell lymphoma, backed by large randomized publications. Bendamustine is already marketed in India. Because it is a myelosuppressive cytotoxic drug with a long list of interactions and the local label text is missing, safety guardrails are needed.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India licence holders, and the approved indication text
- Detailed mechanism of action data
- A haematological monitoring and dose-adjustment plan, particularly for patients with hepatic or renal impairment
- Review of drug interaction risks for concomitant medicines, such as proton pump inhibitors and cimetidine

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vivimusta (bendamustine hydrochloride) prescribing information, Azurity Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bf0e08b3-50ab-48e0-a52b-89c04787a75f) |
| 2026-12-01 | "The data compiled for this report show 20 valid single-ingredient licences and none cancel" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

