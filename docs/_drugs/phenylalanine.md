---
layout: default
title: Phenylalanine
parent: Moderate Evidence (L3-L4)
nav_order: 664
evidence_level: L4
indication_count: 2
last_modified_at: 2026-11-24
description: "Phenylalanine: predicted new indication Sclerosing cholangitis (evidence level L4). Approved use: Not available"
monitor_inn: "Phenylalanine"
predicted_indications: ["sclerosing cholangitis", "congenital prothrombin deficiency"]
---

# Phenylalanine
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **2** 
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

## Phenylalanine: From an Unspecified Original Indication to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Phenylalanine is an essential aromatic amino acid, listed in the Indian Medicine Dataset as an oral tablet (Melaroc Tablet), but no approved indication is recorded for it in the data compiled for this report.
The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but there are **0 clinical trials** and only **3 indirect publications** (none showing a therapeutic effect), so this is a computational hypothesis only.

<!-- review:begin in-lic-20261201s-phenylalanine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Phenylalanine is an essential aromatic amino acid, marketed in India as a single-ingredient oral tablet, but no approved indication is recorded for it in the data compiled for this report." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-phenylalanine-1 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not available (the approved indication text on the registration is blank) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9943 |
| Evidence Level | L4 (indirect metabolic/biomarker literature only; no studies of phenylalanine as a treatment) |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Phenylalanine is an essential amino acid and a precursor of tyrosine, but the data compiled for this report provide no established pathway linking it to sclerosing cholangitis, and no approved original indication to compare against.

The only related literature is indirect. A 2005 cohort study examined plasma tyrosine (a phenylalanine metabolite) and fatigue in primary biliary cirrhosis and primary sclerosing cholangitis. It suggests altered aromatic amino acid metabolism in cholestatic liver disease, but it does not show that giving phenylalanine helps. A 2020 serum metabolomics study in cholangiocarcinoma, a related biliary condition, treats amino acids as disease biomarkers, not treatments. A 1990 paper concerns a different compound (the chemotactic peptide formyl-methionyl-leucyl-phenylalanine) and is not evidence for phenylalanine as a drug.

The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; it is not supported by clinical evidence.

A second prediction, **congenital prothrombin deficiency** (score 0.9926), has no trials or literature at all. Congenital prothrombin deficiency is a factor II coagulation deficiency, and phenylalanine is not known to correct it. It is treated as a hypothesis only (Evidence Level L5, Hold).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15790420](https://pubmed.ncbi.nlm.nih.gov/15790420/) | 2005 | Cohort | BMC Gastroenterology | Examined the relation between plasma tyrosine and fatigue in primary biliary cirrhosis and primary sclerosing cholangitis; identifies amino acid abnormalities but no treatment effect |
| [32025163](https://pubmed.ncbi.nlm.nih.gov/32025163/) | 2020 | Cohort | Journal of Clinical and Experimental Hepatology | Serum metabolomic profiling in cholangiocarcinoma versus benign hepatobiliary disease, searching for biomarkers |
| [2103382](https://pubmed.ncbi.nlm.nih.gov/2103382/) | 1990 | Laboratory assay | Journal of Gastroenterology and Hepatology | Radio-immunoassay of a bacterial chemotactic peptide showing enterohepatic circulation; a different compound, not direct evidence |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 135152 | Melaroc Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-phenylalanine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Phenylalanine the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 1 |
| Strength (first ingredient only, as recorded) | Phenylalanine (300mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-phenylalanine-1 -->

## Safety Considerations

- **Disease contraindications flagged in the knowledge graph** (these come from drug-disease relationship data, not from product label text):
  - Kidney and urinary: kidney disease, chronic kidney disease, chronic renal failure syndrome, end stage renal failure, nephrolithiasis, nephrolithiasis susceptibility caused by SLC26A1, nephrocalcinosis, acute urate nephropathy, pyoureter
  - Calcium and phosphorus: hypercalcemia disease, humoral hypercalcemia of malignancy, phosphorus metabolism disease, sarcoidosis
  - Cardiac: heart disease, cardiovascular disease, ventricular fibrillation, digitalis poisoning
  - Phenylalanine metabolism: phenylketonuria, disorder of phenylalanine metabolism

Phenylketonuria and other phenylalanine metabolism disorders are the most directly relevant, since they involve impaired handling of this very amino acid. For other safety information, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for sclerosing cholangitis rests on a high model score and indirect metabolic literature, with no clinical trials and no demonstrated therapeutic mechanism. The second prediction (congenital prothrombin deficiency) has no supporting evidence at all. The long list of knowledge-graph contraindications, including renal and cardiac disease, adds caution.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indication for the Indian product (Melaroc Tablet), which are currently missing
- Mechanism of action data (for example, from DrugBank) to assess any biological link to cholestatic biliary disease
- Preclinical or mechanistic studies testing phenylalanine or its metabolites in sclerosing cholangitis models
- Evaluation of route and formulation suitability (currently only an oral tablet is registered)
- A safety review of the knowledge-graph contraindications, especially renal, cardiac and phenylalanine-metabolism disorders, for the likely patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Phenylalanine is an essential aromatic amino acid, marketed in India as a single-ingredien" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

