---
layout: default
title: Ethanol
parent: Model Prediction Only (L5)
nav_order: 328
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Ethanol: predicted new indication Migraine disorder (evidence level L5). Approved use: Not stated"
monitor_inn: "Ethanol"
predicted_indications: ["migraine disorder", "migraine with brainstem aura"]
---

# Ethanol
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

## Ethanol: From an Unspecified Original Indication to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Ethanol appears in the India market as a component of a solvent product supplied with docetaxel injection, and no approved indication text is recorded for it.
The TxGNN model predicts it may be effective for **migraine disorder**, but there are **no clinical trials** and the retrieved literature suggests ethanol is more likely a migraine **trigger** than a treatment.
This prediction rests on a model score alone and is not supported by actual studies.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated (the single registration has no approved indication text) |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9929 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. The only registered ethanol product in India is a solvent for docetaxel injection, so its role there is as a pharmaceutical excipient and not as a treatment for a specific disease. No original indication is recorded that could be linked to migraine.

The literature points in the opposite direction from the model's prediction. Ethanol is a recognised migraine trigger. A preclinical study in mice (PMID 37101198) shows that ethanol is metabolised to acetaldehyde, which acts through CGRP receptors and TRPA1 in Schwann cells to cause periorbital mechanical allodynia. This is a pain-promoting pathway. The other retrieved papers on migraine pathophysiology (KATP channels, spreading depression) and genetic susceptibility (ADH2, GABA receptors, NOS3) describe how migraine arises and do not show a therapeutic benefit from ethanol.

The high TxGNN score (0.9929) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The second-ranked prediction, migraine with brainstem aura (score 0.9914), has the same limitation. It has no trials and no studies of ethanol as a treatment. One hit (PMID 30177906) concerns palmitoylethanolamide, a different compound, and appears to be a keyword match on "ethanol" only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

None of the publications below tests ethanol as a migraine treatment. Papers on unrelated drugs are excluded.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36373782](https://pubmed.ncbi.nlm.nih.gov/36373782/) | 2022 | Review | Headache | Reviews the complex relationship between alcohol and migraine. |
| [37101198](https://pubmed.ncbi.nlm.nih.gov/37101198/) | 2023 | Preclinical | J Biomed Sci | Acetaldehyde, an ethanol metabolite, acts via CGRP receptor and TRPA1 to cause pain-like behaviour in mice, a pro-migraine mechanism. |
| [19486361](https://pubmed.ncbi.nlm.nih.gov/19486361/) | 2010 | Genetic association | Headache | Examines the alcohol dehydrogenase 2 genotype and migraine risk. |
| [40785517](https://pubmed.ncbi.nlm.nih.gov/40785517/) | 2025 | Preclinical | Cephalalgia | Opening of KATP channels activates meningeal nociceptors, which has implications for migraine origin. |
| [31231207](https://pubmed.ncbi.nlm.nih.gov/31231207/) | 2019 | Review | Front Aging Neurosci | Reviews the spreading depression model in brain ageing. |
| [35063053](https://pubmed.ncbi.nlm.nih.gov/35063053/) | 2022 | Cohort | Aerosp Med Hum Perform | Migraine history and outcomes in military pilots; not specific to ethanol. |
| [29299688](https://pubmed.ncbi.nlm.nih.gov/29299688/) | 2018 | Genetic association | J Neural Transm | GABA receptor gene variants and migraine risk. |
| [31792366](https://pubmed.ncbi.nlm.nih.gov/31792366/) | 2020 | Genetic association | Pharmacogenomics J | NOS3 variant and migraine risk. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 206079 | Solvent for Docetaxel 120 mg Injection | Vial of 9 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-ethanol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ethanol the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 9 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Alcohol (13% w/v) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ethanol-1 -->

## Safety Considerations

**Drug Interactions**: The data compiled for this report list 471 interacting drugs. Most are moderate, and some are minor. The only major interaction in the displayed subset is with eluxadoline. Moderate interactions are shown with:
- Antidiabetic agents (acarbose, acetohexamide, alogliptin, canagliflozin, chlorpropamide, dapagliflozin, empagliflozin, albiglutide, dulaglutide)
- Anticholinergic agents (atropine, clidinium, dicyclomine)
- Others (acetylsalicylic acid, bupropion, dronabinol)

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction has no clinical trials and no supportive studies. The available mechanistic evidence suggests ethanol promotes migraine and does not treat it. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma source, which are currently missing and block safety screening
- Detailed mechanism of action data from DrugBank
- Any original indication for ethanol as a drug, beyond its use as a solvent in the docetaxel product
- Direct clinical evidence that ethanol relieves migraine, since none currently exists
- Review of whether the TxGNN score reflects similarities the model learned between related diseases and not therapeutic evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

