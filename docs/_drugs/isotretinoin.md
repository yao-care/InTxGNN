---
layout: default
title: Isotretinoin
parent: Model Prediction Only (L5)
nav_order: 454
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Isotretinoin"
predicted_indications: ["malignant hypertensive renal disease"]
description: "Isotretinoin: predicted new indication Malignant hypertensive renal disease (evidence level L5). In India: at least 20 listed products"
---

# Isotretinoin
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

## Isotretinoin: Malignant hypertensive renal disease
{: .text-alpha }

## One-Sentence Summary

This listing conflicts with its known clinical use in severe recalcitrant nodular acne and may be a data-mapping artifact.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Malignant hypertensive renal disease |
| TxGNN Prediction Score | 0.9901 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for isotretinoin: "The exact mechanism of action of Zenatane in the treatment of severe recalcitrant nodular acne in nonpregnant patients 12 years of age and older with multiple inflammatory nodules with a diameter of 5 mm or greater who are unresponsive to conventional therapy, including systemic antibiotics is unknown. Isotretinoin, a retinoid, inhibits sebaceous gland function and keratinization." ([DailyMed: Zenatane (isotretinoin) prescribing information, Dr. Reddy's Laboratories Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=27b3cf26-f22e-5b70-1c24-009933b7c6ee), label version 2026-09-20; accessed 2026-11-19.) Isotretinoin is a retinoid. Retinoid signalling has been studied in vascular and renal biology, but this is a hypothesis and not established evidence for treating malignant renovascular hypertension.

A second prediction, malignant hypertensive renal disease, has an identical score (0.9901).

Overall, no supported mechanistic link exists between isotretinoin and malignant renovascular hypertension. The high score should be read as a model output only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. None of them has approved indication text on file.

<!-- review:begin in-lic-20261201p-isotretinoin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations are on record." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-isotretinoin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 3579 | Aknea 20 Softgel Capsule | Strip of 10 soft gelatin capsules | Valid |
| 19173 | Acnedoq 20 Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 97044 | Gloret 10mg Tablet | Strip of 10 tablets | Valid |
| 107873 | Isac 20mg Capsule | Strip of 10 capsules | Valid |
| 108117 | I Deriva 20mg Capsule | Strip of 10 capsules | Valid |
| 108542 | Isorec 20mg Capsule | Strip of 10 capsules | Valid |
| 108665 | Isopic 20mg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 108730 | Isofair 20mg Capsule | Strip of 10 capsules | Valid |
| 108861 | Ista 10 Capsule | Strip of 10 capsules | Valid |
| 109371 | Isogud 20mg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 109482 | Isina 20mg Capsule | Strip of 10 capsules | Valid |
| 109591 | Isozit 20mg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 110274 | I New 10mg Capsule | Strip of 10 capsules | Valid |
| 110769 | Isomove 10mg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 139574 | Mavtron 10mg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 174774 | Pinoin 20mg Capsule | Strip of 10 capsules | Valid |
| 175168 | Perato 20mg Capsule | Strip of 10 capsules | Valid |
| 186579 | Risotin 20mg Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 200705 | Sotret NF 24mg Capsule | Strip of 10 soft gelatin capsules | Valid |
| 241821 | Wontret 20mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral forms (tablets and capsules).

---

## Safety Considerations

- **Contraindications recorded in the knowledge graph** (graph relationships, not label text):
  - Psychiatric: anxiety disorder, neurotic disorder, dysthymic disorder, psychotic disorder, schizophreniform disorder, schizoaffective disorder, mental disorder
  - Liver, kidney and pancreas: liver disease, kidney disease, pancreatitis, gallbladder disease, pyoureter
  - Metabolic and bone: diabetes mellitus, diabetic ketoacidosis, potassium deficiency disease, hyperuricemia, osteoporosis, postmenopausal osteoporosis
  - Immune, blood and vascular: inflammatory bowel disease, systemic lupus erythematosus (including paediatric), neutropenia, agranulocytosis, hypotensive disorder
  - Angioedema (all types): acquired, hereditary, hereditary with C1Inh deficiency, non-histaminic, and RAAS-blocker-induced
- **Known safety concerns** (from the repurposing assessment): teratogenicity (boxed warning, iPLEDGE REMS), hypertriglyceridaemia and hepatotoxicity. In a kidney-related hypertensive condition, isotretinoin may worsen the dyslipidaemia that is common in kidney disease.
- **Drug Interactions**: 98 interactions are recorded. The Major-level ones among those listed are:
  - Doxycycline
  - Minocycline
  - Tetracycline
  - Vitamin A

  Moderate-level interactions include:
  - Corticosteroids (betamethasone, budesonide, dexamethasone, hydrocortisone, prednisolone, prednisone, triamcinolone)
  - Warfarin and dicoumarol
  - Naltrexone
  - Ethanol
  - Ivacaftor and lumacaftor
  - Nitisinone
  - Fostamatinib
  - Abametapir (topical)

Package insert warnings and contraindications could not be obtained for this report. Please refer to the package insert for label safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has only model-based support (L5), with no clinical trials and no literature. The drug's known safety profile (teratogenicity, lipid elevation, hepatotoxicity, many interactions) is unfavourable for a severe hypertensive condition.

**To proceed, the following is needed:**
- Verification of the original indication mapping (isotretinoin's known use is acne)
- Mechanism of action data (for example from DrugBank) to assess any link between retinoid signalling and renovascular or hypertensive renal disease
- Package insert warnings and contraindications from Indian sources, to allow safety screening
- Preclinical or clinical evidence that retinoids affect malignant renovascular hypertension
- A benefit-risk analysis covering teratogenicity, lipid effects and liver and kidney safety in this patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Zenatane (isotretinoin) prescribing information, Dr. Reddy's Laboratories Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=27b3cf26-f22e-5b70-1c24-009933b7c6ee) |
| 2026-12-01 | "Twenty valid single-ingredient registrations are on record." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

