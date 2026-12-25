---
layout: default
title: Lovastatin
parent: Model Prediction Only (L5)
nav_order: 506
evidence_level: L5
indication_count: 1
monitor_inn: "Lovastatin"
predicted_indications: ["cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-24
description: "Lovastatin: predicted new indication Cholesterol-ester transfer protein deficiency (evidence level L5). Approved use: Hyperlipidemia and related lipid disorders"
---

# Lovastatin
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

## Lovastatin: From Hyperlipidemia to Cholesterol-Ester Transfer Protein Deficiency
{: .text-alpha }

## One-Sentence Summary

Lovastatin is an HMG-CoA reductase inhibitor (statin) whose relations recorded in the knowledge graph centre on lipid disorders such as hyperlipidemia and atherosclerosis.
The TxGNN model predicts it may be relevant to **cholesterol-ester transfer protein (CETP) deficiency**, but there are **0 clinical trials** and **1 publication** (a preclinical animal study that does not directly address this disease), so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hyperlipidemia and related lipid disorders (relations recorded in the knowledge graph; no approved indication text is available in the local licence records) |
| Predicted New Indication | Cholesterol-ester transfer protein deficiency |
| TxGNN Prediction Score | 0.9942 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for lovastatin: "The mechanism of the LDL-lowering effect of lovastatin may involve both reduction of VLDL-C concentration, and induction of the LDL receptor, leading to reduced production and/or increased catabolism of LDL-C. Apolipoprotein B also falls during treatment with lovastatin. Lovastatin is a specific inhibitor of HMG-CoA reductase, the enzyme which catalyzes the conversion of HMG-CoA to mevalonate." ([DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34), label version 2026-11-13; accessed 2026-11-19.) Based on known information, lovastatin belongs to the statin class (HMG-CoA reductase inhibitors), which lowers LDL cholesterol.

CETP deficiency is a disorder of lipoprotein metabolism, with raised HDL cholesterol and an altered LDL particle profile. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

There is also a clinical question: CETP deficiency is usually a benign phenotype and may even be cardioprotective because of high HDL-C, so the need for treatment is unclear. The mechanistic reasoning could not be checked against curated mechanism data.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19965609](https://pubmed.ncbi.nlm.nih.gov/19965609/) | 2010 | Preclinical (animal model) | Journal of Lipid Research | Knockout of StARD4, a cholesterol transfer protein, led to modest weight reduction and minor changes in lipid metabolism in mice. It does not study lovastatin or CETP deficiency directly. |

## India Market Information

At least 20 single-ingredient lovastatin licences are recorded, and the list may be partial. No approved indication text is available in these records.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 5962 | Aztatin 10mg Tablet | Strip of 10 tablets | Valid |
| 14707 | Aztatin 20mg Tablet | Strip of 10 tablets | Valid |
| 83011 | Elstin 10mg Tablet | Strip of 10 tablets | Valid |
| 121807 | Lipistat 10mg Tablet | Strip of 10 tablets | Valid |
| 123364 | Lovex 10mg Tablet | Strip of 10 tablets | Valid |
| 124976 | Lochol 20mg Tablet | Strip of 10 tablets | Valid |
| 125084 | Lipistat 20mg Tablet | Strip of 10 tablets | Valid |
| 125462 | Lotin 10mg Tablet | Strip of 10 tablets | Valid |
| 126578 | Lova 10mg Tablet | Strip of 10 tablets | Valid |
| 126892 | Lovacard 20mg Tablet | Strip of 10 tablets | Valid |
| 127498 | Lovex 20mg Tablet | Strip of 10 tablets | Valid |
| 128055 | Lotin 20mg Tablet | Strip of 10 tablets | Valid |
| 128354 | Lovastrol 20mg Tablet | Strip of 10 tablets | Valid |
| 128400 | Lestric 10mg Tablet | Strip of 10 tablets | Valid |
| 130294 | Lovadac 10mg Tablet | Strip of 10 tablets | Valid |
| 130886 | Lova 20mg Tablet | Strip of 10 tablets | Valid |
| 186548 | Rovacor 20mg Tablet | Strip of 10 tablets | Valid |
| 189889 | Rovacor 10mg Tablet | Strip of 10 tablets | Valid |
| 199865 | Statin 10mg Tablet | Strip of 10 tablets | Valid |
| 200936 | Statin 20mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-lovastatin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lovastatin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Lovastatin (10mg) | 10 |
| Strength (first ingredient only, as recorded) | Lovastatin (20mg) | 10 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lovastatin-1 -->

## Safety Considerations

- **Contraindications recorded in the knowledge graph (not label text):** liver disease, gallbladder disease, thrombocytopenia, hyperglycemia, peptic ulcer disease, myopathy and other muscle diseases, rhabdomyolysis, diabetes mellitus, diabetic ketoacidosis, gout, blood coagulation disease, acute coronary syndrome, coronary artery disease, myocardial infarction, and others.
- **Drug interactions:** 247 interactions were found in total. Notable ones:
  - Major: clarithromycin.
  - Moderate: aprepitant, omeprazole, metronidazole, cimetidine, esomeprazole, lansoprazole, pantoprazole, clotrimazole, miconazole, rosuvastatin, simvastatin, tinidazole, troglitazone, naltrexone, eluxadoline, pectin.
  - Minor: exenatide.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but it is a model output only. No clinical trial or publication directly studies lovastatin in CETP deficiency, so the evidence level is L5. CETP deficiency is often benign, so a treatment need is unclear. Several knowledge-graph contraindications and a major interaction (clarithromycin) also call for caution.

**To proceed, the following is needed:**
- Clarify whether CETP deficiency has an unmet therapeutic need that a statin would address.
- Obtain lovastatin mechanism of action data and check the mechanistic link to CETP deficiency.
- Obtain the package insert warnings and contraindications from the licence holders in India.
- Run a targeted search for studies of statins in CETP deficiency or related genetic HDL disorders.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: lovastatin prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ac86821f-d741-4ab1-bd03-ce8797dd4f34) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

