---
layout: default
title: Ursodeoxycholic Acid
parent: Model Prediction Only (L5)
nav_order: 877
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Ursodeoxycholic acid"
predicted_indications: ["homozygous familial hypercholesterolemia"]
description: "Ursodeoxycholic Acid: predicted new indication Homozygous familial hypercholesterolemia (evidence level L5). In India: at least 20 listed products"
---

# Ursodeoxycholic Acid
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

## Ursodeoxycholic Acid: Homozygous familial hypercholesterolemia
{: .text-alpha }

## One-Sentence Summary

Ursodeoxycholic acid (UDCA) is a bile acid originally used to treat gallstone disease (cholelithiasis, cholecystolithiasis, choledocholithiasis) and primary biliary cholangitis.
The TxGNN model predicts it may be effective for **homozygous familial hypercholesterolemia (HoFH)**,
but **no clinical trials and no publications** currently support this direction, so the prediction rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Homozygous familial hypercholesterolemia |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, UDCA is a bile acid with established use in gallstone dissolution and primary biliary cholangitis, and it acts on bile acid and cholesterol metabolism, so it may be mechanistically linked to a lipid disorder.

A plausible but unverified link runs through cholesterol handling. UDCA is reported to reduce intestinal cholesterol absorption and to suppress hepatic cholesterol synthesis and secretion, and it may lower LDL cholesterol modestly. This shared lipid and bile acid pathway is a possible reason the TxGNN model (deep learning) connects the drug to hypercholesterolemia. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The mechanistic case is weak, however. HoFH is caused mainly by LDL receptor dysfunction (variants in LDLR, APOB, PCSK9 or LDLRAP1), and its LDL elevation is largely independent of the pathways UDCA affects. A meaningful effect is therefore doubtful. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or demonstrated efficacy.

<!-- review:begin in-lt-20261225-ursodeoxycholic_acid-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ursodeoxycholic Acid is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07664020](https://clinicaltrials.gov/study/NCT07664020) | Effect of Ursodeoxycholic Acid Supplementation on Liver Regeneration in Adult Living Donor Liver Transplant (LDLT) Recipients. | N/A | Not Yet Recruiting | 130 | ILBS | 2026-06-18 – 2027-11-01 |
| [NCT06091787](https://clinicaltrials.gov/study/NCT06091787) | Effect of Ursodeoxycholic Acid Supplementation on Liver Regeneration on Right Lobe Donor Hepatectomy | N/A | Completed | 90 | Institute of Liver and Biliary Sciences | 2023-09-01 – 2024-11-30 |
| [NCT04937023](https://clinicaltrials.gov/study/NCT04937023) | Ursodeoxycholic Acid (Udca) as a Local Drug Delivery Agent in the Treatment of Intra-bony Defects | N/A | Unknown | 26 | SVS Institute of Dental Sciences | 2021-06-11 – 2022-12-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ursodeoxycholic_acid-1 -->

## India Market Information

UDCA is listed in the Indian Medicine Dataset as oral tablets; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not listed for these registrations.

<!-- review:begin in-lic-20261201p-ursodeoxycholic_acid-1 -->

> **Review correction (2026-12-01)**: Originally stated: "UDCA is marketed in India as single-ingredient oral tablets, with 20 valid registrations and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-ursodeoxycholic_acid-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 107228 | Hepzu 300mg Tablet | Strip of 10 tablets | Valid |
| 122785 | Livsafe 300mg Tablet | Strip of 10 tablets | Valid |
| 138870 | Moriliv 300mg Tablet | Strip of 10 tablets | Valid |
| 200052 | Shinoliv 300mg Tablet | Strip of 10 tablets | Valid |
| 230251 | Urdohep 300 Tablet | Strip of 10 tablets | Valid |
| 230352 | Ursokem 150 Tablet | Strip of 10 tablets | Valid |
| 230494 | Udchamp 300mg Tablet | Strip of 10 tablets | Valid |
| 230568 | Udigal 300 Tablet | Strip of 10 tablets | Valid |
| 230628 | Ursomeg 300mg Tablet | Strip of 10 tablets | Valid |
| 230861 | Ursodil 250 Tablet | Strip of 10 tablets | Valid |
| 230881 | Udigard 300 Tablet | Strip of 10 tablets | Valid |
| 230980 | Ursoaid 300mg Tablet | Strip of 10 tablets | Valid |
| 231396 | Ursobid 300mg Tablet | Strip of 10 tablets | Valid |
| 231464 | Uvido 300mg Tablet | Strip of 10 tablets | Valid |
| 231713 | Udcasafe 300mg Tablet | Strip of 10 tablets | Valid |
| 231876 | Udibit 300mg Tablet | Strip of 10 tablets | Valid |
| 232017 | Udikool 300mg Tablet | Strip of 10 tablets | Valid |
| 232290 | UD Dox 300mg Tablet | Strip of 10 tablets | Valid |
| 232390 | Udilite 300 Tablet | Strip of 10 tablets | Valid |
| 233133 | Ursofast 300 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-ursodeoxycholic_acid-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ursodeoxycholic Acid the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Ursodeoxycholic Acid (300mg) | 18 |
| Strength (first ingredient only, as recorded) | Ursodeoxycholic Acid (150mg) | 1 |
| Strength (first ingredient only, as recorded) | Ursodeoxycholic Acid (250mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ursodeoxycholic_acid-1 -->

## Safety Considerations

- **Drug Interactions**: The interaction screen returned 272 potential interactions. The first 20 entries listed include:
  - Minor: cyclosporine, aluminum hydroxide, magaldrate
  - Severity not classified: cyanocobalamin, calcitriol, folic acid, pravastatin, ramipril, lorazepam, tramadol, fluconazole, oseltamivir, erythromycin, sildenafil, pantoprazole, citalopram, moxifloxacin, nelfinavir, glimepiride, indinavir
  - Of note for a lipid indication, pravastatin (a statin) appears among the interacting drugs, and its severity is not classified. Concomitant use with lipid-lowering therapy would need review.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or literature (evidence level L5), and the proposed mechanism is doubtful because HoFH is driven by LDL receptor defects that UDCA does not address. The drug's established safety record and wide Indian availability do not offset the lack of efficacy evidence.

**To proceed, the following is needed:**
- Mechanism of action data for UDCA, to allow a proper mechanistic analysis
- Package insert warnings and contraindications for Indian products (the safety screen cannot proceed without them)
- Preclinical or clinical data showing an LDL-lowering effect of UDCA in HoFH or related LDL receptor-deficient models
- A review of the literature on UDCA and LDL cholesterol in other lipid disorders
- Assessment of interactions with standard HoFH therapies, including statins
- Confirmation of route compatibility (the oral tablet is the only Indian dosage form listed)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "UDCA is marketed in India as single-ingredient oral tablets, with 20 valid registrations a" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

