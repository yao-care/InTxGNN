---
layout: default
title: Bempedoic Acid
parent: Model Prediction Only (L5)
nav_order: 94
evidence_level: L5
indication_count: 9
monitor_inn: "Bempedoic acid"
predicted_indications: ["hyperthyroidism", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "malignant catarrh", "infectious bovine rhinotracheitis", "cytomegalovirus infection", "hyperthyroxinemia", "drug-induced osteoporosis", "multiple endocrine neoplasia", "pregnancy associated osteoporosis"]
last_modified_at: 2026-11-24
description: "Bempedoic Acid: predicted new indication hyperthyroidism (evidence level L5). In India: 7 listed products (7 not discontinued)"
---

# Bempedoic Acid
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Bempedoic acid: ATP-citrate lyase inhibitor (lipid-lowering agent) → hyperthyroidism
{: .text-alpha }

## One-Sentence Summary

Bempedoic acid is an oral lipid-lowering drug that inhibits ATP-citrate lyase (ACLY) and is marketed in India.
The TxGNN model predicts it may be relevant to **hyperthyroidism**, but **no clinical trials and no publications** were found to support this direction.
This is a model-only prediction and should be treated as a hypothesis.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | hyperthyroidism |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Bempedoic acid inhibits ATP-citrate lyase (ACLY) and is associated with AMPK-related pathways, which lowers LDL cholesterol. This description is based on general pharmacological knowledge. According to the Mechanism of Action section of the US FDA-approved prescribing information for bempedoic acid: "Bempedoic acid is an adenosine triphosphate-citrate lyase (ACL) inhibitor that lowers LDL-C by inhibition of cholesterol synthesis in the liver. ACL is an enzyme upstream of 3-hydroxy-3-methyl-glutaryl-coenzyme A (HMG-CoA) reductase in the cholesterol biosynthesis pathway." ([DailyMed: Nexletol (bempedoic acid) prescribing information, Esperion Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=88d06d89-a3da-40b4-b273-8f4f7d56c4c9), label version 2026-06-25; accessed 2026-11-19.)

No established mechanistic link connects this action to hyperthyroidism. Lipid metabolism and thyroid function are related in general, since thyroid hormones strongly influence cholesterol levels. However, that relationship does not show that an ACLY inhibitor would treat excess thyroid hormone production.

The high score is most likely an artifact of network propagation in the model rather than a biological signal. The prediction should be regarded as unsupported until independent evidence appears.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

<!-- review:begin in-lt-20261225-bempedoic_acid-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Bempedoic Acid is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02993406](https://clinicaltrials.gov/study/NCT02993406) | Evaluation of Major Cardiovascular Events in Participants With, or at High Risk for, Cardiovascular Disease Who Are Statin Intolerant Treated With Bem… | Phase 3 | Completed | 13970 | Hyderabad · Guwahati · Ahmedabad and 21 more | 2016-12-22 – 2022-11-07 |
| [NCT06035874](https://clinicaltrials.gov/study/NCT06035874) | Effect of Bempedoic Acid on Liver Fat in Individuals With Nonalcoholic Fatty Liver Disease and Type 2 Diabetes | N/A | Recruiting | 100 | Division Of Endocrinology , Medanta The Medicity Sec 38 | 2023-10-15 – 2025-10-01 |
| [NCT07170852](https://clinicaltrials.gov/study/NCT07170852) | Bioequivalence Study of Bempedoic Acid 180 mg Film Coated Tablet and Nilemdo® (Bempedoic Acid) 180 mg Film-coated Tablets | Phase 1 | Completed | 32 | Cliantha Research Limited | 2025-05-21 – 2025-08-21 |
| [NCT06923956](https://clinicaltrials.gov/study/NCT06923956) | Single Dose Oral Bioequivalence Study of Bempedoic Acid 180 mg Film Coated Tablet and Nilemdo® (Bempedoic Acid) 180 mg Film-coated Tablets in Healthy… | Phase 1 | Completed | 14 | Cliantha Research Limited | 2024-12-04 – 2025-02-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 4 trials found, 4 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-bempedoic_acid-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25839 | Bempesta Tablet | Strip of 10 tablets | Valid |
| 25897 | Brillo 180mg Tablet | Strip of 10 tablets | Valid |
| 25911 | Bemdac 180mg Tablet | Strip of 10 tablets | Valid |
| 26183 | Bempify Tablet 180mg | Strip of 10 tablets | Valid |
| 26507 | Belmore Tablet | Strip of 10 tablets | Valid |
| 59914 | Dapcea Tablet | Strip of 10 tablets | Valid |
| 150969 | Nexred Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-bempedoic_acid-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Bempedoic Acid the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 7 |
| Strength (first ingredient only, as recorded) | Bempedoic acid (180mg) | 7 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-bempedoic_acid-1 -->

## Safety Considerations

- **Drug Interactions**: 23 interactions were recorded in total. The main ones are:
  - **Major**: corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone, methylprednisolone, deflazacort, fludrocortisone), levofloxacin and simvastatin.
  - **Moderate**: empagliflozin, glyburide, repaglinide, rifaximin, rosuvastatin, selexipag, fexofenadine and revefenacin.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no supporting clinical trials or publications, and no plausible mechanistic link to hyperthyroidism. The score alone is not enough to justify moving forward.

**To proceed, the following is needed:**
- Mechanistic evidence connecting ACLY inhibition or AMPK-related pathways to thyroid hormone regulation
- Preclinical or clinical studies that directly address hyperthyroidism
- Package insert warnings and contraindications from the India Pharma source
- Detailed mechanism-of-action data
- A safety review of the major interactions listed above, particularly with corticosteroids

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the data compiled for this report, so this description is based on general pharmacological knowledge" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Nexletol (bempedoic acid) prescribing information, Esperion Therapeutics, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=88d06d89-a3da-40b4-b273-8f4f7d56c4c9) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 4 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

