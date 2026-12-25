---
layout: default
title: Cladribine
parent: Model Prediction Only (L5)
nav_order: 189
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Cladribine: predicted new indication Parameningeal embryonal rhabdomyosarcoma (evidence level L5). Approved use: Hairy cell leukemia, hairy cell leukemia variant…"
monitor_inn: "Cladribine"
predicted_indications: ["parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "rhabdomyosarcoma (disease)", "liver sarcoma"]
---

# Cladribine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Cladribine: From Hairy Cell Leukemia to Parameningeal Embryonal Rhabdomyosarcoma
{: .text-alpha }

## One-Sentence Summary

Cladribine is a purine nucleoside analog originally used for hairy cell leukemia (including its variant) and relapsing-remitting multiple sclerosis.
The TxGNN model predicts it may be effective for **parameningeal embryonal rhabdomyosarcoma**,
but **no clinical trials and no directly relevant publications** currently support this prediction. It is a model-only prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hairy cell leukemia, hairy cell leukemia variant, relapsing-remitting multiple sclerosis (from the knowledge graph; the India license text has no indication recorded) |
| Predicted New Indication | Parameningeal embryonal rhabdomyosarcoma |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for cladribine: "The mechanism by which cladribine exerts its therapeutic effects in patients with multiple sclerosis has not been fully elucidated but is thought to involve cytotoxic effects on B and T lymphocytes through impairment of DNA synthesis, resulting in depletion of lymphocytes." ([DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144), label version 2026-05-27; accessed 2026-11-19.) Based on known information, cladribine is a purine nucleoside analog. It is cytotoxic to lymphocytes through activation by deoxycytidine kinase, which disrupts DNA synthesis. Its efficacy in hairy cell leukemia, a lymphoid malignancy, is established.

The link to rhabdomyosarcoma is weak. Rhabdomyosarcoma is a solid tumor of soft tissue, and no mechanistic rationale for a lymphocyte-directed purine analog in this setting is documented. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The same pattern appears in the other top predictions: prostate, vaginal (botryoid), and bile duct embryonal subtypes, the parent term "rhabdomyosarcoma", and liver sarcoma. These all score between 0.9970 and 0.9977 and probably share one similarity-driven signal. Any further work would need preclinical validation first.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the lead predicted indication.

For the seventh-ranked prediction (liver sarcoma), one paper was retrieved: [15241520](https://pubmed.ncbi.nlm.nih.gov/15241520/) (2004, case report, *Der Hautarzt*). It describes successful cladribine therapy in smoldering systemic mastocytosis, a hematologic neoplasm. It is most likely a retrieval mismatch and does not support liver sarcoma or rhabdomyosarcoma.

<!-- review:begin in-lt-20261225-cladribine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Cladribine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00725985](https://clinicaltrials.gov/study/NCT00725985) | Oral Cladribine in Early Multiple Sclerosis (MS) | Phase 3 | Completed | 617 | M S Ramaiah Medical College Hospital · St.John's Medical College and Hospital · Amrita Institute of Medical Sciences and Research and 3 more | 2008-12-31 – 2012-04-30 |
| [NCT06463587](https://clinicaltrials.gov/study/NCT06463587) | Efficacy and Safety of a New Formulation of Oral Cladribine Compared With Placebo in Participants With Generalized Myasthenia Gravis (MyClad) | Phase 3 | Recruiting | 264 | Nizam's Institute of Medical Sciences · Yashoda Super Speciality Hospital - 300158817 · Bangalore Medical College and Victoria Hospital - 300148268 and 7 more | 2024-06-25 – 2030-11-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-cladribine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 37767 | Cladrim 10mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-cladribine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cladribine the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 1 |
| Strength (first ingredient only, as recorded) | Cladribine (10mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cladribine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (purine nucleoside analog / antimetabolite) |
| Myelosuppression Risk | High. The knowledge graph lists neutropenia, thrombocytopenia, agranulocytosis and anemia among its contraindicated conditions. |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver and renal function; neurological assessment given the peripheral neuropathy signal |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindicated conditions (not label text)**: kidney disease, pyoureter, thrombocytopenia, neutropenia, agranulocytosis, anemia (including macrocytic anemia), peripheral nervous system disease, peripheral neuropathy, hyperuricemia.
- **Drug Interactions**: 344 interactions were found. Major interactions include:
  - Corticosteroids: hydrocortisone, triamcinolone (including ophthalmic), dexamethasone, betamethasone, budesonide, prednisolone, prednisone
  - Deferiprone
  - Radiopharmaceuticals and radioimmunotherapies: ibritumomab tiuxetan, iobenguane (I-131), tositumomab (with and without I-131), samarium (153Sm) lexidronam, strontium chloride Sr-89

  Moderate interactions include palifermin, dipyridamole, cilostazol and eltrombopag.

Package insert warnings and contraindications for the India product were not available. Please refer to the package insert for label safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score (L5), with no clinical trials and no relevant literature. There is no demonstrated mechanistic link between cladribine and rhabdomyosarcoma, and the drug carries substantial myelosuppression and neurotoxicity concerns.

**To proceed, the following is needed:**
- Preclinical evidence (cell-line or xenograft data) of cladribine activity in rhabdomyosarcoma models
- Detailed mechanism of action data, to assess whether deoxycytidine kinase-dependent activity is relevant in this tumor type
- India package insert warnings and contraindications, which are required before any safety screening
- Confirmation of the approved indication text for the India license
- A systematic literature search targeted at rhabdomyosarcoma and nucleoside analogs, since the one retrieved paper is off-target

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mavenclad (cladribine) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9c75e30a-a410-40f1-b653-04d532bd9144) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

