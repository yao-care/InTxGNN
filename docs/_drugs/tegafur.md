---
layout: default
title: Tegafur
parent: Model Prediction Only (L5)
nav_order: 809
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Tegafur"
predicted_indications: ["cecum villous adenoma", "cecum neuroendocrine tumor G1", "lipoma of colon", "cecal disease", "colon leiomyoma", "benign neoplasm of cecum", "colonic lymphangioma", "cavernous hemangioma of colon"]
description: "Tegafur: predicted new indication Cecum villous adenoma (evidence level L5). In India: 3 listed products (3 not discontinued)"
---

# Tegafur
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Tegafur: Cecum villous adenoma
{: .text-alpha }

## One-Sentence Summary

Tegafur is an oral fluoropyrimidine prodrug that the body converts to the antimetabolite 5-fluorouracil (5-FU), and it is used in cancer treatment.
The TxGNN model predicts it may be effective for **cecum villous adenoma**, but **no clinical trials and no publications** currently support this prediction.
The prediction rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cecum villous adenoma |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of tegafur as: RNA inhibitor; Thymidylate synthase inhibitor; DNA inhibitor ([ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883), CC BY-SA 3.0; accessed 2026-11-19.) Based on its known drug class, tegafur is a prodrug of 5-FU. Once converted, 5-FU interferes with DNA synthesis in rapidly dividing cells, which is the basis of its use against malignant tumours.

The predicted condition is a villous adenoma of the cecum, a benign precursor lesion of the large bowel. A model may score it highly because it sits close to other bowel diseases that are treated with fluoropyrimidines. That is a statistical association, not evidence that the drug works here.

Mechanistically, the rationale is weak. Villous adenomas are normally managed by endoscopic or surgical removal, not by chemotherapy. An antimetabolite given to treat a benign lesion would expose patients to toxicity with no established benefit. The high score (0.9986) should therefore be read as a hypothesis for further review, not as a treatment recommendation.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin in-lt-20261225-tegafur-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tegafur is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06109779](https://clinicaltrials.gov/study/NCT06109779) | Rilvegostomig + Chemotherapy as Adjuvant Therapy for Biliary Tract Cancer After Resection (ARTEMIDE-Biliary01) | Phase 3 | Active Not Recruiting | 760 | Research Site | 2023-12-04 – 2030-05-03 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tegafur-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 122146 | Luporal Capsule | Strip of 10 capsules | Valid |
| 217926 | Tegafi 100mg/224mg Capsule | Strip of 14 capsules | Valid |
| 232025 | Uratuf 100mg/224mg Capsule | Strip of 14 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, tegafur is recorded as oral capsules. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-tegafur-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are currently valid, and all are for oral capsule products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-tegafur-1 -->

---

<!-- review:begin in-lf-20261225-tegafur-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tegafur the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 14 capsules | 2 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Strength (first ingredient only, as recorded) | Tegafur (100mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tegafur-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (fluoropyrimidine class) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count, liver and renal function (standard monitoring for fluoropyrimidines; confirm against the package insert) |
| Handling Protection | Follow cytotoxic drug handling regulations |

---

## Safety Considerations

Please refer to the package insert for safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score (0.9986) but no supporting clinical trials or publications, so the evidence level is L5. The target condition is a benign lesion normally treated by removal, which makes the case for systemic chemotherapy weak.

**To proceed, the following is needed:**
- Any clinical or observational study that directly examines tegafur in cecum villous adenoma
- A clear clinical justification for using chemotherapy rather than endoscopic or surgical management in a benign lesion
- Detailed mechanism-of-action data
- Package insert safety information (warnings and contraindications) for the marketed products
- A benefit-risk assessment of cytotoxic exposure in a non-malignant population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for tegafur is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL20883 (tegafur): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL20883) |
| 2026-12-01 | "All three licences are currently valid, and all are for oral capsule products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

