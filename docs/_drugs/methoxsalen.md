---
layout: default
title: Methoxsalen
parent: Model Prediction Only (L5)
nav_order: 536
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Methoxsalen: predicted new indication Localized pagetoid reticulosis (evidence level L5). Approved use: Primary cutaneous T-cell lymphoma (including non-Hodgkin type)"
monitor_inn: "Methoxsalen"
predicted_indications: ["localized pagetoid reticulosis", "neoplasm of mature B-cells", "small intestinal Burkitt lymphoma", "thyroid gland mucosa-associated lymphoid tissue lymphoma", "small intestinal mucosa-associated lymphoid tissue lymphoma", "breast mucosa-associated lymphoid tissue lymphoma", "tonsillar lymphoma", "vulvar inverted follicular keratosis"]
---

# Methoxsalen
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Methoxsalen: From Cutaneous T-Cell Lymphoma to Localized Pagetoid Reticulosis
{: .text-alpha }

## One-Sentence Summary

Methoxsalen is a photosensitising agent (psoralen) used with UVA light (PUVA) and in extracorporeal photopheresis. It was originally used for cutaneous T-cell lymphoma and vitiligo.
The TxGNN model predicts it may be effective for **localized pagetoid reticulosis**, an indolent epidermotropic variant of cutaneous T-cell lymphoma.
Currently there are **0 clinical trials** and **0 publications** directly supporting this prediction, so the support is mechanistic and class-level inference only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Primary cutaneous T-cell lymphoma (including non-Hodgkin type); vitiligo |
| Predicted New Indication | Localized pagetoid reticulosis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of methoxsalen as: DNA inhibitor ([ChEMBL CHEMBL416 (methoxsalen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, methoxsalen is activated by UVA light and forms DNA crosslinks, which induces apoptosis in malignant epidermal T cells. Its efficacy in cutaneous T-cell lymphoma is established, and it may be mechanistically applicable to localized pagetoid reticulosis.

Localized pagetoid reticulosis (Woringer-Kolopp disease) is an indolent, epidermotropic variant of primary cutaneous T-cell lymphoma. It therefore sits very close to the original indication, and photochemotherapy acts on the same skin-homing T-cell biology.

The very high TxGNN score mainly reflects this proximity to an existing indication. It is not independent clinical evidence, and this is closer to an overlap with the original indication than a true repurposing signal.

The other nine predictions are weaker. The second-ranked prediction, indolent primary cutaneous T-cell lymphoma, has a similar rationale and one indirect reference. The remaining eight are B-cell lymphomas (including MALT lymphomas, Burkitt lymphoma, tonsillar lymphoma and a follicular lymphoma susceptibility entry) and a benign vulvar lesion. They have no plausible mechanistic link and were all rated Hold at evidence level L5. UVA-activated methoxsalen cannot reach deep or visceral disease.

## Clinical Trial Evidence

Currently no related clinical trials are registered for localized pagetoid reticulosis.

## Literature Evidence

No literature was found for localized pagetoid reticulosis. For the related second-ranked prediction, indolent primary cutaneous T-cell lymphoma, one reference is available:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23074497](https://pubmed.ncbi.nlm.nih.gov/23074497/) | 2006 | Review (health technology assessment) | Ontario Health Technology Assessment Series | Evidence-based analysis of the effectiveness, safety and cost-effectiveness of extracorporeal photopheresis in refractory erythrodermic CTCL and refractory chronic graft-versus-host disease. Indirect, secondary evidence. |

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The data compiled for this report contains no approved indication text for any of them.

<!-- review:begin in-lic-20261201p-methoxsalen-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations exist." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-methoxsalen-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 28456 | Brexlene 10mg Tablet | Strip of 10 tablets | Valid |
| 100985 | Geonocyl 10mg Tablet | Strip of 10 tablets | Valid |
| 116106 | Kuvagold 20mg Tablet | Strip of 10 tablets | Valid |
| 116698 | Kuvagold 10mg Tablet | Strip of 10 tablets | Valid |
| 117230 | Kuvadex 10mg Tablet | Strip of 10 tablets | Valid |
| 133618 | Melanocyl Tablet | Strip of 40 tablets | Valid |
| 138256 | Macsoralen Lotion | Bottle of 15 ml Solution | Valid |
| 139089 | Methofine 20mg Tablet | Strip of 10 tablets | Valid |
| 139157 | Maxlen 10mg Tablet | Strip of 20 tablets | Valid |
| 140142 | Methocard 10mg Tablet | Strip of 10 tablets | Valid |
| 140610 | Macsorlen X 10mg Tablet | Strip of 10 tablets | Valid |
| 141441 | Medlen 10mg Tablet | Strip of 10 tablets | Valid |
| 142062 | Mcyl Tablet | Strip of 10 tablets | Valid |
| 142966 | Methofine 10mg Tablet | Strip of 10 tablets | Valid |
| 144478 | Melozar 10mg Tablet | Strip of 10 tablets | Valid |
| 146758 | Meton 20mg Tablet | Strip of 10 tablets | Valid |
| 147728 | Misvic 10mg Tablet | Strip of 10 tablets | Valid |
| 201942 | Salen Capsule | Strip of 10 capsules | Valid |
| 234683 | Vitilen 10mg Tablet | Strip of 10 tablets | Valid |
| 237043 | Vitinic 10mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-methoxsalen-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Methoxsalen the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 16 |
| Pack and dosage form | bottle of 15 ml Solution | 1 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Pack and dosage form | strip of 20 tablets | 1 |
| Pack and dosage form | strip of 40 tablets | 1 |
| Strength (first ingredient only, as recorded) | Methoxsalen (10mg) | 17 |
| Strength (first ingredient only, as recorded) | Methoxsalen (20mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-methoxsalen-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Photoactivated DNA-crosslinking agent (used with UVA). Not a conventional cytotoxic chemotherapy |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: The following disease associations are recorded.
  - Photosensitivity: photosensitivity disease, photoparoxysmal response.
  - Porphyrias: porphyria, variegate porphyria, porphyria cutanea tarda, erythropoietic protoporphyria and related porphyrin metabolism disorders.
  - Skin cancers: melanoma, basal cell carcinoma, squamous cell carcinoma, skin carcinoma and other carcinomas.
  - Other: xeroderma pigmentosum, albinism, systemic lupus erythematosus, liver disease, gallbladder disease, Waardenburg syndrome, piebaldism and Griscelli syndrome.
- **Drug Interactions**: 126 interactions were recorded. The 20 listed are all Moderate. They include tetracycline-class antibiotics (doxycycline, tetracycline, minocycline), sulfonylureas (glimepiride, glipizide, glyburide, chlorpropamide, tolbutamide, tolazamide, acetohexamide), levofloxacin, sulfasalazine, sulfamethizole, promethazine, alosetron, and NSAIDs (ibuprofen, flurbiprofen). Many of these probably relate to additive photosensitivity or other photosensitising effects.

Package insert warnings and contraindications could not be obtained. Please refer to the package insert for complete safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, localized pagetoid reticulosis, is plausible, but it is essentially an extension of the approved cutaneous T-cell lymphoma indication. No trials or literature support it, and the high score reflects proximity to the existing indication rather than new evidence. Package insert safety data are missing, and the knowledge graph flags several relevant contraindications, including skin cancers and photosensitivity disorders. The B-cell lymphoma predictions have no plausible mechanism.

**To proceed, the following is needed:**
- Case series, registry data or guideline evidence for PUVA in localized pagetoid reticulosis
- Package insert warnings and contraindications from the Indian regulator or manufacturers, and approved indication text for the registered products
- Detailed mechanism of action data (MOA)
- Route and formulation compatibility assessment (oral, topical and extracorporeal use)
- A safety plan for photosensitivity, skin cancer risk and drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL416 (methoxsalen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL416) |
| 2026-12-01 | "Twenty valid single-ingredient registrations exist." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

