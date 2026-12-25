---
layout: default
title: Thiopental
parent: Model Prediction Only (L5)
nav_order: 831
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-24
monitor_inn: "Thiopental"
predicted_indications: ["trichotillomania", "Prinzmetal angina", "migraine disorder", "Tourette syndrome", "migraine with brainstem aura", "obsolete bundle branch block", "substance abuse/dependence", "nephrogenic syndrome of inappropriate antidiuresis"]
description: "Thiopental: predicted new indication Trichotillomania (evidence level L5). In India: 12 listed products (12 not discontinued)"
---

# Thiopental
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

## Thiopental: Trichotillomania
{: .text-alpha }

## One-Sentence Summary

Thiopental is a barbiturate originally listed for epilepsy, pseudotumor cerebri and intracranial hypertension.
The TxGNN model predicts it may be effective for **trichotillomania**, but there are **0 clinical trials** and **0 publications** supporting this prediction.
This is a prediction from the TxGNN model (deep learning) only, and the score may reflect similarities the model learned between related diseases, not biological evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trichotillomania |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (12 of 12) – CDSCO approval status is not included in this data |
| Number of Listed Products | 12 (valid: 12) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of thiopental as: GABA-A receptor; anion channel positive allosteric modulator ([ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738), CC BY-SA 3.0; accessed 2026-12-01.) Based on known information, thiopental is a barbiturate that enhances GABA-A receptor activity, and its efficacy in seizure control is established. Mechanistically, however, there is no established rationale linking this to trichotillomania, a compulsive hair-pulling disorder.

The high TxGNN score (0.9995) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. No trials or publications were found for this indication, so the prediction should be treated as a hypothesis only.

**Other predictions worth noting:**
- **Absence epilepsy (L4)** has indirect evidence only (mainly status epilepticus protocols and case reports). GABAergic enhancement can also aggravate absence seizures in some settings.
- **Substance abuse/dependence (L4)**: the literature shows that barbiturates cause tolerance and dependence rather than treat it. These are safety signals, not therapeutic evidence, and the indication is not supported.
- **Prinzmetal angina, migraine disorder, Tourette syndrome, migraine with brainstem aura, obsolete bundle branch block, and nephrogenic syndrome of inappropriate antidiuresis** have no relevant clinical evidence. The few retrieved articles concern other substances or use thiopental only as an anaesthetic in animal experiments.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for trichotillomania.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8223422](https://pubmed.ncbi.nlm.nih.gov/8223422/) | 1993 | Cohort | Epilepsy Research | Thiopental test in 103 epilepsy surgery patients, using EEG beta activity and interictal spiking to localise dysfunction |
| [18759609](https://pubmed.ncbi.nlm.nih.gov/18759609/) | 2009 | Cohort | Journal of Neurosurgery | Seizure occurrence during intracranial pressure-targeted therapy in traumatic brain injury |
| [9805996](https://pubmed.ncbi.nlm.nih.gov/9805996/) | 1998 | Case report | Rinsho Shinkeigaku | Severe status epilepticus of frontal lobe origin treated with corticosteroids |
| [12446223](https://pubmed.ncbi.nlm.nih.gov/12446223/) | 2002 | Case report | Epileptic Disorders | Epilepsy surgery for status epilepticus caused by cortical dysplasia in an infant |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 15634 | Anesthal 500mg Injection | Vial of 5 ml Injection | Valid |
| 17255 | Anesthal 1gm Injection | Vial of 20 ml Injection | Valid |
| 110258 | Intraval Sodium Injection | Vial of 1 Injection | Valid |
| 111797 | Ithiofast Injection | Vial of 1 Injection | Valid |
| 175466 | Pentothal Injection | Vial of 2 ml Injection | Valid |
| 216103 | Thiopental 500mg Injection | Vial of 1 Injection | Valid |
| 219251 | Thiopental 1gm Injection | Vial of 1 Injection | Valid |
| 220518 | Thipen 500mg Injection | Vial of 1 Injection | Valid |
| 223869 | Thioz 500mg Infusion | Bottle of 1 Infusion | Valid |
| 223873 | Thipen 1gm Injection | Vial of 1 Injection | Valid |
| 225837 | Thiotal 500mg Injection | Vial of 3 ml Injection | Valid |
| 226180 | Thioz 1gm Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, thiopental is recorded as injectable and infusion products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-thiopental-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 12 registrations are valid single-ingredient injectable or infusion products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-thiopental-1 -->

<!-- review:begin in-lf-20261225-thiopental-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Thiopental the data hold 12 product entries; entries not marked as discontinued: 12; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 7 |
| Pack and dosage form | bottle of 1 Infusion | 1 |
| Pack and dosage form | vial of 20 ml Injection | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | vial of 3 ml Injection | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Thiopental Sodium (500mg) | 6 |
| Strength (first ingredient only, as recorded) | Thiopental Sodium (1gm) | 5 |
| Strength (first ingredient only, as recorded) | Thiopental Sodium (1000mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 12 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-thiopental-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: Kidney disease and kidney failure, uraemia, liver disease, gallbladder disease, asthma (including intrinsic and allergic), hypotensive disorder, anaemia, adrenal insufficiency (including Addison disease and congenital adrenal hyperplasia), myasthenia gravis and neuromuscular junction disease, variegate porphyria, acute intermittent porphyria, and myxedema/hypothyroidism.
- **Drug Interactions**: 45 interactions were identified in total. The main ones are:
  - **Major**: Ethanol, Warfarin
  - **Moderate**: Morphine, Codeine, Hydrocodone, Dextromethorphan, Dronabinol, Nabilone, Cetirizine, Doxycycline, Methylene blue, Nitisinone, Iodide I-131, Iodide I-123, Carbinoxamine, Clemastine
- **Dependence liability**: The literature retrieved for the dependence indication shows barbiturates can cause tolerance and physical dependence.

Please refer to the package insert for label warnings, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The trichotillomania prediction rests on a model score alone, with no trials, no literature and no plausible mechanistic link. The only direction with some credibility, frontal lobe epilepsy, is essentially an extension of thiopental's existing anticonvulsant use and is supported only by indirect or anecdotal evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator or manufacturers (currently a blocking gap for safety screening)
- Detailed mechanism of action data (e.g. from DrugBank)
- For frontal lobe epilepsy, a focused review of controlled evidence on thiopental in refractory seizures, which could be treated as a research question
- Confirmation of the approved indications on the India registrations, as the licence records carry no indication text
- Route and dosing compatibility assessment, since all products are injectable and any chronic indication would need a suitable formulation

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All 12 registrations are valid single-ingredient injectable or infusion products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL738 (thiopental sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL738) |
| 2026-12-25 | Registration facts for India (counted over 12 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

