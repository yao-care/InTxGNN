---
layout: default
title: Riluzole
parent: Model Prediction Only (L5)
nav_order: 741
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
description: "Riluzole: predicted new indication Bilateral parasagittal parieto-occipital polymicrogyria (evidence level L5). Approved use: Amyotrophic lateral sclerosis"
monitor_inn: "Riluzole"
predicted_indications: ["bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia", "lower motor neuron syndrome with late-adult onset", "trichomegaly-retina pigmentary degeneration-dwarfism syndrome", "lethal arthrogryposis-anterior horn cell disease syndrome", "monomelic amyotrophy", "Mills syndrome", "autosomal dominant mitochondrial myopathy with exercise intolerance"]
---

# Riluzole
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

## Riluzole: From Amyotrophic Lateral Sclerosis to Bilateral Parasagittal Parieto-occipital Polymicrogyria
{: .text-alpha }

## One-Sentence Summary

Riluzole is an oral drug originally used to treat amyotrophic lateral sclerosis (ALS).
The TxGNN model predicts it may be effective for **bilateral parasagittal parieto-occipital polymicrogyria**, but **no clinical trials and no publications** currently support this specific prediction.
It is a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Amyotrophic lateral sclerosis |
| Predicted New Indication | Bilateral parasagittal parieto-occipital polymicrogyria |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for riluzole: "The mechanism by which riluzole exerts its therapeutic effects in patients with ALS is unknown." ([DailyMed: Tiglutik (riluzole) prescribing information, EDW PHARMA, INC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=75d68f19-4208-109e-e053-2991aa0ac857), label version 2026-07-27; accessed 2026-11-19.) Based on known information, riluzole is an established treatment for ALS and is generally described in the literature as acting on glutamate neurotransmission. Mechanistically, it might be applicable to a neurodevelopmental cortical malformation through glutamate modulation.

That link is speculative. Polymicrogyria is a structural malformation of the cortex that arises during development, and nothing in the data compiled for this report shows that dampening glutamate signalling would change its course. The very high score (0.9999) reflects the model's pattern matching and is not clinical evidence.

Other top-ranked predictions are closer to the original indication, such as lower motor neuron syndrome with late-adult onset, monomelic amyotrophy, Mills syndrome, and ALS subtypes. They have some biological overlap with motor neuron disease, but they also lack trials or publications specific to those conditions.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the predicted indication.

For context, 20 publications were retrieved for a different prediction, the ALS susceptibility label (rank 8). These are mostly reviews on ALS pathophysiology and glutamate excitotoxicity, and they do not address polymicrogyria. Examples:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9178165](https://pubmed.ncbi.nlm.nih.gov/9178165/) | 1997 | Review | Journal of neurology | Glutamate excitotoxicity as a major mechanism of motor neuron injury in ALS |
| [21128691](https://pubmed.ncbi.nlm.nih.gov/21128691/) | 2011 | Review | CNS drugs | Riluzole is the only medication shown to modestly prolong survival in ALS |
| [42161327](https://pubmed.ncbi.nlm.nih.gov/42161327/) | 2026 | Genetic association study | Brain | CYP2D6 variants studied for ALS risk and survival |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 184257 | Rilutor 50mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Safety Considerations

- **Conditions flagged as contraindication-related (from the knowledge graph, not label text)**: neutropenia, agranulocytosis, substance abuse/dependence, hyperbilirubinemia, hereditary hyperbilirubinemia, Gilbert syndrome, interstitial lung disease, drug-induced liver injury.
- **Liver safety**: a 2020 modelling study reports that about 50% of ALS patients on oral riluzole 50 mg tablets have ALT above the upper limit of normal, about 8% above 3× ULN and about 2% above 5× ULN.
- **Drug Interactions**: 44 interactions were identified. Moderate-level interactions include obeticholic acid, naltrexone, deferasirox, osilodrostat, anagrelide, asparaginase *Escherichia coli*, brentuximab vedotin, clofarabine, methotrexate, and epirubicin. Minor-level interactions include omeprazole, caffeine, theophylline, and aminophylline.

Please refer to the package insert for full warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no clinical trials or publications for polymicrogyria, and a plausible mechanism has not been established. Riluzole is already listed in the Indian Medicine Dataset and is used for ALS, but that does not support this new use.

<!-- review:begin in-lic-20261201s-riluzole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Riluzole is already marketed in India for ALS, but that does not support this new use." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-riluzole-1 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian product, which are needed before any safety screening
- Riluzole's mechanism of action data
- Preclinical or mechanistic evidence linking glutamate modulation to polymicrogyria
- Reassessment of closer ALS-spectrum predictions (lower motor neuron syndrome, monomelic amyotrophy, ALS subtypes), which may be better candidates for subtype-stratified evidence
- Hepatic and haematological monitoring plans, given the liver-related and neutropenia/agranulocytosis flags

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tiglutik (riluzole) prescribing information, EDW PHARMA, INC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=75d68f19-4208-109e-e053-2991aa0ac857) |
| 2026-12-01 | "Riluzole is already marketed in India for ALS, but that does not support this new use." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

