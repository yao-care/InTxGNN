---
layout: default
title: Gemifloxacin
parent: Model Prediction Only (L5)
nav_order: 390
evidence_level: L5
indication_count: 10
monitor_inn: "Gemifloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "septicemic plague", "congenital hematological disorder", "endomyometritis"]
last_modified_at: 2026-12-01
description: "Gemifloxacin: predicted new indication Polyclonal hyperviscosity syndrome (evidence level L5). Approved use: Bacterial pneumonia"
---

# Gemifloxacin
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

## Gemifloxacin: From Bacterial Pneumonia to Polyclonal Hyperviscosity Syndrome
{: .text-alpha }

## One-Sentence Summary

Gemifloxacin is a fluoroquinolone antibacterial.
The TxGNN model predicts it may be effective for **polyclonal hyperviscosity syndrome**, but **no clinical trials and no publications** support this prediction. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bacterial pneumonia (relation recorded in the knowledge graph; the local licence records provide no indication text) |
| Predicted New Indication | Polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Number of approvals | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of gemifloxacin as: DNA gyrase inhibitor; Topoisomerase IV inhibitor ([ChEMBL CHEMBL1200621 (gemifloxacin mesylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200621), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, gemifloxacin is a fluoroquinolone that inhibits bacterial DNA gyrase and topoisomerase IV. This explains its antibacterial activity in pneumonia.

Polyclonal hyperviscosity syndrome results from raised polyclonal immunoglobulin levels and is not an infectious process. No plausible mechanistic link to an antibacterial has been identified. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so the prediction should be treated with strong caution.

Other predicted diseases in the same list show a similar pattern. Most are haematological or genetic conditions with no mechanistic rationale. Two have some antibacterial plausibility, but neither has direct evidence:
- **Septicemic plague** (L4 in the data compiled for this report, though no direct study is cited, so L5 applies under the evidence ceiling): *Yersinia pestis* is susceptible to fluoroquinolones, and other drugs in the class are used for plague. Approved alternatives already exist.
- **Endomyometritis**: limited anaerobic coverage and no gemifloxacin-specific data on uterine tissue penetration.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

Gemifloxacin is marketed in India as a single-ingredient product. Twenty licences are listed, and the list may be partial. No approved indication text is available in the licence records.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 29736 | Biogem 320mg Tablet | Strip of 5 tablets | Valid |
| 31898 | Biogem 200mg Injection | Vial of 1 Injection | Valid |
| 32541 | Biogem 1000mg Injection | Vial of 1 Injection | Valid |
| 90079 | Floxigem 320mg Tablet | Strip of 5 tablets | Valid |
| 94597 | G-Cin Tablet | Strip of 5 tablets | Valid |
| 96274 | Gemicef 320 Tablet | Strip of 5 tablets | Valid |
| 97730 | Graptor 320mg Tablet | Strip of 5 tablets | Valid |
| 98012 | Gemvis 320 Tablet | Strip of 5 tablets | Valid |
| 99000 | Gemif 320mg Tablet | Strip of 5 tablets | Valid |
| 99606 | Gemidac 320mg Tablet | Strip of 5 tablets | Valid |
| 99851 | Gemicol 320mg Tablet | Strip of 10 tablets | Valid |
| 100026 | Gex 320mg Tablet | Strip of 10 tablets | Valid |
| 100769 | Gemimac 320mg Tablet | Strip of 5 tablets | Valid |
| 101131 | Gemibid 320mg Tablet | Strip of 5 tablets | Valid |
| 101208 | Geminex 320mg Tablet | Strip of 5 tablets | Valid |
| 101579 | Gamiflox 320mg Tablet | Strip of 5 tablets | Valid |
| 101908 | Gemiwel 320mg Tablet | Strip of 10 tablets | Valid |
| 102277 | Gametop 320mg Tablet | Strip of 10 tablets | Valid |
| 120086 | Kinocin 320mg Tablet | Strip of 4 tablets | Valid |
| 183792 | Quinhext 320mg Tablet | Strip of 5 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-gemifloxacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Gemifloxacin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 5 tablets | 13 |
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | vial of 1 Injection | 2 |
| Pack and dosage form | strip of 4 tablets | 1 |
| Strength (first ingredient only, as recorded) | Gemifloxacin (320mg) | 18 |
| Strength (first ingredient only, as recorded) | Gemifloxacin (200mg) | 1 |
| Strength (first ingredient only, as recorded) | Gemifloxacin (1000mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-gemifloxacin-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** The knowledge graph links gemifloxacin to several conditions as contraindications, including long QT syndrome, torsades de pointes, epilepsy, anxiety and neurotic disorders, potassium deficiency, tendinitis, peripheral neuropathy, *Clostridium difficile* colitis, impaired renal function, and myasthenia gravis. These need confirmation against the package insert.
- **Drug Interactions:** 273 interactions were found. Major-level interactions include hydrocortisone, betamethasone, chlorpropamide and dolasetron. Moderate-level interactions include antidiabetic agents (metformin, pioglitazone, empagliflozin, dapagliflozin, canagliflozin, alogliptin, acarbose), acetylsalicylic acid, clarithromycin, famotidine, loperamide and calcium acetate.
- **Class concern:** Fluoroquinolones carry a boxed warning for peripheral neuropathy. This is a particular concern for the predicted haematological disease associated with acquired peripheral neuropathy.

Please refer to the package insert for the full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or publication studies gemifloxacin in polyclonal hyperviscosity syndrome, and no plausible mechanism links an antibacterial to this condition. The prediction rests on model score alone (L5).

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator, which are currently missing and block safety screening
- Mechanism of action data from DrugBank
- A biological rationale for the prediction, otherwise the candidate should be dropped
- If the team wants to pursue the more plausible antibacterial candidates (septicemic plague, endomyometritis), in vitro MIC data and animal model data first

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200621 (gemifloxacin mesylate): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200621) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

