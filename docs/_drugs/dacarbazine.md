---
layout: default
title: Dacarbazine
parent: Model Prediction Only (L5)
nav_order: 226
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Dacarbazine: predicted new indication Upper aerodigestive tract neoplasm (evidence level L5). Approved use: Hodgkin lymphoma (including classic Hodgkin lymphoma) and metastatic…"
monitor_inn: "Dacarbazine"
predicted_indications: ["upper aerodigestive tract neoplasm"]
---

# Dacarbazine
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

## Dacarbazine: From Hodgkin Lymphoma and Metastatic Melanoma to Upper Aerodigestive Tract Neoplasm
{: .text-alpha }

## One-Sentence Summary

Dacarbazine is an alkylating chemotherapy drug originally used to treat Hodgkin lymphoma and metastatic melanoma.
The TxGNN model predicts it may be effective for **upper aerodigestive tract neoplasm**,
but **no clinical trials** are registered for this indication and the **19 publications** retrieved are only indirectly related (melanoma, Hodgkin lymphoma, thyroid and other head and neck tumours).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hodgkin lymphoma (including classic Hodgkin lymphoma) and metastatic melanoma |
| Predicted New Indication | Upper aerodigestive tract neoplasm |
| TxGNN Prediction Score | 0.9926 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of dacarbazine as: DNA inhibitor ([ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476), CC BY-SA 3.0; accessed 2026-11-19.) Based on general pharmacological knowledge, dacarbazine is a DNA-alkylating triazene agent. It is activated in the liver and produces a methylating species that damages DNA in rapidly dividing cells. Its efficacy in Hodgkin lymphoma and metastatic melanoma is established, and mechanistically it could plausibly act on other rapidly dividing tumours.

However, the data compiled for this report do not support a specific mechanistic rationale for upper aerodigestive tract neoplasms. These tumours are typically squamous cell carcinomas, which differ from the original indications. The very high TxGNN score is a computational prediction only.

The retrieved literature concerns related but distinct entities: melanoma (including mucosal and head and neck disease), Hodgkin lymphoma at head and neck sites, medullary thyroid carcinoma, and head and neck paragangliomas. These do not directly demonstrate dacarbazine efficacy in the predicted indication.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Selected from the retrieved publications. None directly tests dacarbazine in upper aerodigestive tract neoplasm.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41481311](https://pubmed.ncbi.nlm.nih.gov/41481311/) | 2026 | RCT (Phase 3) | JAMA Oncol | Toripalimab vs dacarbazine as first-line therapy in acral melanoma (MELATORCH); dacarbazine is the comparator, not the tested indication |
| [7826911](https://pubmed.ncbi.nlm.nih.gov/7826911/) | 1994 | Clinical study | Ann Oncol | Dacarbazine plus 5-fluorouracil in advanced medullary thyroid cancer, a different tumour type |
| [31621203](https://pubmed.ncbi.nlm.nih.gov/31621203/) | 2019 | Prospective observational | Cancer Med | Carbon-ion radiotherapy plus dacarbazine, nimustine and vincristine (DAV) in 21 patients with head and neck mucosal melanoma |
| [11815960](https://pubmed.ncbi.nlm.nih.gov/11815960/) | 2002 | Preclinical | Cancer | Dacarbazine combined with radioimmunotherapy in medullary thyroid carcinoma xenografts in mice |
| [20564093](https://pubmed.ncbi.nlm.nih.gov/20564093/) | 2010 | Cohort | Cancer | Characteristics and outcomes of Hodgkin lymphoma in head and neck sites |
| [34654328](https://pubmed.ncbi.nlm.nih.gov/34654328/) | 2024 | Case series | Ear Nose Throat J | Six patients with head and neck malignant paragangliomas |
| [20627492](https://pubmed.ncbi.nlm.nih.gov/20627492/) | 2010 | Review | Clin Oncol | Overview of medullary thyroid carcinoma management |
| [12113649](https://pubmed.ncbi.nlm.nih.gov/12113649/) | 2002 | Review | Am J Clin Dermatol | Current concepts in melanoma management |
| [20138008](https://pubmed.ncbi.nlm.nih.gov/20138008/) | 2010 | Review | Transfus Apher Sci | Hodgkin lymphoma in HIV-infected patients |
| [12845209](https://pubmed.ncbi.nlm.nih.gov/12845209/) | 2003 | Case report | Onkologie | Mucosal metastases of malignant melanoma |

<!-- review:begin in-lt-20261225-dacarbazine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dacarbazine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06831370](https://clinicaltrials.gov/study/NCT06831370) | A Study of Brentuximab Vedotin With Doxorubicin, Vinblastine and Dacarbazine in Adults With Hodgkin Lymphoma in India | Phase 4 | Recruiting | 124 | HCG City Cancer Centre · Gauhati Medical college and Hospital · Unique Hospital Multispeciality and Research Institute and 8 more | 2024-08-28 – 2028-03-31 |
| [NCT04638790](https://clinicaltrials.gov/study/NCT04638790) | First Line Chemotherapy for Classical Hodgkin Lymphoma in Russia (HL-Russia-1) | Phase 3 | Recruiting | 300 | Tata Memorial Hospital | 2020-02-01 – 2026-12-31 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-dacarbazine-1 -->

## India Market Information

The recorded products are injectables, and the approved indication text is not available for them. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-dacarbazine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient injectable registrations exist; the approved indication text is not available for any of them." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-dacarbazine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 16076 | Arzi 200mg Injection | Vial of 1 Powder for Injection | Valid |
| 20947 | Arzi 1000mg Injection | Vial of 1 Powder for Injection | Valid |
| 40027 | Celdaz 500 Injection | Vial of 1 Injection | Valid |
| 40029 | Celdaz 200mg Injection | Vial of 1 Injection | Valid |
| 44842 | Celdaz 100mg Injection | Vial of 1 Injection | Valid |
| 63200 | Dabaz 500 Injection | Vial of 1 Powder for Injection | Valid |
| 67033 | Decarex 200mg Injection | Vial of 1 Injection | Valid |
| 67481 | Dacarex 500mg Injection | Vial of 1 Injection | Valid |
| 69542 | Dtic Vhb 500mg Injection | Vial of 1 Injection | Valid |
| 69711 | Dacarb 500mg Injection | Vial of 1 Injection | Valid |
| 70795 | Dacarba 500mg Injection | Vial of 1 Injection | Valid |
| 70889 | Dacares 500mg Injection | Vial of 1 Injection | Valid |
| 70989 | Dazine 200mg Injection | Vial of 1 Injection | Valid |
| 71800 | Dacarzine 200mg Injection | Vial of 1 Injection | Valid |
| 148098 | Melarylz 200mg Injection | Vial of 1 Powder for Injection | Valid |
| 148996 | Melarylz 500mg Injection | Vial of 1 Powder for Injection | Valid |
| 172124 | Oncodac 500mg Injection | Vial of 1 Injection | Valid |
| 250263 | Zicarb 200mg Injection | Vial of 1 Injection | Valid |
| 251391 | Zicarb 500mg Injection | Vial of 1 Injection | Valid |
| 252049 | Zicarb 100mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-dacarbazine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dacarbazine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 15 |
| Pack and dosage form | vial of 1 Powder for Injection | 5 |
| Strength (first ingredient only, as recorded) | Dacarbazine (500mg) | 10 |
| Strength (first ingredient only, as recorded) | Dacarbazine (200mg) | 7 |
| Strength (first ingredient only, as recorded) | Dacarbazine (100mg) | 2 |
| Strength (first ingredient only, as recorded) | Dacarbazine (1000mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dacarbazine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent, triazene class) |
| Myelosuppression Risk | High (knowledge-graph contraindication links include leukopenia, thrombocytopenia and anaemia) |
| Emetogenicity Classification | High |
| Monitoring Items | CBC with differential, liver and renal function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

Please also refer to the package insert warnings and precautions.

## Safety Considerations

- **Contraindication-related conditions (not label text)**: kidney disease, liver disease, gallbladder disease, pyoureter, thrombocytopenia, anaemia, macrocytic anaemia, leukopenia, hepatic vein thrombosis, Budd-Chiari syndrome.
- **Drug Interactions**: 233 interactions were identified. The main ones with a graded severity are naltrexone (Moderate) and levofloxacin (Minor). Others, such as pantoprazole, omeprazole, morphine, metformin, prednisone, simvastatin and ondansetron, have no severity grade assigned.

Please refer to the package insert for label-based warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a computational score alone. No clinical trials exist, and the literature does not address dacarbazine in upper aerodigestive tract squamous tumours. The drug also carries significant haematological, hepatic and renal safety concerns.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India registrations (currently a blocking gap for safety screening)
- Detailed mechanism of action data (MOA) and a specific mechanistic rationale for this tumour type
- Preclinical or clinical evidence of dacarbazine activity in upper aerodigestive tract neoplasms
- Approved indication text for the Indian registrations
- A comparison against current standard therapies for this indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL476 (dacarbazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL476) |
| 2026-12-01 | "Twenty valid single-ingredient injectable registrations exist; the approved indication tex" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

