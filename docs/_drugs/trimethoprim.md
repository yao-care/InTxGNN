---
layout: default
title: Trimethoprim
parent: Model Prediction Only (L5)
nav_order: 868
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Trimethoprim"
predicted_indications: ["punctate epithelial keratoconjunctivitis"]
description: "Trimethoprim: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Trimethoprim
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

## Trimethoprim: Punctate epithelial keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Trimethoprim is an antibacterial drug originally used for urinary tract infections and several other infections, including infectious otitis media, pneumocystosis, shigellosis and conjunctivitis.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**, but **no clinical trials and no publications** currently support this specific prediction.
A second prediction, conjunctivitis, has **19 publications** but no registered trials. It largely restates an existing use.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 0.9957 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for trimethoprim: "Trimethoprim blocks the production of tetrahydrofolic acid from dihydrofolic acid by binding to and reversibly inhibiting the required enzyme, dihydrofolate reductase. This binding is very much stronger for the bacterial enzyme than for the corresponding mammalian enzyme." ([DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597), label version 2026-11-15; accessed 2026-11-19.) Based on known information, trimethoprim is a dihydrofolate reductase inhibitor. It blocks bacterial folate synthesis and is active against common bacterial pathogens. It is used in ophthalmic solutions, usually combined with polymyxin B, for bacterial conjunctivitis and blepharoconjunctivitis.

The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, such as punctate epithelial keratoconjunctivitis and conjunctivitis, not biological evidence. However, this condition is often viral (e.g., adenoviral) or immune-mediated. An antibacterial mechanism would therefore have limited relevance, and the link is speculative.

Conjunctivitis is already among trimethoprim's original indications. It is therefore not a prediction and not true repurposing. It does show that the drug is supported for bacterial eye infections.

## Clinical Trial Evidence

Currently no related clinical trials registered, for either predicted indication.

## Literature Evidence

No literature was found for punctate epithelial keratoconjunctivitis. The table below covers the most relevant records for the related conjunctivitis prediction. Several other records were mostly veterinary studies, unrelated case reports or reviews, and are omitted.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [30007329](https://pubmed.ncbi.nlm.nih.gov/30007329/) | 2018 | Systematic review/Meta-analysis | J Pediatric Infect Dis Soc | Antibiotic treatments, including oral trimethoprim, for neonatal chlamydial conjunctivitis |
| [19043945](https://pubmed.ncbi.nlm.nih.gov/19043945/) | 2008 | Multicenter comparative study (design to be verified) | J Pediatr Ophthalmol Strabismus | Polymyxin B/trimethoprim vs 0.5% moxifloxacin ophthalmic solution: speed of clinical efficacy in bacterial conjunctivitis |
| [6204534](https://pubmed.ncbi.nlm.nih.gov/6204534/) | 1984 | Clinical evaluation (design to be verified) | Am J Ophthalmol | Efficacy and safety of trimethoprim-containing ophthalmic solutions (with sulfacetamide and polymyxin B) in bacterial conjunctivitis or blepharitis |
| [8595639](https://pubmed.ncbi.nlm.nih.gov/8595639/) | 1995 | Survey | Clin Ther | Children with acute bacterial conjunctivitis treated with trimethoprim-polymyxin B ophthalmic solution |
| [2418736](https://pubmed.ncbi.nlm.nih.gov/2418736/) | 1985 | Clinical study | Ann Ophthalmol | Trimethoprim-polymyxin B in surface ocular bacterial infections, compared with a multi-component combination |
| [20084257](https://pubmed.ncbi.nlm.nih.gov/20084257/) | 2001 | Review | Paediatr Child Health | Etiology, clinical features and management of acute infectious conjunctivitis in children |
| [16491721](https://pubmed.ncbi.nlm.nih.gov/16491721/) | 2006 | Review | J Pediatr Ophthalmol Strabismus | Controlling contagious bacterial conjunctivitis and limiting transmission |

## India Market Information

The India licences listed no approved indication text. In the Indian Medicine Dataset, trimethoprim is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-trimethoprim-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five are valid single-ingredient oral tablets." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-trimethoprim-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 25893 | Bacstol Tablet | Strip of 10 tablets | Valid |
| 25913 | Bacstol 200 Tablet | Strip of 10 tablets | Valid |
| 116418 | Keno 200mg Tablet | Strip of 10 tablets | Valid |
| 138103 | Metstol 100mg Tablet | Strip of 10 tablets | Valid |
| 218088 | Tmp 300mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

No ophthalmic formulation is registered among these licences, so route compatibility with an eye indication is unconfirmed.

<!-- review:begin in-lf-20261225-trimethoprim-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Trimethoprim the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 5 |
| Strength (first ingredient only, as recorded) | Trimethoprim (200mg) | 2 |
| Strength (first ingredient only, as recorded) | Trimethoprim (100mg) | 2 |
| Strength (first ingredient only, as recorded) | Trimethoprim (300mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-trimethoprim-1 -->

## Safety Considerations

- **Contraindications (from TxGNN model (deep learning) associations, not label text; these may reflect similarities the model learned between related diseases, not biological evidence):** inherited porphyria and other porphyrias, kidney disease, liver disease, thrombocytopenia, neutropenia, agranulocytosis, G6PD deficiency, folic acid deficiency anaemia, *Clostridium difficile* colitis, perinatal necrotizing enterocolitis, gallbladder disease, glycogen storage disease, cystinuria, galactosemia and pyoureter.
- **Drug Interactions:** 106 interactions were identified.
  - Major: potassium citrate, potassium bicarbonate, potassium chloride and potassium gluconate. These raise a risk of hyperkalaemia.
  - Moderate: metformin, pioglitazone, rosiglitazone, repaglinide, balsalazide, picosulfuric acid and sapropterin.
  - Several others have an unclassified severity.

Please refer to the package insert for label warnings, as these were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The TxGNN score for punctate epithelial keratoconjunctivitis is very high, but there are no trials or publications for it. The likely cause of the condition (viral or immune-mediated) also makes an antibacterial effect doubtful. The conjunctivitis prediction has supporting literature (L3), but it is an existing indication rather than a new one.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from India sources (currently a blocking gap for safety screening)
- Confirmed mechanism-of-action data from DrugBank
- Targeted literature and trial searches for punctate epithelial keratoconjunctivitis, including its causes (bacterial vs viral)
- Verification of the design and results of the two ophthalmic solution studies (PMIDs 19043945 and 6204534)
- Assessment of ophthalmic formulation availability, since the registered products are oral tablets only

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: trimethoprim prescribing information, SQUARE PHARMACEUTICALS PLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e53ccf1b-315f-4454-824e-f69769908597) |
| 2026-12-01 | "All five are valid single-ingredient oral tablets." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

