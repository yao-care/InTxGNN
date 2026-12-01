---
layout: default
title: Alpelisib
parent: Model Prediction Only (L5)
nav_order: 38
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Alpelisib: predicted new indication Pulmonary hypertension (evidence level L5). Approved use: Not recorded in the India license data (the clinical program is HR+/H…"
monitor_inn: "Alpelisib"
predicted_indications: ["pulmonary hypertension"]
---

# Alpelisib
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

## Alpelisib: From Oncology Use (PIK3CA-Mutated Breast Cancer) to Pulmonary Hypertension
{: .text-alpha }

## One-Sentence Summary

Alpelisib is a PI3K-alpha inhibitor listed in the Indian Medicine Dataset as Pivikto 200 mg tablets. The approved indication text is not recorded in the data compiled for this report, but the drug's clinical program is in PIK3CA-mutated breast cancer.
The TxGNN model predicts it may be effective for **pulmonary hypertension**, but there are **no clinical trials** and only **1 publication** for this indication. That publication is a case report of alpelisib-induced interstitial lung disease, which is a safety signal and not support for benefit.
Evidence for this prediction is essentially model-derived.

<!-- review:begin in-lic-20261201s-alpelisib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Alpelisib is a PI3K-alpha inhibitor marketed in India as Pivikto 200 mg tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-alpelisib-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the India license data (the clinical program is HR+/HER2-, PIK3CA-mutated advanced breast cancer) |
| Predicted New Indication | Pulmonary hypertension |
| TxGNN Prediction Score | 0.9903 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for alpelisib: "Alpelisib is an inhibitor of phosphatidylinositol-3-kinase (PI3K) with inhibitory activity predominantly against PI3Kα. Gain-of-function mutations in the gene encoding the catalytic α-subunit of PI3K (PIK3CA) lead to activation of PI3Kα and Akt-signaling, cellular transformation and the generation of tumors in in vitro and in vivo models." ([DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b), label version 2026-10-28; accessed 2026-11-19.) Alpelisib is known to be a PI3K-alpha isoform inhibitor, and its clinical development has been in oncology, particularly PIK3CA-mutated breast cancer.

The biological rationale is that PI3K/AKT signaling contributes to proliferation and remodeling of pulmonary vascular smooth muscle, which is a feature of pulmonary hypertension. Inhibiting PI3K-alpha is therefore biologically plausible. This is a theoretical link only.

The only retrieved publication is a case report of alpelisib-induced interstitial lung disease in a patient with advanced breast cancer. It describes a pulmonary adverse event and does not support benefit. The high TxGNN score is not backed by clinical evidence, and the pulmonary toxicity signal raises a safety concern for this direction.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for pulmonary hypertension.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35730191](https://pubmed.ncbi.nlm.nih.gov/35730191/) | 2023 | Case report | J Oncol Pharm Pract | Alpelisib-induced interstitial lung disease in a patient with advanced breast cancer. This is an adverse event report, not evidence of benefit. |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 175328 | Pivikto 200mg Tablet | Strip of 14 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

## Cytotoxicity

Alpelisib is an anticancer drug, but it is a targeted therapy (PI3K-alpha inhibitor) and not a conventional cytotoxic agent.

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Blood glucose is a key monitoring item, because hyperglycemia is a recognized safety issue in the alpelisib clinical program. Other monitoring should follow the package insert. |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Drug Interactions**: 100 interactions were identified, and the 20 reviewed here were all rated Moderate. Many are glucose-lowering agents, including acarbose, albiglutide, alogliptin, metformin, pioglitazone, acetohexamide, canagliflozin, chlorpropamide, dapagliflozin, empagliflozin, ertugliflozin, exenatide, dulaglutide, glimepiride and glipizide. Other interacting drugs include alosetron, bupropion, dexamethasone, dronabinol and fidaxomicin.
- **Pulmonary toxicity signal**: A published case report describes alpelisib-induced interstitial lung disease, which is relevant when considering use in a pulmonary vascular condition.
- **Hyperglycemia**: Safety data from the alpelisib breast cancer trials indicate hyperglycemia is a key safety issue.

Please refer to the package insert for the full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a high model score and a plausible but unproven PI3K-related mechanism. There are no clinical trials in pulmonary hypertension, and the only retrieved publication is a pulmonary adverse event report. This raises a safety concern rather than supporting efficacy.

**To proceed, the following is needed:**
- Preclinical evidence (for example, animal models of pulmonary hypertension) showing a benefit of PI3K-alpha inhibition
- Detailed mechanism of action data
- Package insert warnings and contraindications, particularly for pulmonary toxicity and hyperglycemia
- An assessment of the interstitial lung disease risk and of interactions with the glucose-lowering drugs listed above
- The approved indication text for the India license

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Piqray (alpelisib) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b20b4e18-7a4b-4500-a08f-06c6dab0ee5b) |
| 2026-12-01 | "Alpelisib is a PI3K-alpha inhibitor marketed in India as Pivikto 200 mg tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

