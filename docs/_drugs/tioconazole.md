---
layout: default
title: Tioconazole
parent: Model Prediction Only (L5)
nav_order: 838
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Tioconazole"
predicted_indications: ["vulvitis", "postmenopausal atrophic vaginitis"]
description: "Tioconazole: predicted new indication Vulvitis (evidence level L5). In India: 1 listed product (1 not discontinued)"
---

# Tioconazole
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Tioconazole: Vulvitis
{: .text-alpha }

## One-Sentence Summary

Tioconazole is a topical imidazole antifungal. The TxGNN model predicts it may be useful for **vulvitis**, but there are **no registered clinical trials** and the retrieved literature (**20 publications**) addresses vaginal candidiasis rather than vulvitis as a separate condition, so the evidence for this specific prediction is limited.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Vulvitis |
| TxGNN Prediction Score | 0.9920 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of tioconazole as: Cytochrome P450 51 inhibitor ([ChEMBL CHEMBL1200438 (tioconazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200438), CC BY-SA 3.0; accessed 2026-11-19.) Pharmacology data indicate that tioconazole inhibits the fungal enzyme lanosterol 14-α demethylase (CYP51/ERG11). This enzyme is needed to make ergosterol, a key component of the fungal cell wall, so fungi and yeasts cannot survive without it. Tioconazole also inhibits the human enzyme CYP8B1, which takes part in bile acid synthesis.

If vulvitis is caused by Candida, the same antifungal mechanism could apply, since vulvar involvement often occurs together with vaginal yeast infection. However, the available studies address vulvovaginal candidiasis, not vulvitis as a distinct condition. There is no evidence for non-fungal vulvitis, such as contact dermatitis or lichen sclerosus. The high score most likely reflects network proximity to existing antifungal uses rather than independent evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The retrieved studies concern vaginal or vulvovaginal candidiasis, not vulvitis itself. They are context only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [3524439](https://pubmed.ncbi.nlm.nih.gov/3524439/) | 1986 | RCT | Antimicrob Agents Chemother | Single-dose 6.5% tioconazole vs 3-day clotrimazole in 80 patients: 84% vs 85% remained asymptomatic at 4 weeks |
| [6347833](https://pubmed.ncbi.nlm.nih.gov/6347833/) | 1983 | Double-blind placebo-controlled trial | Gynakol Rundsch | Tioconazole vs placebo in vaginal candidiasis, with assessment of systemic absorption |
| [3510114](https://pubmed.ncbi.nlm.nih.gov/3510114/) | 1986 | Review | Drugs | Broad antimicrobial activity; topical tioconazole effective and well tolerated in superficial yeast and dermatophyte infections |
| [40464716](https://pubmed.ncbi.nlm.nih.gov/40464716/) | 2025 | Review | Expert Rev Anti Infect Ther | Overview of non-invasive azole options for vulvovaginal candidiasis, including recurrent disease |
| [3984688](https://pubmed.ncbi.nlm.nih.gov/3984688/) | 1985 | Clinical study | Acta Obstet Gynecol Scand | 2% vaginal cream for 3 days: mycological cure rate 88.5% in symptomatic women |
| [6347834](https://pubmed.ncbi.nlm.nih.gov/6347834/) | 1983 | Open-label comparative trial | Gynakol Rundsch | 3-day tioconazole vs econazole in vaginal candidiasis |
| [6873744](https://pubmed.ncbi.nlm.nih.gov/6873744/) | 1983 | Open-label comparative trial | Gynakol Rundsch | Tioconazole cream vs econazole ovules over 3 days |
| [3216880](https://pubmed.ncbi.nlm.nih.gov/3216880/) | 1988 | Clinical study | Mycoses | Tioconazole in the treatment of vaginal candidosis |
| [6094282](https://pubmed.ncbi.nlm.nih.gov/6094282/) | 1984 | Randomized open study | J Int Med Res | Single-dose topical tioconazole vs 5 days of oral ketoconazole in 40 patients; both effective, topical symptoms resolved faster |
| [3485546](https://pubmed.ncbi.nlm.nih.gov/3485546/) | 1986 | Open non-comparative study | J Int Med Res | 2% cream for 3 days in Trichomonas vaginalis or mixed infections: 95% cured at first follow-up |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 238244 | Vcandi Gel | Tube of 5 gm Vaginal gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-tioconazole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tioconazole the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 5 gm Vaginal gel | 1 |
| Strength (first ingredient only, as recorded) | Tioconazole (6.5% w/w) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tioconazole-1 -->

## Safety Considerations

- **Drug Interactions**: Omeprazole (severity not classified). Tioconazole also inhibits the human enzyme CYP8B1 in pharmacology data.

For other safety information, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials or studies directly address vulvitis. The available literature concerns vulvovaginal candidiasis, and the high TxGNN score appears to be a network-based signal. The evidence level is therefore L5.

**To proceed, the following is needed:**
- Studies defining which vulvitis types (for example candidal) could respond to an azole antifungal
- Clinical data in vulvitis specifically, including a comparison with standard care
- Package insert warnings and contraindications for the marketed product
- Confirmed mechanism-of-action documentation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the compiled drug record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200438 (tioconazole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200438) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

