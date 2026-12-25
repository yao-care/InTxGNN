---
layout: default
title: Leucovorin
parent: Model Prediction Only (L5)
nav_order: 480
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Leucovorin: predicted new indication Primary hyperoxaluria (evidence level L5). Approved use: Megaloblastic anemia"
monitor_inn: "leucovorin"
predicted_indications: ["primary hyperoxaluria", "congenital intrinsic factor deficiency"]
---

# Leucovorin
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

## Leucovorin: From Megaloblastic Anemia to Primary Hyperoxaluria
{: .text-alpha }

## One-Sentence Summary

Leucovorin (calcium folinate) is a reduced folate originally used to treat megaloblastic anemia.
The TxGNN model predicts it may be effective for **primary hyperoxaluria**,
but there are currently **no clinical trials and no publications** supporting this direction, so it is a model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Megaloblastic anemia |
| Predicted New Indication | Primary hyperoxaluria |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for leucovorin: "High-Dose Methotrexate Therapy Leucovorin is a mixture of the diastereoisomers of the 5-formyl derivative of tetrahydrofolic acid (THF). The biologically active compound of the mixture is the (-)- l isomer, known as Citrovorum factor or (-)-folinic acid." ([DailyMed: Vykoura (leucovorin calcium) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d122b875-435e-4e00-b945-7a0546df95c2), label version 2026-03-12; accessed 2026-11-19.) Based on known information, leucovorin is a reduced folate (folinic acid). It bypasses dihydrofolate reductase and supports one-carbon metabolism and nucleotide synthesis. Its efficacy in megaloblastic anemia is established, where it restores folate-dependent blood cell production.

Primary hyperoxaluria is an inherited disorder of glyoxylate metabolism (for example, defects in AGXT, GRHPR or HOGA1) that causes the body to overproduce oxalate. A link between this pathway and folate-dependent metabolism is not established in the data compiled for this report. The high TxGNN score is therefore a statistical, model-based signal and should not be read as clinical support.

A second prediction, **congenital intrinsic factor deficiency** (score 0.9934), has a more plausible rationale. This condition causes vitamin B12 malabsorption, which leads to megaloblastic anemia, the original indication. Leucovorin could partly relieve the blood-related signs. However, it does not correct B12 deficiency and may mask haematological signs while neurological damage progresses, so parenteral B12 replacement remains essential. This prediction also has no trials or literature behind it.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-leucovorin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Leucovorin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07431281](https://clinicaltrials.gov/study/NCT07431281) | Sonesitatug Vedotin in Combination With Capecitabine With or Without Rilvegostomig in Participants With Advanced or Metastatic Gastric, Gastroesophage… | Phase 3 | Recruiting | 2130 | Research Site | 2026-02-03 – 2031-10-27 |
| [NCT00384176](https://clinicaltrials.gov/study/NCT00384176) | First Line Metastatic Colorectal Cancer Therapy in Combination With FOLFOX | Phase 2/3 | Completed | 1814 | Research Site | 2006-08-30 – 2015-08-19 |
| [NCT00399035](https://clinicaltrials.gov/study/NCT00399035) | Cediranib (AZD2171, RECENTIN™) in Addition to Chemotherapy in Patients With Untreated Metastatic Colorectal Cancer | Phase 3 | Completed | 1254 | Research Site | 2006-11 – 2016-08 |
| [NCT01183780](https://clinicaltrials.gov/study/NCT01183780) | A Study in Second Line Metastatic Colorectal Cancer | Phase 3 | Completed | 1072 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12-02 – 2016-06-20 |
| [NCT06662786](https://clinicaltrials.gov/study/NCT06662786) | A Study of Amivantamab and mFOLFOX6 or FOLFIRI Versus Cetuximab and mFOLFOX6 or FOLFIRI as First-line Treatment in Participants With KRAS/NRAS and BRA… | Phase 3 | Recruiting | 1000 | Rajiv Gandhi Cancer Institute and Research Centre · B P Poddar Hospital and Medical research Limited · Tata Memorial Hospital and 2 more | 2024-10-18 – 2032-01-20 |
| [NCT04607421](https://clinicaltrials.gov/study/NCT04607421) | A Study of Encorafenib Plus Cetuximab With or Without Chemotherapy in People With Previously Untreated Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 841 | Tata Memorial Hospital · Deenanath Mangeshkar Hospital & Research Centre · Sahyadri Speciality Hospital and 3 more | 2020-12-21 – 2027-07-29 |
| [NCT00457691](https://clinicaltrials.gov/study/NCT00457691) | Study Of FOLFIRI Chemotherapy With Or Without Sunitinib In Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 768 | Pfizer Investigational Site | 2007-06 – 2010-03 |
| [NCT06750094](https://clinicaltrials.gov/study/NCT06750094) | A Study of Amivantamab and FOLFIRI Versus Cetuximab/Bevacizumab and FOLFIRI in Participants With KRAS/NRAS and BRAF Wild-type Colorectal Cancer Who Ha… | Phase 3 | Recruiting | 700 | Rajiv Gandhi Cancer Institute and Research Centre · Asian Institute Of Gastroenterology · B P Poddar Hospital and Medical research Limited and 5 more | 2024-12-12 – 2029-04-13 |
| [NCT00002476](https://clinicaltrials.gov/study/NCT00002476) | Radiation Therapy With or Without Chemotherapy in Treating Patients With Advanced Head and Neck Cancer | Phase 3 | Completed | – | Raj Tilak | 1990-01 – 2010-01 |
| [NCT00235898](https://clinicaltrials.gov/study/NCT00235898) | Clinical Trial in Patients With Metastatic Colorectal Cancer | Phase 2 | Completed | 300 | Global Hospital · Department of Medical Oncology, Nizam's Institute of Medical Sciences · Kasturba Medical College and 7 more | 2005-05 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-leucovorin-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for these products.

<!-- review:begin in-lic-20261201p-leucovorin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Leucovorin has 20 valid single-ingredient registrations in India and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-leucovorin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 26187 | Biovorin 15 Tablet | Strip of 10 tablets | Valid |
| 26525 | Biovorin 50mg Injection | Vial of 5 ml Injection | Valid |
| 27439 | Biovorin 15mg Injection | Vial of 2 ml Injection | Valid |
| 36874 | Calcium Folinate Injection | Vial of 5 ml Injection | Valid |
| 53581 | Cevoric C 15mg Injection | Vial of 1 Injection | Valid |
| 54010 | Cafonate 15mg Injection | Vial of 1 Injection | Valid |
| 79779 | Es LC Injection | Vial of 5 ml Injection | Valid |
| 121371 | Leucorin Tablet | Strip of 10 tablets | Valid |
| 121770 | Leucovorin 15mg Injection | Packet of 5 injections | Valid |
| 122902 | Leucorin 50mg Injection | Vial of 5 ml Injection | Valid |
| 123463 | Leutero 50mg Injection | Vial of 5 ml Injection | Valid |
| 124501 | Lucal 50mg Injection | Vial of 5 ml Injection | Valid |
| 125535 | Leuget 50mg Injection | Vial of 5 ml Injection | Valid |
| 153006 | Neovorin Injection | Vial of 5 ml Injection | Valid |
| 154329 | Nyrin 15mg Injection | Vial of 1 Injection | Valid |
| 157361 | Nyrin 50mg Injection | Vial of 5 ml Injection | Valid |
| 190426 | Recovorin 50mg Injection | Vial of 5 ml Injection | Valid |
| 191513 | Recovorin 15mg Injection | Vial of 2 ml Injection | Valid |
| 208342 | Shilstine 50mg Injection | Vial of 5 ml Injection | Valid |
| 231760 | Unifolin 15mg Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Most products are injections. Oral tablets are also registered (Leucorin Tablet and Biovorin 15 Tablet).

<!-- review:begin in-lf-20261225-leucovorin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Leucovorin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 5 ml Injection | 11 |
| Pack and dosage form | vial of 2 ml Injection | 3 |
| Pack and dosage form | vial of 1 Injection | 3 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | packet of 5 injections | 1 |
| Strength (first ingredient only, as recorded) | Calcium Leucovorin (50mg) | 11 |
| Strength (first ingredient only, as recorded) | Calcium Leucovorin (15mg) | 9 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-leucovorin-1 -->

## Safety Considerations

- **Disease-level contraindications (from the knowledge graph, not label text)**: vitamin B12 deficiency and pernicious anemia. Folate can correct the blood picture while neurological damage from B12 deficiency continues.
- **Drug Interactions**: 291 interactions were recorded. The main ones with a rated severity are:
  - Pancrelipase: Moderate
  - Sulfasalazine: Minor
  
  Many other entries (for example calcitriol, pantoprazole, glimepiride, mesalazine, doxycycline, metformin, omeprazole, morphine and vancomycin) have no severity rating.

Please refer to the package insert for further warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for primary hyperoxaluria rests only on a model score. No clinical trials or publications support it, and no mechanistic link to folate metabolism is established. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanism of action data for leucovorin, to enable a mechanistic-link analysis
- Package insert warnings and contraindications from Indian sources, which are required before safety screening
- A literature and trial search for a biological connection between folate pathways and oxalate metabolism
- Preclinical or mechanistic studies to establish plausibility
- For congenital intrinsic factor deficiency: a clinical assessment of whether leucovorin adds anything beyond B12 replacement, given the masking risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Vykoura (leucovorin calcium) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d122b875-435e-4e00-b945-7a0546df95c2) |
| 2026-12-01 | "Leucovorin has 20 valid single-ingredient registrations in India and none cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

