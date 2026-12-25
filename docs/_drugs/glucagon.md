---
layout: default
title: Glucagon
parent: Model Prediction Only (L5)
nav_order: 395
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Glucagon"
predicted_indications: ["irritable bowel syndrome"]
description: "Glucagon: predicted new indication Irritable bowel syndrome (evidence level L5). In India: 3 listed products (3 not discontinued)"
---

# Glucagon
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

## Glucagon: Irritable bowel syndrome
{: .text-alpha }

## One-Sentence Summary

Glucagon is a pancreatic peptide hormone that raises blood glucose and relaxes gastrointestinal smooth muscle.
The TxGNN model predicts it may be useful for **irritable bowel syndrome**, but no study has tested glucagon itself in this condition.
The linked **2 clinical trials** and the published literature concern GLP-1 and GLP-1 receptor agonists, which are different drugs, so the evidence level is **L5**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Irritable bowel syndrome |
| TxGNN Prediction Score | 0.9924 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for glucagon: "Glucagon increases blood glucose concentration by activating hepatic glucagon receptors, thereby stimulating glycogen breakdown and release of glucose from the liver. Hepatic stores of glycogen are necessary for glucagon to produce an antihypoglycemic effect." ([DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84), label version 2020-09-16; accessed 2026-11-19.) Glucagon is derived from proglucagon, the same precursor that gives rise to GLP-1. Glucagon is also used clinically as a short-acting relaxant of gastrointestinal smooth muscle, for example during diagnostic imaging.

The plausible link to irritable bowel syndrome (IBS) is indirect. GLP-1 and its analogue ROSE-010 slow gastrointestinal motility and have been explored for pain during IBS attacks. Because glucagon and GLP-1 act on different receptors, these findings cannot be transferred to glucagon. The high TxGNN score is a computational prediction, not clinical evidence.

## Clinical Trial Evidence

Neither trial tested glucagon. Both studied GLP-1 pathway agents, so they offer only indirect, pathway-level support.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01056107](https://clinicaltrials.gov/study/NCT01056107) | Phase 1/2 | Completed | 52 | ROSE-010 (a GLP-1 analogue) and gastrointestinal motor function in women with constipation-predominant IBS |
| [NCT02731664](https://clinicaltrials.gov/study/NCT02731664) | Phase 1 | Completed | 12 | Native GLP-1 versus ROSE-010 on prandial stomach and small-bowel motility in humans; not an IBS population |

## Literature Evidence

None of these publications tested glucagon in IBS. Most concern GLP-1 or general IBS background.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40134805](https://pubmed.ncbi.nlm.nih.gov/40134805/) | 2025 | Systematic Review | Front Endocrinol | GLP-1 receptor agonists and IBS; GLP-1 and ROSE-010 reduce gut motility in IBS patients |
| [38997662](https://pubmed.ncbi.nlm.nih.gov/38997662/) | 2024 | Systematic Review | J Headache Pain | GLP-1 receptor agonists in headache and pain disorders |
| [35234561](https://pubmed.ncbi.nlm.nih.gov/35234561/) | 2022 | Clinical study analysis | Scand J Gastroenterol | Pain relief with ROSE-010 in IBS, cross-analysis by patient characteristics |
| [40697433](https://pubmed.ncbi.nlm.nih.gov/40697433/) | 2025 | Cohort | Ann Gastroenterol | Prescription and discontinuation of GLP-1 receptor agonists in IBS patients |
| [30444291](https://pubmed.ncbi.nlm.nih.gov/30444291/) | 2019 | Review | Exp Physiol | Role of GLP-1 in IBS pathophysiology |
| [25427821](https://pubmed.ncbi.nlm.nih.gov/25427821/) | 2015 | Review | Adv Exp Med Biol | Aerosolized GLP-1 for diabetes and IBS |
| [30023410](https://pubmed.ncbi.nlm.nih.gov/30023410/) | 2018 | Review | Cell Mol Gastroenterol Hepatol | Brain-gut-microbiome axis |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 94555 | Glucagen 1mg Injection | Vial of 1 Injection | Valid |
| 95312 | Glugon 1mg Injection | Vial of 1 Injection | Valid |
| 95915 | Glucagen 1mg Injection | Prefilled syringe of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, glucagon is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-glucagon-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three licences are valid single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-glucagon-1 -->

<!-- review:begin in-lf-20261225-glucagon-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Glucagon the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 2 |
| Pack and dosage form | prefilled syringe of 1 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Glucagon (1mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-glucagon-1 -->

## Safety Considerations

- **Drug Interactions**: 25 interactions are recorded, all graded Minor. They include warfarin and a range of beta-blockers (for example atenolol, metoprolol, propranolol, carvedilol and timolol, including ophthalmic forms).

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No study has tested glucagon in irritable bowel syndrome. The supporting trials and literature concern GLP-1 and its analogues, so the evidence level is L5 and the high TxGNN score remains an unverified computational prediction.

**To proceed, the following is needed:**
- Direct preclinical or clinical data on glucagon in IBS, such as motility or visceral pain endpoints
- Mechanism-of-action data for glucagon and a clear rationale for why a glucagon receptor effect would help IBS, as distinct from GLP-1
- Package insert warnings and contraindications for the marketed Indian products
- A review of the short duration of glucagon action and its route (injection) for a chronic condition like IBS

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for glucagon are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: glucagon prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e4be1c0e-0fe6-45a0-9229-5cde98434b84) |
| 2026-12-01 | "All three licences are valid single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

