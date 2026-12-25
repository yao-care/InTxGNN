---
layout: default
title: Flucloxacillin
parent: Model Prediction Only (L5)
nav_order: 357
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Flucloxacillin: predicted new indication Conjunctivitis (evidence level L5). Approved use: Not stated in the available licence data (anti-staphylococcal antibac…"
monitor_inn: "Flucloxacillin"
predicted_indications: ["conjunctivitis", "rheumatoid arthritis", "leprosy", "Prinzmetal angina", "conjunctivitis (disease)", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "thrombotic disease", "antithrombin deficiency type 2", "factor 5 excess with spontaneous thrombosis"]
---

# Flucloxacillin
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

## Flucloxacillin: From Staphylococcal Infections to Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Flucloxacillin is an anti-staphylococcal penicillin antibiotic, marketed in India in injectable and oral forms.
The TxGNN model predicts it may be effective for **conjunctivitis**, but **no clinical trials** and only **1 publication** (a case report on a different pathogen) are available, so the prediction is essentially unsupported by clinical evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available licence data (anti-staphylococcal antibacterial use) |
| Predicted New Indication | Conjunctivitis |
| TxGNN Prediction Score | 0.9984 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, flucloxacillin is a penicillinase-resistant penicillin, a class that acts against susceptible Gram-positive bacteria, particularly *Staphylococcus aureus*. Mechanistically it may be applicable to bacterial conjunctivitis caused by susceptible Gram-positive organisms.

However, the only retrieved publication concerns gonococcal dacryoadenitis, which involves a different pathogen (*Neisseria gonorrhoeae*) and a different site (the lacrimal gland). It does not support flucloxacillin use. The high model score is therefore not backed by clinical evidence. A second, duplicate ontology entry ("conjunctivitis (disease)", score 0.9969) rests on the same single case report and should be considered together with this one.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41884366](https://pubmed.ncbi.nlm.nih.gov/41884366/) | 2026 | Case report | Case Reports in Ophthalmology | Gonococcal dacryoadenitis, a rare lacrimal gland involvement in *N. gonorrhoeae* conjunctivitis; not relevant to flucloxacillin efficacy |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 88197 | Flulen Injection | Vial of 1 Injection | Valid |
| 200101 | Staphonex 500mg Capsule | Strip of 4 capsules | Valid |
| 201576 | Staphonex Injection | Vial of 1 Injection | Valid |
| 202133 | Staphonex Injection | Vial of 1 Injection | Valid |
| 202440 | Stafocid 1G Injection | Vial of 1 Injection | Valid |
| 203115 | Staflowin 500mg Injection | Vial of 1 Injection | Valid |
| 203436 | Staflowin Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Available routes are injectable and oral.

<!-- review:begin in-lic-20261124b-flucloxacillin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Two further registrations exist (7 in total): Staphonex 500mg Capsule (200101, strip of 4 capsules) and Stafocid 1G Injection (202440, vial of 1 injection). All 7 are valid single-ingredient products." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-flucloxacillin-1 -->

<!-- review:begin in-lf-20261225-flucloxacillin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Flucloxacillin the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 6 |
| Pack and dosage form | strip of 4 capsules | 1 |
| Strength (first ingredient only, as recorded) | Flucloxacillin Sodium (1000mg) | 4 |
| Strength (first ingredient only, as recorded) | Flucloxacillin Sodium (500mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-flucloxacillin-1 -->

## Safety Considerations

No drug interaction records were found for flucloxacillin in the data compiled for this report. Please refer to the package insert for safety information.

Other predicted indications surfaced safety signals in the literature that are worth noting: case reports describe agranulocytosis with long-term flucloxacillin use and a fatal Stevens-Johnson syndrome/toxic epidermal necrolysis case in which flucloxacillin or doxycycline was suspected. One small study in rheumatoid arthritis patients found no clinically significant pharmacokinetic interaction between flucloxacillin and methotrexate.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model output alone, since no trials exist and the single publication concerns a different pathogen and site. A plausible antibacterial rationale exists for susceptible Gram-positive conjunctivitis, but it is unproven here, and other conjunctivitis therapies are already established.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently blocking safety screening)
- Approved indication text for the registered products
- Mechanism of action data from DrugBank
- Clinical or microbiological evidence for flucloxacillin in Gram-positive bacterial conjunctivitis, including ocular penetration data and route suitability (the available formulations are oral and injectable, not ophthalmic)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

