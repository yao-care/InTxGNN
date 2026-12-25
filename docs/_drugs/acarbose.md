---
layout: default
title: Acarbose
parent: Model Prediction Only (L5)
nav_order: 15
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Acarbose"
predicted_indications: ["classic stiff person syndrome", "focal stiff limb syndrome", "thiamine-responsive dysfunction syndrome", "opsismodysplasia", "drug-induced localized lipodystrophy", "centrifugal lipodystrophy", "pressure-induced localized lipoatrophy", "idiopathic localized lipodystrophy", "pancreatic agenesis"]
description: "Acarbose: predicted new indication Classic stiff person syndrome (evidence level L5). In India: at least 20 listed products"
---

# Acarbose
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

## Acarbose: Classic stiff person syndrome
{: .text-alpha }

## One-Sentence Summary

Acarbose is an intestinal alpha-glucosidase inhibitor, originally used to treat type 2 diabetes mellitus.
The TxGNN model predicts it may be effective for **classic stiff person syndrome**,
but **no clinical trials and no related publications** currently support this prediction, so it remains a computational signal only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Classic stiff person syndrome |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for acarbose: "In contrast to sulfonylureas, Acarbose Tablets do not enhance insulin secretion. The antihyperglycemic action of acarbose results from a competitive, reversible inhibition of pancreatic alpha-amylase and membrane-bound intestinal alpha-glucoside hydrolase enzymes." ([DailyMed: acarbose prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ba7a072-03b0-41f2-be7a-101145bdef3a), label version 2026-08-11; accessed 2026-11-19.) Based on known information, acarbose is an alpha-glucosidase inhibitor that acts in the gut, slowing carbohydrate digestion and reducing post-meal blood glucose rises. Its efficacy in type 2 diabetes is established.

A plausible mechanistic link to stiff person syndrome is not evident. Stiff person syndrome is an autoimmune neurological disorder involving the GABAergic system and anti-GAD65 antibodies. The only conceivable connection is that GAD-antibody-related autoimmune diabetes can co-occur with it. That is an association between diseases, not evidence that acarbose treats the neurological condition. The high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The next-ranked predictions show the same pattern:

- **Focal stiff limb syndrome** (0.9965): likely driven by its proximity to stiff person syndrome. No mechanism has been identified.
- **Thiamine-responsive dysfunction syndrome** (0.9962): overlaps with diabetes, but acarbose would not address the underlying thiamine transporter defect.
- **Opsismodysplasia** (0.9962): a rare skeletal dysplasia with no recognised link to glucosidase inhibition.
- **Localized lipodystrophies** (0.9917 to 0.9924): any link would be indirect, via glucose and lipid metabolism.
- **Pancreatic agenesis** (0.9916): the only prediction with retrieved literature, but none of it is disease-specific. Patients need insulin and enzyme replacement, which acarbose cannot replace.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top-ranked prediction (classic stiff person syndrome).

Literature was retrieved only for the ninth-ranked prediction, pancreatic agenesis. It is general diabetes material, and none of it evaluates acarbose in that condition. The most relevant items are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21697254](https://pubmed.ncbi.nlm.nih.gov/21697254/) | 2011 | Review | J Clin Endocrinol Metab | Preserving β-cell function as the key to preventing progression from prediabetes to type 2 diabetes |
| [9506190](https://pubmed.ncbi.nlm.nih.gov/9506190/) | 1998 | Review | Adv Intern Med | Overview of type 2 diabetes and its metabolic abnormalities |
| [12877088](https://pubmed.ncbi.nlm.nih.gov/12877088/) | 2003 | Review | Nihon Rinsho | Alpha-glucosidase inhibitors for postprandial hyperglycaemia in hypertensive type 2 diabetes |
| [15449970](https://pubmed.ncbi.nlm.nih.gov/15449970/) | 2004 | Review | Am J Cardiovasc Drugs | Links between heart failure and impaired glucose metabolism |
| [10094112](https://pubmed.ncbi.nlm.nih.gov/10094112/) | 1999 | Preclinical (animal study) | Metabolism | Acarbose prevented and reversed metabolic abnormalities in the OLETF diabetic rat |
| [30572448](https://pubmed.ncbi.nlm.nih.gov/30572448/) | 2018 | Case report | Medicine | Three cases of insulin autoimmune syndrome |
| [34562871](https://pubmed.ncbi.nlm.nih.gov/34562871/) | 2021 | Case report | Diabetes Metab Syndr | Continuous glucose monitoring and rituximab in insulin autoimmune syndrome |

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. All are oral tablets (strips of 10). The data compiled for this report contain no approved indication text.

<!-- review:begin in-lic-20261201p-acarbose-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty single-ingredient registrations are valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-acarbose-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 4810 | AC Z Tablet | Strip of 10 tablets | Valid |
| 6328 | AC 50mg Tablet | Strip of 10 tablets | Valid |
| 10940 | Acobose 25mg Tablet | Strip of 10 tablets | Valid |
| 13738 | AC Bose 25 Tablet | Strip of 10 tablets | Valid |
| 13805 | Acarjohn 25 Tablet | Strip of 10 tablets | Valid |
| 16668 | Acose 25mg Tablet | Strip of 10 tablets | Valid |
| 24270 | Acarwin 50mg Tablet | Strip of 10 tablets | Valid |
| 46631 | Cgbose 50mg Tablet | Strip of 10 tablets | Valid |
| 49941 | Cgbose 25mg Tablet | Strip of 10 tablets | Valid |
| 51500 | Carzibo 50 Tablet | Strip of 10 tablets | Valid |
| 59993 | DavaIndia Acarbose 25mg Tablet | Strip of 10 tablets | Valid |
| 60608 | Disorb 50mg Tablet | Strip of 10 tablets | Valid |
| 94291 | Glucobay 25 Tablet | Strip of 10 tablets | Valid |
| 97063 | Glucobose 50mg Tablet | Strip of 10 tablets | Valid |
| 99466 | Glucohox 25mg Tablet | Strip of 10 tablets | Valid |
| 100559 | Gluboss 25mg Tablet | Strip of 10 tablets | Valid |
| 119124 | Karbocheck 25mg Tablet | Strip of 10 tablets | Valid |
| 146926 | Movacarb 25mg Tablet | Strip of 10 tablets | Valid |
| 212058 | Subase 50mg Tablet | Strip of 10 tablets | Valid |
| 251302 | Zebay 25mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-acarbose-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Acarbose the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 20 |
| Strength (first ingredient only, as recorded) | Acarbose (25mg) | 12 |
| Strength (first ingredient only, as recorded) | Acarbose (50mg) | 7 |
| Strength (first ingredient only, as recorded) | Acarbose (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-acarbose-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph** (not label text): kidney disease, pyoureter, liver disease, gallbladder disease, cirrhosis of liver, inflammatory bowel disease, hypoglycemia, and injury.
- **Drug Interactions**: 371 interactions were recorded. The first 20 reviewed include these moderate-level ones:
  - Acetazolamide
  - Salbutamol
  - Aloe Vera Leaf
  - Alpelisib
  - Amprenavir
  - Aripiprazole
  - Asenapine
  - Asparaginase (both forms)
  - Atazanavir
  - Bedaquiline
  - Bendroflumethiazide
  - Benzphetamine
  - Benzthiazide
  - Betamethasone

  Minor-level ones include albiglutide, alclometasone (topical), lipoic acid, amcinonide, and anisindione.

Please also refer to the package insert for the full safety profile. Label warnings and contraindications were not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a computational score. There are no clinical trials or publications for classic stiff person syndrome. Acarbose acts in the gut, and no plausible mechanism links it to this autoimmune neurological disorder. The other top-ranked predictions have the same weakness.

**To proceed, the following is needed:**
- Mechanism of action data for acarbose (for example, from DrugBank)
- Package insert warnings and contraindications from the India regulatory source, needed for safety screening
- Any preclinical or clinical rationale linking alpha-glucosidase inhibition to stiff person syndrome or the GABAergic/anti-GAD65 pathway
- A systematic literature search specific to acarbose and each predicted disease before reconsidering

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: acarbose prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1ba7a072-03b0-41f2-be7a-101145bdef3a) |
| 2026-12-01 | "Twenty single-ingredient registrations are valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

