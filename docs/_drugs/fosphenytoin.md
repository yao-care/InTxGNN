---
layout: default
title: Fosphenytoin
parent: Model Prediction Only (L5)
nav_order: 382
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Fosphenytoin: predicted new indication Conjunctivitis (evidence level L5). Approved use: Epilepsy"
monitor_inn: "Fosphenytoin"
predicted_indications: ["conjunctivitis", "nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome", "manic bipolar affective disorder", "myositis fibrosa", "idiopathic granulomatous myositis", "fibromyalgia"]
---

# Fosphenytoin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Fosphenytoin: From Epilepsy and Status Epilepticus to Conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Fosphenytoin is an injectable prodrug of phenytoin, originally used to treat epilepsy and status epilepticus.
The TxGNN model's top-ranked prediction is **conjunctivitis** (score 0.9936). The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, with **0 clinical trials** and **0 publications** supporting it.
The only candidate with any published evidence is **manic bipolar affective disorder** (1 publication from 2003), which is a research question rather than an established use.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Epilepsy; status epilepticus |
| Predicted New Indication | Conjunctivitis (top-ranked) |
| TxGNN Prediction Score | 0.9936 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (10 of 10) – CDSCO approval status is not included in this data |
| Number of Listed Products | 10 (valid: 10) |
| Recommended Decision | Hold |

Other predicted indications from the same analysis:

| Rank | Predicted Indication | TxGNN Score | Evidence Level | Recommendation |
|------|------|------|------|------|
| 2 | Nephrogenic syndrome of inappropriate antidiuresis | 0.9928 | L5 | Hold |
| 3 | Tourette syndrome | 0.9922 | L5 | Hold |
| 4 | Manic bipolar affective disorder | 0.9918 | L5 | Research Question |
| 5 | Myositis fibrosa | 0.9902 | L5 | Hold |
| 6 | Idiopathic granulomatous myositis | 0.9902 | L5 | Hold |
| 7 | Fibromyalgia | 0.9902 | L5 | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fosphenytoin: "Fosphenytoin is a prodrug of phenytoin and accordingly, its anticonvulsant effects are attributable to phenytoin. The precise mechanism by which phenytoin exerts its therapeutic effect has not been established but is thought to involve the voltage-dependent blockade of membrane sodium channels resulting in a reduction in sustained high-frequency neuronal discharges." ([DailyMed: Cerebyx (fosphenytoin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4c36fad-0ba2-4cd4-9c5e-dcf843f38a5a), label version 2025-08-28; accessed 2026-11-19.) Based on known information, fosphenytoin is a prodrug of phenytoin, a voltage-gated sodium channel blocker used for seizure control. Its efficacy in epilepsy and status epilepticus is established.

For the top-ranked prediction, **conjunctivitis**, no clear mechanistic link was identified. Systemic sodium channel blockade has no established role in infectious or allergic conjunctivitis. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence, so it should be read with caution.

The most plausible candidate is **manic bipolar affective disorder**. Anticonvulsants with sodium channel activity (carbamazepine, valproate, lamotrigine) are established mood stabilizers, so reducing neuronal hyperexcitability is a reasonable hypothesis for an antimanic effect. However, phenytoin itself has not been established as an effective antimanic agent.

The remaining candidates have weak or no mechanistic support:
- **Nephrogenic syndrome of inappropriate antidiuresis**: caused by gain-of-function variants in the vasopressin V2 receptor. Phenytoin's inhibition of ADH release would not act on a constitutively active receptor.
- **Tourette syndrome**: sodium channel blockade could theoretically reduce hyperexcitability, but current standards of care act through different mechanisms, and an intravenous-only prodrug is impractical for a chronic condition.
- **Myositis fibrosa and idiopathic granulomatous myositis**: no known role for sodium channel blockade in fibrosis or immune-mediated inflammation. Phenytoin-related hypersensitivity reactions and connective tissue effects argue against benefit.
- **Fibromyalgia**: related anticonvulsants (pregabalin, gabapentin) act on calcium channel subunits, not sodium channels. Parenteral dosing and a large interaction burden make chronic use unfavorable.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked prediction (conjunctivitis) or any of the other predicted indications.

---

## Literature Evidence

No literature is available for conjunctivitis. The only publication identified across the predicted indications relates to manic bipolar affective disorder:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12716241](https://pubmed.ncbi.nlm.nih.gov/12716241/) | 2003 | Unclassified (likely small exploratory clinical study) | The Journal of Clinical Psychiatry | Tested whether intravenous high-dose fosphenytoin, a phenytoin prodrug with few cardiac or local vein side effects, has acute antimanic effects. Design and size are not confirmed. |

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 84397 | Fosolin 75mg Injection | Vial of 2 ml Injection | Valid |
| 84468 | Fosolin 150mg Injection | Vial of 2 ml Injection | Valid |
| 85048 | Fosphen 150mg Injection | Vial of 2 ml Injection | Valid |
| 86034 | Fosolin 750mg Injection | Vial of 10 ml Injection | Valid |
| 87299 | Fosphen 75mg Injection | Vial of 10 ml Injection | Valid |
| 88578 | Fosentin 75mg Injection | Vial of 2 ml Injection | Valid |
| 88923 | Fosentin 10mg Injection | Vial of 10 ml Injection | Valid |
| 148349 | Milorgen 75mg/ml Injection | Vial of 2 ml Injection | Valid |
| 148755 | Milorgen 75mg/ml Injection | Vial of 10 ml Injection | Valid |
| 151590 | Neofost 75mg Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, fosphenytoin is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-fosphenytoin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Ten valid single-ingredient registrations are on record. All products are injectables." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-fosphenytoin-1 -->

---

<!-- review:begin in-lf-20261225-fosphenytoin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fosphenytoin the data hold 10 product entries; entries not marked as discontinued: 10; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 2 ml Injection | 6 |
| Pack and dosage form | vial of 10 ml Injection | 4 |
| Strength (first ingredient only, as recorded) | Fosphenytoin (75mg) | 4 |
| Strength (first ingredient only, as recorded) | Fosphenytoin (150mg) | 2 |
| Strength (first ingredient only, as recorded) | Fosphenytoin (75mg/ml) | 2 |
| Strength (first ingredient only, as recorded) | Fosphenytoin (750mg) | 1 |
| Strength (first ingredient only, as recorded) | Fosphenytoin (10mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 10 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fosphenytoin-1 -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: Conditions flagged for fosphenytoin include:
  - Cardiac: long QT syndrome (including familial), torsades de pointes, sudden cardiac arrest, heart conduction disease, atrioventricular block, Adams-Stokes syndrome, hypotensive disorder.
  - Haematological: thrombocytopenia, leukopenia, pancytopenia, agranulocytosis, neutropenia (including congenital forms).
  - Organ disease: kidney disease, liver disease, gallbladder disease.
  - Other: systemic lupus erythematosus, substance abuse/dependence, hyperphosphatemia.
- **Drug Interactions**: 306 interactions are recorded. Examples from the retrieved list:
  - **Major**: cimetidine, eliglustat.
  - **Moderate**: acarbose, famotidine, ranitidine, doxycycline, hydrocortisone, clarithromycin, aprepitant, calcitriol, and others.
  - **Minor**: acetylsalicylic acid.

Please also refer to the package insert for label warnings and contraindications, which were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction (conjunctivitis) has no clinical trials, no literature, and no plausible mechanism, so it is supported by model output alone (L5). The only signal of interest is in manic bipolar affective disorder, where a single 2003 study of uncertain design exists. That is best treated as a research question rather than a repurposing candidate.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Full-text review of PMID 12716241 to confirm study design, size and outcomes
- Preclinical or clinical evidence for any candidate indication, with route-compatibility assessment (all marketed products are injectables)
- A cardiovascular and haematological safety plan, given the infusion-related cardiac risks and the number of flagged interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data for fosphenytoin is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cerebyx (fosphenytoin sodium) prescribing information, Pfizer Laboratories Div Pfizer Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d4c36fad-0ba2-4cd4-9c5e-dcf843f38a5a) |
| 2026-12-01 | "Ten valid single-ingredient registrations are on record. All products are injectables." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 10 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

