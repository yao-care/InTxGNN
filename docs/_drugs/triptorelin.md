---
layout: default
title: Triptorelin
parent: Model Prediction Only (L5)
nav_order: 870
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Triptorelin"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "allergic urticaria", "familial male-limited precocious puberty", "familial isolated trichomegaly", "aromatase excess syndrome"]
description: "Triptorelin: predicted new indication Hypertrichosis (disease) (evidence level L5). In India: 6 listed products (6 not discontinued)"
---

# Triptorelin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Triptorelin: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Triptorelin is a gonadotropin-releasing hormone (GnRH) agonist that suppresses sex hormone production.
The TxGNN model predicts it may be useful for **hypertrichosis (disease)**, but **no clinical trials** and **only 1 publication** were found.
That publication is a case report of a drug side effect, not evidence that triptorelin treats the condition.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for triptorelin: "Triptorelin is a synthetic decapeptide agonist analog of gonadotropin releasing hormone (GnRH). Comparative in vitro studies showed that triptorelin was 100-fold more active than native GnRH in stimulating luteinizing hormone release from monolayers of dispersed rat pituitary cells in culture and 20-fold more active than native GnRH in displacing 125 I-GnRH from pituitary receptor sites." ([DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3), label version 2026-06-30; accessed 2026-11-19.) Triptorelin belongs to the GnRH agonist class. With continuous exposure, these drugs desensitise the pituitary and lower LH, FSH and sex-steroid levels. In theory, lowering androgen levels could matter for some hair-growth disorders.

In practice, the link to hypertrichosis is weak. Hypertrichosis is most often drug-induced or genetic, and it is not typically driven by gonadotropin-mediated androgen excess. No credible mechanism was identified by which triptorelin would treat it. The high model score most likely reflects proximity between the drug and the disease in the model's data rather than a true therapeutic signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41822646](https://pubmed.ncbi.nlm.nih.gov/41822646/) | 2026 | Case report | Cureus | Ciclosporin-induced generalised hypertrichosis in a transgender woman with psoriasis who was also taking estradiol and triptorelin. It describes a side effect of ciclosporin and does not show a benefit of triptorelin. |

<!-- review:begin in-lt-20261225-triptorelin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Triptorelin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00066703](https://clinicaltrials.gov/study/NCT00066703) | Triptorelin With Either Exemestane or Tamoxifen in Treating Premenopausal Women With Hormone-Responsive Breast Cancer | Phase 3 | Completed | 2672 | Tata Memorial Hospital | 2003-11-03 – 2024-10-23 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-triptorelin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 58621 | Decapeptyl 0.1mg Injection | Vial of 1 ml Injection | Valid |
| 59940 | Decapeptyl Depot Injection | Vial of 1 Injection | Valid |
| 174365 | Pamorelin LA 11.25mg Powder for Injection | Vial of 1 Powder for Injection | Valid |
| 175170 | Pamorelin LA 3.75mg Injection | Vial of 1 Injection | Valid |
| 175479 | Pamorelin LA 22.5mg Injection | Vial of 1 Injection | Valid |
| 222576 | Tryplog Injection | Vial of 5 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, triptorelin is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124b-triptorelin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All licences are for single-ingredient injectable products and are currently valid. A sixth valid licence (Tryplog Injection, Life Medicare & Biotech Pvt Ltd) is also on record." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-triptorelin-1 -->

<!-- review:begin in-lf-20261225-triptorelin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Triptorelin the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 3 |
| Pack and dosage form | vial of 1 Powder for Injection | 1 |
| Pack and dosage form | vial of 1 ml Injection | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Triptorelin (3.75mg) | 2 |
| Strength (first ingredient only, as recorded) | Triptorelin (22.5mg) | 1 |
| Strength (first ingredient only, as recorded) | Triptorelin (11.25mg) | 1 |
| Strength (first ingredient only, as recorded) | Triptorelin (0.1mg) | 1 |
| Strength (first ingredient only, as recorded) | Triptorelin (0.5mg/ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-triptorelin-1 -->

## Safety Considerations

- **Drug Interactions**: 262 interactions were recorded. One is rated Major: dolasetron. Many others are rated Moderate, including:
  - antidiabetic drugs (acarbose, metformin, pioglitazone, glimepiride, chlorpropamide, alogliptin, saxagliptin, canagliflozin, dapagliflozin, empagliflozin, albiglutide, dulaglutide)
  - clarithromycin
  - famotidine
  - loperamide
  - palonosetron
  - bowel-preparation and laxative agents (bisacodyl, picosulfuric acid, polyethylene glycol with electrolytes)

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting trials, and the only publication is a case report of a side effect of another drug. No plausible mechanism links GnRH agonism to treating hypertrichosis, so the evidence level is L5.

**To proceed, the following is needed:**
- A defined mechanistic hypothesis for how lowering sex hormones would affect hypertrichosis
- Controlled or observational clinical data on triptorelin in this condition
- Package insert warnings and contraindications for the marketed products
- Detailed mechanism-of-action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Trelstar (triptorelin pamoate) prescribing information, Verity Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b1b84d62-a369-a4b7-5c41-dd1f553a18f3) |
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

