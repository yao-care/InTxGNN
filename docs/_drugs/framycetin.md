---
layout: default
title: Framycetin
parent: Model Prediction Only (L5)
nav_order: 383
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Framycetin: predicted new indication Sclerosing cholangitis (evidence level L5). Approved use: Not stated in the available license records (marketed as topical crea…"
monitor_inn: "Framycetin"
predicted_indications: ["sclerosing cholangitis", "urinary tract infection (disease)", "congenital prothrombin deficiency", "Ureaplasma urethritis", "gonococcal urethritis", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis"]
---

# Framycetin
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

## Framycetin: From Topical Antibacterial Use to Sclerosing Cholangitis
{: .text-alpha }

## One-Sentence Summary

Framycetin is an aminoglycoside antibiotic, marketed in India mainly as topical skin creams and a medicated bandage.
The TxGNN model predicts it may be effective for **sclerosing cholangitis**, but there are currently **0 clinical trials** and **0 publications** supporting this direction.
This is a model prediction only and should not be read as clinical support.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available license records (marketed as topical cream and bandage products) |
| Predicted New Indication | Sclerosing cholangitis |
| TxGNN Prediction Score | 0.9966 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, framycetin is an aminoglycoside antibiotic with poor systemic absorption. Aminoglycosides act on the bacterial 30S ribosome and have broad Gram-negative activity.

The proposed link to sclerosing cholangitis is the gut-liver axis. Primary sclerosing cholangitis is hypothesised to involve gut microbiome changes and bile-acid-related inflammation. A gut-restricted antibiotic could theoretically modulate these. However, aminoglycosides have no established role in this disease; oral vancomycin is the antibiotic most studied. The high TxGNN score is therefore not clinical support.

**Other predicted indications (all L5, all Hold):**

| Rank | Predicted Indication | Score | Assessment |
|---|---|---|---|
| 2 | Urinary tract infection | 0.9942 | Biologically plausible (Gram-negative activity, renal excretion), but framycetin is mainly used topically or orally. Systemic use is limited by nephrotoxicity and ototoxicity. Gentamicin and amikacin are better characterised. |
| 3 | Congenital prothrombin deficiency | 0.9941 | No plausible mechanism. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Oral antibiotics may reduce vitamin K-producing gut flora and worsen coagulopathy, so this is more a safety concern. |
| 4 | Gonococcal urethritis | 0.9928 | Class-level plausibility, but guidelines rely on ceftriaxone-based regimens. |
| 5 | Ureaplasma urethritis | 0.9928 | Ureaplasma is usually treated with tetracyclines or macrolides. Aminoglycoside activity against mycoplasmas is inconsistent. |
| 6 | Uterine inflammatory disease | 0.9918 | Aminoglycosides (usually gentamicin plus clindamycin) are used in endometritis regimens, but there is no framycetin-specific evidence. |
| 7 | Xanthogranulomatous pyelonephritis | 0.9918 | Antibacterial link is plausible, but nephrotoxicity in a diseased kidney is a significant concern. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 199532 | Soframycin 1% Skin Cream | Tube of 30 gm Cream | Valid |
| 199593 | Soframycin 1% Skin Cream | Tube of 100 gm Cream | Valid |
| 200712 | Sofracen 1% Cream | Tube of 15 gm Cream | Valid |
| 201125 | Sofra Tuffle Bandage | Packet of 1 Bandage | Valid |
| 203335 | Sofraderm Cream | Tube of 15 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, framycetin is recorded as topical creams and a dressing (bandage). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-framycetin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five registrations are valid single-ingredient products, and all are topical or dressing formats." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-framycetin-1 -->

<!-- review:begin in-lf-20261225-framycetin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Framycetin the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 15 gm Cream | 2 |
| Pack and dosage form | packet of 1 Bandage | 1 |
| Pack and dosage form | tube of 30 gm Cream | 1 |
| Pack and dosage form | tube of 100 gm Cream | 1 |
| Strength (first ingredient only, as recorded) | Framycetin (1% w/w) | 3 |
| Strength (first ingredient only, as recorded) | Framycetin (NA) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-framycetin-1 -->

## Safety Considerations

- **Route mismatch:** All marketed products in India are topical creams or a bandage. The predicted indications (sclerosing cholangitis, urinary tract and genital infections, pyelonephritis) would need oral or systemic exposure, which is not currently available as a marketed form.
- **Class concerns:** Systemic aminoglycosides carry nephrotoxicity and ototoxicity risks, which are especially relevant for renal indications.
- **Coagulation:** Oral antibiotics can reduce vitamin K-producing gut flora, which is relevant to the coagulation-related prediction.

No drug interactions were found in the data compiled for this report. Please refer to the package insert for further safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All predictions are model-only (L5), with no clinical trials or literature. The top prediction, sclerosing cholangitis, has no established role for aminoglycosides. The available India products are topical only, which does not match the predicted indications.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India products
- Mechanism of action data (for example, from DrugBank)
- A systematic literature search for framycetin or oral aminoglycosides in primary sclerosing cholangitis and the gut-liver axis
- A route-compatibility assessment (an oral or gut-restricted formulation would be required)
- Preclinical or in vitro evidence before any clinical consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All five registrations are valid single-ingredient products, and all are topical or dressi" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

