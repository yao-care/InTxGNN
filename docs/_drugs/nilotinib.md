---
layout: default
title: Nilotinib
parent: Model Prediction Only (L5)
nav_order: 595
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Nilotinib: predicted new indication Dermatofibrosarcoma protuberans (evidence level L5). Approved use: Chronic myelogenous leukemia, BCR-ABL1 positive"
monitor_inn: "Nilotinib"
predicted_indications: ["dermatofibrosarcoma protuberans"]
---

# Nilotinib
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

## Nilotinib: From BCR-ABL1-Positive Chronic Myelogenous Leukemia to Dermatofibrosarcoma Protuberans
{: .text-alpha }

## One-Sentence Summary

Nilotinib is a tyrosine kinase inhibitor originally used to treat BCR-ABL1-positive chronic myelogenous leukemia.
The TxGNN model predicts it may be effective for **Dermatofibrosarcoma Protuberans (DFSP)**, but currently only **1 review article** supports this direction and **no registered clinical trials** were found.
The prediction is mechanistically plausible but remains at the research-question stage.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic myelogenous leukemia, BCR-ABL1 positive |
| Predicted New Indication | Dermatofibrosarcoma protuberans |
| TxGNN Prediction Score | 0.9931 |
| Evidence Level | L5 (the data compiled for this report rates it L4; only a general review exists, with no nilotinib-specific study, so model prediction is effectively the main support) |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for nilotinib: "Nilotinib is an inhibitor of the BCR-ABL kinase. Nilotinib binds to and stabilizes the inactive conformation of the kinase domain of ABL protein. In vitro, nilotinib inhibited BCR-ABL mediated proliferation of murine leukemic cell lines and human cell lines derived from patients with Ph+ CML." ([DailyMed: Cavhanza (nilotinib) prescribing information, Cycle Pharmaceuticals Ltd](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98b197ea-bca4-427e-8737-97f70a3262bc), label version 2026-07-20; accessed 2026-11-19.) Based on general knowledge, nilotinib is a tyrosine kinase inhibitor that blocks BCR-ABL1, and it also inhibits PDGFR, KIT and DDR kinases.

DFSP is typically driven by the COL1A1-PDGFB fusion, which causes constitutive autocrine activation of PDGFRB. Because nilotinib can inhibit PDGFR, there is a plausible mechanistic link between its activity in leukemia (kinase inhibition) and the growth signal that drives DFSP. The very high TxGNN score (0.9931) is consistent with this biology.

An important caveat: the single supporting publication is a 2018 review of small-molecule PDGFR inhibitors in neoplastic disorders. It appears to centre on imatinib, the established PDGFR inhibitor for this disease, and is not nilotinib-specific clinical evidence. The mechanism described here is inferred from the drug class, not from the data provided.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29408302](https://pubmed.ncbi.nlm.nih.gov/29408302/) | 2018 | Review | Pharmacological Research | Review of small-molecule PDGFR inhibitors in neoplastic disorders, covering the PDGF family and PDGFR signalling; likely focused on imatinib rather than nilotinib |

<!-- review:begin in-lt-20261225-nilotinib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Nilotinib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05456191](https://clinicaltrials.gov/study/NCT05456191) | A Study to Investigate Tolerability and Efficacy of Asciminib (Oral) Versus Nilotinib (Oral) in Adult Participants (≥18 Years of Age) With Newly Diagn… | Phase 3 | Active Not Recruiting | 568 | Novartis Investigative Site | 2022-11-21 – 2031-07-07 |
| [NCT01254188](https://clinicaltrials.gov/study/NCT01254188) | Safety and Efficacy of Nilotinib in Newly Diagnosed Chronic Myeloid Leukemia Patients | Phase 3 | Completed | 421 | Novartis Investigative Site | 2011-04 – 2014-11 |
| [NCT04971226](https://clinicaltrials.gov/study/NCT04971226) | A Study of Oral Asciminib Versus Other TKIs in Adult Patients With Newly Diagnosed Ph+ CML-CP | Phase 3 | Active Not Recruiting | 405 | Novartis Investigative Site | 2021-10-06 – 2031-01-18 |
| [NCT00802841](https://clinicaltrials.gov/study/NCT00802841) | Randomized Phase Lll Study of Imatinib Dose Optimization vs Nilotinib in CML Patients With Suboptimal Response to Imatinib | Phase 3 | Completed | 191 | Novartis Investigative Site | 2009-05 – 2014-07 |
| [NCT07138378](https://clinicaltrials.gov/study/NCT07138378) | A Bioavailability Study of Nilotinib in Healthy, Adult, Human Subjects Under Fasted Conditions. | Phase 1 | Completed | 128 | QPS Bioserve India Pvt Limited | 2024-11-15 – 2024-12-15 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-nilotinib-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 215851 | Tasigna 200mg Capsule | Strip of 4 capsules | Valid |
| 216456 | Tasigna 150mg Capsule | Strip of 4 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, nilotinib is recorded as oral capsules (Tasigna). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-nilotinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both licences are held by Novartis India Ltd and are currently valid. Both are oral single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-nilotinib-1 -->

<!-- review:begin in-lf-20261225-nilotinib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Nilotinib the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 4 capsules | 2 |
| Strength (first ingredient only, as recorded) | Nilotinib (150mg) | 1 |
| Strength (first ingredient only, as recorded) | Nilotinib (200mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-nilotinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions (the knowledge graph lists neutropenia, thrombocytopenia and anemia as contraindicated conditions, suggesting haematological risk) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | CBC, liver function, electrolytes (potassium, magnesium), blood glucose, ECG for QT interval |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Contraindicated or high-caution conditions (from the knowledge graph, not label text)**:
  - Cardiovascular: long QT syndrome (including familial), torsades de pointes, hypertension
  - Liver, biliary and pancreatic: liver disease, gallbladder disease, hyperbilirubinemia (including Gilbert syndrome), pancreatitis
  - Blood: thrombocytopenia, neutropenia, agranulocytosis, anemia
  - Metabolic: hyperglycemia, diabetes mellitus, diabetic ketoacidosis, potassium deficiency, hypophosphatemia, hypercalcemia, nephrocalcinosis, phosphorus metabolism disorders
- **Drug Interactions**: 637 interactions were identified in total. Major-level examples include:
  - Dexamethasone
  - Clarithromycin
  - Picosulfuric acid
  - Polyethylene glycol (3350 with electrolytes)

  Moderate-level examples include acid-suppressing drugs (famotidine, ranitidine, rabeprazole, omeprazole, cimetidine), corticosteroids (hydrocortisone, triamcinolone, betamethasone, budesonide), pioglitazone, loperamide, bupropion, aprepitant, bisacodyl and saxagliptin.

Package insert warnings and contraindications were not available. Please refer to the package insert for authoritative safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The PDGFR-driven biology of DFSP gives a plausible mechanistic link and the TxGNN score is high. However, there are no registered clinical trials and no nilotinib-specific literature; the only supporting item is a general review that appears to focus on imatinib. The established PDGFR inhibitor for this disease already exists, and nilotinib's safety profile includes significant QT, metabolic and haematological concerns.

**To proceed, the following is needed:**
- Nilotinib-specific evidence in DFSP (case series, phase 2 data, or preclinical studies in COL1A1-PDGFB models)
- Comparative rationale against imatinib, including imatinib-resistant or intolerant patients
- Mechanism of action data (MOA) confirmed from a primary source
- Package insert warnings and contraindications for the India-marketed Tasigna products, plus their approved indication text
- A safety plan covering QT monitoring, and review of the major drug interactions listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data for nilotinib is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cavhanza (nilotinib) prescribing information, Cycle Pharmaceuticals Ltd](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=98b197ea-bca4-427e-8737-97f70a3262bc) |
| 2026-12-01 | "Both licences are held by Novartis India Ltd and are currently valid. Both are oral single" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

