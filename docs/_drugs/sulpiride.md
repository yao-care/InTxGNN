---
layout: default
title: Sulpiride
parent: Model Prediction Only (L5)
nav_order: 799
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Sulpiride: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). Approved use: Schizophrenia"
monitor_inn: "Sulpiride"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia X-linked", "congenital disorder of glycosylation with defective fucosylation", "myopia 26, X-linked, female-limited", "syndromic myopia", "atypical glycine encephalopathy"]
---

# Sulpiride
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

## Sulpiride: From Schizophrenia to retinal dystrophy with or without extraocular anomalies
{: .text-alpha }

## One-Sentence Summary

Sulpiride is a selective dopamine D2/D3 receptor antagonist, originally used to treat schizophrenia.
The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**,
but so far only **2 preclinical publications** and **no clinical trials** support this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Schizophrenia |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of sulpiride as: Dopamine D2 receptor antagonist ([ChEMBL CHEMBL26 (sulpiride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL26), CC BY-SA 3.0; accessed 2026-11-19.) Pharmacology data, however, show that sulpiride is selective for the dopamine D2 and D3 receptors, with low affinity for the D4 receptor. It is used for schizophrenia, depression, anxiety and behavioural problems in children.

Dopamine D2-like receptors modulate the light responses of retinal ganglion cells. In animal models of retinitis pigmentosa, the retinal dopamine system appears to be dysfunctional. In the P23H rat model, D2 antagonists such as sulpiride and eticlopride appeared to improve visual responses. They did so by increasing the light sensitivity of retinal ganglion cells and converting abnormal ON-center cells into OFF-center cells.

This evidence is indirect. It concerns retinal signalling and does not show that sulpiride slows or treats photoreceptor degeneration. The very high TxGNN score is a computational prediction and is not corroborated by clinical data.

Eight other predictions (for example hydranencephaly, Charcot-Marie-Tooth type 1G and several myopia subtypes) have no trials or literature and no identifiable mechanistic link. For the myopia entries, a D2 antagonist would be expected to act unfavourably or neutrally, because dopamine agonists are the agents that inhibit myopia progression. They are not pursued here.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27788033](https://pubmed.ncbi.nlm.nih.gov/27788033/) | 2016 | Preclinical (animal electrophysiology) | J Ocul Pharmacol Ther | Tested whether the antipsychotics haloperidol and clozapine affect retinal ganglion cell visual responses in a rat model of retinitis pigmentosa, building on earlier findings that D2 antagonists such as sulpiride improve these responses |
| [26717015](https://pubmed.ncbi.nlm.nih.gov/26717015/) | 2015 | Preclinical (animal electrophysiology) | PLoS One | Examined the effects of D2-like receptor antagonists on retinal ganglion cell light responses in wild-type and P23H rat retinas, a model of retinitis pigmentosa with dysfunctional retinal dopamine signalling |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 201138 | Stride 100mg Tablet | Strip of 10 tablets | Valid |
| 207168 | Stride 200mg Tablet | Strip of 10 tablets | Valid |
| 207900 | Stride 400mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, sulpiride is recorded as oral tablets (Stride). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-sulpiride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three registrations are valid single-ingredient oral products from VGR Bio Lab." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-sulpiride-1 -->

<!-- review:begin in-lf-20261225-sulpiride-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Sulpiride the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 3 |
| Strength (first ingredient only, as recorded) | Sulpiride (400mg) | 1 |
| Strength (first ingredient only, as recorded) | Sulpiride (100mg) | 1 |
| Strength (first ingredient only, as recorded) | Sulpiride (200mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-sulpiride-1 -->

## Safety Considerations

- **Drug Interactions**: The pharmacology data list sulpiride's targets: dopamine D2 and D3 receptors, plus carbonic anhydrase 1, 7 and 12. No drug–drug interaction entries with severity levels were returned.

Please refer to the package insert for warnings and contraindications. These could not be obtained for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is two indirect preclinical electrophysiology studies in a rat model. There are no clinical trials, and the TxGNN score is not corroborated by clinical data. This is a research question, not a candidate ready for development. Package insert safety data are also missing.

**To proceed, the following is needed:**
- Preclinical studies showing that sulpiride protects photoreceptors or slows degeneration, not only that it changes ganglion cell responses
- Detailed mechanism-of-action data
- India package insert warnings and contraindications, to allow safety screening
- A safety assessment for chronic use in a retinal disease population, including the known central nervous system effects of a D2 antagonist
- Clarification of which retinal dystrophy subtypes, if any, are plausible targets

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL26 (sulpiride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL26) |
| 2026-12-01 | "All three registrations are valid single-ingredient oral products from VGR Bio Lab." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

