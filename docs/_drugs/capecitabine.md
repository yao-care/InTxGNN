---
layout: default
title: Capecitabine
parent: Model Prediction Only (L5)
nav_order: 138
evidence_level: L5
indication_count: 1
monitor_inn: "Capecitabine"
predicted_indications: ["gastric adenocarcinoma and proximal polyposis of the stomach"]
last_modified_at: 2026-11-24
description: "Capecitabine: predicted new indication Gastric adenocarcinoma and proximal polyposis of the stomach (evidence level L5). Approved use: Relations recorded in the knowledge graph: metastasis from malig…"
---

# Capecitabine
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

## Capecitabine: From Gastric Cancer to Gastric Adenocarcinoma and Proximal Polyposis of the Stomach
{: .text-alpha }

## One-Sentence Summary

Capecitabine is an oral chemotherapy drug whose recorded uses in the knowledge graph include colon cancer metastasis and gastric cancer.
The TxGNN model predicts it may be effective for **gastric adenocarcinoma and proximal polyposis of the stomach (GAPPS)**,
but currently there are **0 clinical trials** and **0 publications** supporting this specific prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Relations recorded in the knowledge graph: metastasis from malignant tumour of colon, gastric cancer, gastric neoplasm, diffuse gastric adenocarcinoma, gastric linitis plastica, gastric carcinoma (no approved indication text is available in the local licence records) |
| Predicted New Indication | Gastric adenocarcinoma and proximal polyposis of the stomach |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for capecitabine: "Capecitabine is metabolized to fluorouracil in vivo. Both normal and tumor cells metabolize fluorouracil to 5-fluoro-2'-deoxyuridine monophosphate (FdUMP) and 5-fluorouridine triphosphate (FUTP). These metabolites cause cell injury by two different mechanisms." ([DailyMed: Xeloda (capecitabine) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e702d84d-7162-4751-bf37-d724cc7e45a5), label version 2026-02-05; accessed 2026-11-19.) Based on general knowledge, capecitabine is an oral prodrug of 5-fluorouracil, a fluoropyrimidine that inhibits thymidylate synthase and disrupts DNA synthesis in rapidly dividing tumour cells.

The TxGNN model (deep learning) links capecitabine to gastric adenocarcinoma and proximal polyposis of the stomach. This may reflect similarities the model learned between related diseases, such as several gastric cancer types, not biological evidence. GAPPS is a rare hereditary syndrome, associated with APC promoter 1B mutations, with fundic gland polyposis and an increased risk of gastric adenocarcinoma. The plausible connection is that capecitabine would act on the gastric adenocarcinoma component, not on the polyposis or the underlying genetic defect.

The very high score is therefore largely consistent with the existing gastric cancer relations and is not a true repurposing signal. No GAPPS-specific evidence was found, so this reasoning is unvalidated.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-capecitabine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Capecitabine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07801027](https://clinicaltrials.gov/study/NCT07801027) | A Trial of Pembrolizumab With Chemotherapy or Chemoradiotherapy in Participants From India With Different Types of Cancer (MK-3475-G44/KEYNOTE-G44) | Phase 4 | Recruiting | 150 | Artemis Hospital ( Site 1005) | 2026-12-04 – 2030-01-31 |
| [NCT06966700](https://clinicaltrials.gov/study/NCT06966700) | A Clinical Study of Sacituzumab Tirumotecan (Sac-TMT, MK-2870) in People With Breast Cancer (MK-2870-032) | Phase 3 | Recruiting | 2400 | Tata Memorial Hospital [M] ( Site 1400) · Apollo Hospital ( Site 1404) · Ruby Hall Clinic ( Site 1402) and 2 more | 2025-06-30 – 2034-12-29 |
| [NCT07431281](https://clinicaltrials.gov/study/NCT07431281) | Sonesitatug Vedotin in Combination With Capecitabine With or Without Rilvegostomig in Participants With Advanced or Metastatic Gastric, Gastroesophage… | Phase 3 | Recruiting | 2130 | Research Site | 2026-02-03 – 2031-10-27 |
| [NCT06112379](https://clinicaltrials.gov/study/NCT06112379) | A Phase III Randomised Study to Evaluate Dato-DXd and Durvalumab for Neoadjuvant/Adjuvant Treatment of Triple-Negative or Hormone Receptor-low/HER2-ne… | Phase 3 | Active Not Recruiting | 1902 | Research Site | 2023-11-14 – 2032-09-23 |
| [NCT06312176](https://clinicaltrials.gov/study/NCT06312176) | A Study of Sacituzumab Tirumotecan (MK-2870) as a Single Agent and in Combination With Pembrolizumab (MK-3475) Versus Treatment of Physician's Choice… | Phase 3 | Active Not Recruiting | 1320 | Tata Memorial Hospital-Medical Oncology ( Site 2053) · Kokilaben Dhirubhai Ambani Hospital & Medical Research Institute-Centre for cancer ( Site 2056) · All India Institute of Medical Sciences ( Site 2051) and 1 more | 2024-04-14 – 2032-06-11 |
| [NCT00399035](https://clinicaltrials.gov/study/NCT00399035) | Cediranib (AZD2171, RECENTIN™) in Addition to Chemotherapy in Patients With Untreated Metastatic Colorectal Cancer | Phase 3 | Completed | 1254 | Research Site | 2006-11 – 2016-08 |
| [NCT00829166](https://clinicaltrials.gov/study/NCT00829166) | A Study of Trastuzumab Emtansine Versus Capecitabine + Lapatinib in Participants With HER2-positive Locally Advanced or Metastatic Breast Cancer | Phase 3 | Completed | 991 | Bangalore · Gurgaon · Kolkata and 2 more | 2009-02 – 2015-09 |
| [NCT05152147](https://clinicaltrials.gov/study/NCT05152147) | A Study of Zanidatamab in Combination With Chemotherapy Plus or Minus Tislelizumab in Patients With HER2-positive Advanced or Metastatic Gastric and E… | Phase 3 | Active Not Recruiting | 920 | All India Institute of Medical Sciences, Bhubaneswar · Artemis Hospital · MNJ Institute of Oncology and Regional Cancer Centre and 3 more | 2021-12-02 – 2027-09-30 |
| [NCT04494425](https://clinicaltrials.gov/study/NCT04494425) | Study of Trastuzumab Deruxtecan (T-DXd) vs Investigator's Choice Chemotherapy in HER2-low, Hormone Receptor Positive, Metastatic Breast Cancer | Phase 3 | Active Not Recruiting | 866 | Research Site | 2020-07-24 – 2026-06-19 |
| [NCT04607421](https://clinicaltrials.gov/study/NCT04607421) | A Study of Encorafenib Plus Cetuximab With or Without Chemotherapy in People With Previously Untreated Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 841 | Tata Memorial Hospital · Deenanath Mangeshkar Hospital & Research Centre · Sahyadri Speciality Hospital and 3 more | 2020-12-21 – 2027-07-29 |
| [NCT06764875](https://clinicaltrials.gov/study/NCT06764875) | A Phase Ⅲ Study of Rilvegostomig in Combination With Fluoropyrimidine and Trastuzumab Deruxtecan as the First-line Treatment for HER2-positive Gastric… | Phase 3 | Recruiting | 840 | Research Site | 2025-03-01 – 2030-12-09 |
| [NCT01095003](https://clinicaltrials.gov/study/NCT01095003) | Trial of Vinflunine Plus Capecitabine in Advanced Breast Cancer | Phase 3 | Completed | 770 | Bangalore · Bhopal · Calicut and 7 more | 2009-05 – 2015-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 30 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-capecitabine-1 -->

## India Market Information

At least 20 capecitabine licences are valid (the list may be partial). The licence records contain no approved indication text.

<!-- review:begin in-lic-20261124c-capecitabine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "At least 20 single-ingredient capecitabine licences are valid (the list may be partial)." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-capecitabine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 34293 | Capegard 500 Tablet | Strip of 10 tablets | Valid |
| 34544 | Capsy 500mg Tablet | Strip of 10 tablets | Valid |
| 35894 | Capcita 500mg Tablet | Strip of 12 tablets | Valid |
| 36736 | Capecite 500mg Tablet | Strip of 8 tablets | Valid |
| 38077 | Capro 500mg Tablet | Strip of 10 tablets | Valid |
| 38151 | Comcapsy 400mg/20mg Tablet | Strip of 10 tablets | Valid |
| 41089 | Capcel 500 Tablet | Strip of 10 tablets | Valid |
| 41702 | Capze 500mg Tablet | Strip of 10 tablets | Valid |
| 42658 | Capecad 500mg Tablet | Strip of 10 tablets | Valid |
| 43065 | Capxcel Tablet | Strip of 10 tablets | Valid |
| 44484 | Captabin 500mg Tablet | Strip of 10 tablets | Valid |
| 44781 | Cabita 500mg Tablet | Strip of 10 tablets | Valid |
| 47768 | Capcetaz 500mg Tablet | Strip of 10 tablets | Valid |
| 49834 | Capscare 500mg Tablet | Strip of 10 tablets | Valid |
| 50627 | Capres 500mg Tablet | Strip of 10 tablets | Valid |
| 152605 | Naprocap 500mg Tablet | Strip of 10 tablets | Valid |
| 176927 | Pro 5 500mg Tablet | Strip of 10 tablets | Valid |
| 244399 | Xelocel 500mg Tablet | Strip of 10 tablets | Valid |
| 249367 | Zocitab 500mg Tablet | Strip of 10 tablets | Valid |
| 251372 | Zenocite 500mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-capecitabine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Capecitabine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | strip of 12 tablets | 1 |
| Pack and dosage form | strip of 8 tablets | 1 |
| Strength (first ingredient only, as recorded) | Capecitabine (500mg) | 19 |
| Strength (first ingredient only, as recorded) | Capecitabine (400mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-capecitabine-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (fluoropyrimidine class) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions. The knowledge graph records neutropenia, thrombocytopenia, agranulocytosis and anaemia as contraindication-related conditions. |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count, liver and renal function (given the conditions listed below) |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindication-related conditions (knowledge graph relations, not label text):** liver disease, gallbladder disease, thrombocytopenia, infectious disease, neutropenia, agranulocytosis, coronary artery disease, anaemia, macrocytic anaemia, hyperbilirubinaemia, hereditary hyperbilirubinaemia, Gilbert syndrome, impaired renal function, sudden cardiac arrest, heart conduction disease, necrotizing enterocolitis, stomatitis, and dihydropyrimidine dehydrogenase deficiency.
- **Drug Interactions:** 335 interactions were recorded. Moderate-level examples are metronidazole and tinidazole. Minor-level examples are aluminium hydroxide, levofloxacin, magaldrate, and magnesium carbonate, hydroxide and oxide. Many others have an unknown severity level (e.g. pantoprazole, omeprazole, lansoprazole, metformin, glimepiride, morphine, simvastatin, prednisone).

Package insert warnings were not available, so please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score (L5), with no trials or publications on this disease. The link mostly reflects capecitabine's existing gastric cancer use rather than a new therapeutic opportunity for the polyposis syndrome.

**To proceed, the following is needed:**
- GAPPS-specific clinical or case evidence for capecitabine
- Mechanism of action data
- Package insert warnings and contraindications from the India licence holders, for safety screening
- Approved indication text for the local licences

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Xeloda (capecitabine) prescribing information, H2-Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e702d84d-7162-4751-bf37-d724cc7e45a5) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

