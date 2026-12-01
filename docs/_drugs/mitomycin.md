---
layout: default
title: Mitomycin
parent: Model Prediction Only (L5)
nav_order: 561
evidence_level: L5
indication_count: 7
monitor_inn: "Mitomycin"
predicted_indications: ["osteoclastic giant cell tumor of pancreas", "solid pseudopapillary carcinoma of pancreas", "pancreatic carcinoma with mixed differentiation", "mixed ductal-endocrine carcinoma of pancreas", "undifferentiated pancreatic carcinoma", "pancreatic intraductal papillary-mucinous neoplasm", "pancreatic acinar cell cystadenocarcinoma"]
last_modified_at: 2026-11-24
description: "Mitomycin: predicted new indication Osteoclastic giant cell tumor of pancreas (evidence level L5). In India: 16 listed products (16 not discontinued)"
---

# Mitomycin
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

## Mitomycin: Osteoclastic giant cell tumor of pancreas
{: .text-alpha }

## One-Sentence Summary

Mitomycin is a cytotoxic anticancer injection whose original indication, as recorded in the knowledge graph, is pancreatic adenocarcinoma.
The TxGNN model predicts it may be effective for **osteoclastic giant cell tumor of the pancreas**, but there are **0 clinical trials** and **0 publications** directly studying this disease, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Osteoclastic giant cell tumor of pancreas |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (16 of 16) – CDSCO approval status is not included in this data |
| Number of Listed Products | 16 (valid: 16) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for mitomycin: "Mitomycin selectively inhibits the synthesis of deoxyribonucleic acid (DNA). The guanine and cytosine content correlates with the degree of mitomycin-induced cross-linking. At high concentrations of the drug, cellular RNA and protein synthesis are also suppressed." ([DailyMed: Mutamycin (mitomycin) prescribing information, Accord BioPharma Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbf0f6ba-3a53-4791-9a85-5c6b271eeb8e), label version 2025-03-12; accessed 2026-11-19.) Based on general knowledge, mitomycin is a DNA cross-linking cytotoxic agent. Its use in pancreatic adenocarcinoma is recorded in the knowledge graph, and mechanistically it may be applicable to other pancreatic exocrine tumours.

The predicted disease is a rare pancreatic tumour variant. The model's link appears to come from shared pancreatic tumour biology and from the recorded adenocarcinoma relation. No trial or publication addresses this tumour directly, so the link remains unverified.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the predicted disease.

Some other pancreatic tumour terms in the prediction list have only indirect papers, such as a 2005 case report of pseudomyxoma peritonei with an intraductal papillary mucinous neoplasm (PMID 15983445). None of them studies osteoclastic giant cell tumor of the pancreas, so they do not raise its evidence level.

## India Market Information

In the Indian Medicine Dataset, mitomycin is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records contain no approved-indication text.

<!-- review:begin in-lic-20261201s-mitomycin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 16 valid single-ingredient registrations, all injections." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-mitomycin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 49707 | Citomycin 2mg Injection | Vial of 1 Injection | Valid |
| 126302 | Lyomit 10mg Injection | Vial of 1 Injection | Valid |
| 134700 | Mitomycin C 40mg Injection | Vial of 1 Injection | Valid |
| 134842 | Mitomycin C 10mg Injection | Vial of 10 ml Injection | Valid |
| 135703 | Mitomycin C 2mg Injection | Vial of 2 ml Injection | Valid |
| 135810 | Mitomycin 40mg Injection | Vial of 1 Injection | Valid |
| 135815 | Mitomycin 10mg Injection | Vial of 1 Injection | Valid |
| 138509 | Mito 10mg Injection | Vial of 1 Injection | Valid |
| 139435 | Mitomycin 2 Injection | Vial of 1 Injection | Valid |
| 140054 | Mitocin 10mg Injection | Vial of 1 Injection | Valid |
| 142920 | Mito 2mg Injection | Vial of 1 Injection | Valid |
| 145541 | Mitodus 10mg Injection | Vial of 1 Injection | Valid |
| 168193 | Oncocin 10mg Injection | Vial of 1 Injection | Valid |
| 169619 | Oncocin 2mg Injection | Vial of 1 Injection | Valid |
| 238035 | Vesimycin 10mg Injection | Vial of 1 Injection | Valid |
| 238739 | Vesimycin 2mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (DNA cross-linking agent) |
| Myelosuppression Risk | High (the knowledge graph records thrombocytopenia, leukopenia and anaemia as contraindication-related conditions) |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with platelets, renal function, signs of haemolytic-uremic syndrome, cardiac status |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindication-related conditions (knowledge graph, not label text):** kidney disease, thrombocytopenia, blood coagulation disease, anaemia, leukopenia, hemolytic-uremic syndrome, congestive heart failure, heart failure, stomatitis, and pyoureter.
- **Drug Interactions:** 193 interactions are recorded. Major-level ones among those listed include deferiprone and samarium (153Sm) lexidronam. Moderate-level ones include palifermin, strontium chloride Sr-89 and fostamatinib. Many others have an unclassified severity, including warfarin, dexamethasone and prednisone.

Please refer to the package insert for full warnings and contraindications, as label text was not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has a very high model score but no trial or publication that studies this disease. That puts it at evidence level L5. The drug is a toxic cytotoxic agent, and label warnings were not available for review.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indications for the Indian registrations
- Mechanism of action data
- Disease-specific literature or trial data on mitomycin in this rare tumour
- Clinical review of whether cytotoxic therapy is appropriate for this tumour type
- Route and dosing compatibility assessment

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Mutamycin (mitomycin) prescribing information, Accord BioPharma Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbf0f6ba-3a53-4791-9a85-5c6b271eeb8e) |
| 2026-12-01 | "There are 16 valid single-ingredient registrations, all injections." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

