---
layout: default
title: Idoxuridine
parent: Model Prediction Only (L5)
nav_order: 421
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Idoxuridine: predicted new indication Vulvovaginal candidiasis (evidence level L5). Approved use: Herpes simplex virus keratitis"
monitor_inn: "Idoxuridine"
predicted_indications: ["vulvovaginal candidiasis", "vaginitis (disease)", "trichomonal vulvovaginitis", "vulvitis", "herpetic vulvovaginitis", "vaginal discharge", "bacterial vaginosis", "leukoplakia of vagina", "vulvovaginitis", "postmenopausal atrophic vaginitis"]
---

# Idoxuridine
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

## Idoxuridine: From Herpes Simplex Virus Keratitis to Vulvovaginal Candidiasis
{: .text-alpha }

## One-Sentence Summary

Idoxuridine is a thymidine analog antiviral, originally used as an eye drop for herpes simplex virus keratitis.
The TxGNN model predicts it may be effective for **vulvovaginal candidiasis**, but **no clinical trials and no publications** currently support this prediction. The most mechanistically plausible candidate among the top predictions is **herpetic vulvovaginitis**, which also has no direct trials or literature.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Herpes simplex virus keratitis |
| Predicted New Indication | Vulvovaginal candidiasis |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of idoxuridine as: DNA inhibitor ([ChEMBL CHEMBL788 (idoxuridine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL788), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, idoxuridine is a thymidine analog that inhibits viral DNA synthesis, and its efficacy in herpes simplex virus keratitis is established. Mechanistically it is relevant mainly to DNA viruses.

For the top-ranked prediction, vulvovaginal candidiasis, there is no plausible mechanistic link. *Candida* is a fungus and does not rely on the viral thymidine kinase-dependent replication that this drug targets. The high score is a computational result only.

Several other predicted indications also lack a rationale. Trichomonal vulvovaginitis (a protozoan infection), bacterial vaginosis (a polymicrobial dysbiosis), postmenopausal atrophic vaginitis (driven by estrogen deficiency) and nonspecific vaginal discharge have no mechanistic link to an antiviral nucleoside analog.

The most coherent candidate is **herpetic vulvovaginitis** (score 0.9959). Idoxuridine inhibits HSV DNA replication, so activity against genital HSV is biologically reasonable. However, acyclovir and valacyclovir have far stronger evidence and a better safety profile, so repurposing idoxuridine would offer little clinical advantage.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature was retrieved for vulvovaginal candidiasis. The literature below was retrieved for related female genital tract indications (vaginitis, vulvitis, vulvovaginitis). It is indirect and old, and no abstracts were available.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14275292](https://pubmed.ncbi.nlm.nih.gov/14275292/) | 1965 | Review / clinical report | Obstetrics and Gynecology | Herpes simplex infection in the female genital tract. Indirect relevance to herpetic vulvovaginitis, vulvitis and vulvovaginitis. |
| [7814938](https://pubmed.ncbi.nlm.nih.gov/7814938/) | 1994 | Other (likely clinical series) | Nihon Sanka Fujinka Gakkai Zasshi | Topical idoxuridine and acrarubicin for genital condyloma acuminatum and vaginal intraepithelial neoplasia (VAIN). Indirect relevance to vaginitis. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 186442 | Ridinox 0.1% Eye Drop | Packet of 10 ml Eye Drop | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, idoxuridine is recorded as an ophthalmic eye drop (Ridinox 0.1% Eye Drop). The Quick Overview and the product table under India Market Information show the current number and status of the product records. A formulation suitable for vaginal or vulvar use has not been identified, and route compatibility for the predicted indications has not been assessed.

<!-- review:begin in-lic-20261201s-idoxuridine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The only marketed form is an ophthalmic eye drop." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-idoxuridine-1 -->

<!-- review:begin in-lf-20261225-idoxuridine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Idoxuridine the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | packet of 10 ml Eye Drop | 1 |
| Strength (first ingredient only, as recorded) | Idoxuridine (0.1%) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-idoxuridine-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication is supported only by a computational score. There are no clinical trials, and the sole literature is indirect and decades old. For vulvovaginal candidiasis there is no plausible mechanism. The one biologically coherent option, herpetic vulvovaginitis, is already well served by modern systemic antivirals. The product recorded in the Indian Medicine Dataset is an eye drop.

<!-- review:begin in-lic-20261201s-idoxuridine-2 -->

> **Review correction (2026-12-01)**: Originally stated: "The only marketed product is an eye drop." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-idoxuridine-2 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications (a blocking gap that prevents safety screening)
- Detailed mechanism of action data
- If pursuing herpetic vulvovaginitis as a research question, a targeted literature review and comparison against acyclovir and valacyclovir
- Assessment of formulation and route feasibility for genital use, since only an ophthalmic product is registered in India

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL788 (idoxuridine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL788) |
| 2026-12-01 | "The only marketed form is an ophthalmic eye drop." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "The only marketed product is an eye drop." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

