---
layout: default
title: Nefopam
parent: Model Prediction Only (L5)
nav_order: 584
evidence_level: L5
indication_count: 10
monitor_inn: "Nefopam"
predicted_indications: ["immature cataract", "mature cataract", "craniostenosis cataract", "diabetes mellitus type 2 associated cataract", "tetanic cataract", "cortical cataract", "nuclear senile cataract", "senile cataract", "diabetic cataract", "lumbar spinal stenosis"]
last_modified_at: 2026-11-24
description: "Nefopam: predicted new indication Immature cataract (evidence level L5). Approved use: Not stated in the licence records (analgesic drug class)"
---

# Nefopam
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

## Nefopam: From Pain Relief (Analgesia) to Immature Cataract
{: .text-alpha }

## One-Sentence Summary

Nefopam is a centrally acting, non-opioid analgesic that is currently marketed in India as tablets and an injection. The TxGNN model predicts it may be effective for **immature cataract**, but there are **0 clinical trials** and **0 publications** for this disease, so the prediction rests on the model score alone. A separate prediction in the same list, lumbar spinal stenosis, has some supporting literature and is covered below.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence records (analgesic drug class) |
| Predicted New Indication | Immature cataract |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Detailed mechanism-of-action data is not available in a structured form. Based on the compiled information, nefopam inhibits serotonin, norepinephrine and dopamine reuptake and modulates voltage-gated sodium and calcium channels. These actions fit pain relief.

No mechanistic link to lens opacification has been established. The score of 0.9998 comes from the TxGNN model (deep learning) and is shared by most cataract subtypes in the list (immature, mature, craniostenosis, type 2 diabetes-associated, tetanic, cortical, nuclear senile and senile cataract). Diabetic cataract scores 0.9997. This pattern may reflect similarities the model learned between related diseases, not biological evidence. The prediction should be treated as a hypothesis without supporting evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## Another Prediction with Literature: Lumbar Spinal Stenosis

Lumbar spinal stenosis (TxGNN score 0.9997) is the only predicted indication in this list with published studies. The studies concern pain control around spine surgery, not treatment of the disease itself, and nefopam is already an analgesic. No registered clinical trials were provided. The evidence level is set conservatively at L3, and the recommendation is "Research Question".

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38068520](https://pubmed.ncbi.nlm.nih.gov/38068520/) | 2023 | Randomized, double-blind study | J Clin Med | 73 patients having spine surgery for lumbar spinal stenosis received nefopam 20 mg or saline. The study looked at dysesthesia, postoperative pain and satisfaction. |
| [41937571](https://pubmed.ncbi.nlm.nih.gov/41937571/) | 2026 | Randomized, double-blind, placebo-controlled trial | Asian Spine J | Opioid-sparing effect of postoperative continuous intravenous nefopam in multilevel degenerative lumbar spinal fusion. |
| [31166320](https://pubmed.ncbi.nlm.nih.gov/31166320/) | 2019 | Clinical study or review (design to be confirmed) | Zh Vopr Neirokhir Im N N Burdenko | Compared multimodal analgesia regimens during spinal stenosis surgery and their effect on the rate of failed back surgery syndrome. |
| [25535527](https://pubmed.ncbi.nlm.nih.gov/25535527/) | 2014 | Case report | J Korean Neurosurg Soc | Status epilepticus after nefopam in a 71-year-old man admitted for lumbar spinal stenosis surgery. |

---

<!-- review:begin in-lt-20261225-nefopam-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Nefopam is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05129137](https://clinicaltrials.gov/study/NCT05129137) | Pharmacokinetic Study of a Fixed Dose Combination Nefopam Hydrochloride (30 mg) / Paracetamol (500 mg) | Phase 1 | Completed | 32 | Accutest Research Laboratories | 2021-11-29 – 2021-12-27 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-nefopam-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 150449 | Nefodol Tablet | Strip of 10 tablets | Valid |
| 150485 | Nefosar Tablet | Strip of 10 tablets | Valid |
| 151496 | Nefosar 20mg Injection | Ampoule of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, nefopam is recorded as oral tablets and an injection. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records do not include approved indication text.

<!-- review:begin in-lic-20261106-nefopam-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are valid single-ingredient products, available in oral and injectable forms." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-nefopam-1 -->

---

<!-- review:begin in-lf-20261225-nefopam-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Nefopam the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | ampoule of 1 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Nefopam (30mg) | 2 |
| Strength (first ingredient only, as recorded) | Nefopam (20mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-nefopam-1 -->

## Safety Considerations

- **Seizure risk:** A published case report describes status epilepticus after nefopam (PMID 25535527). Seizure-risk guardrails would be needed in any further development.
- No drug interactions were found in the queried data, and no disease contraindications were recorded in the knowledge graph.

For other safety information, please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The immature cataract prediction has no clinical trials and no publications, and no plausible mechanism links nefopam to lens opacity. The identical score across the cataract cluster points to a model artifact. The evidence level is L5.

**To proceed, the following is needed:**
- Mechanistic or preclinical evidence linking nefopam to lens biology, before any further work on the cataract predictions
- The package insert warnings and contraindications from the India licence documents
- The approved indication text for the three licences
- If the lumbar spinal stenosis question is pursued, confirmation of the study designs and a review of seizure-risk safety

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

