---
layout: default
title: Pantothenic Acid
parent: Model Prediction Only (L5)
nav_order: 643
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Pantothenic acid"
predicted_indications: ["congenital prothrombin deficiency", "ochronosis disorder", "glycerol metabolism disease", "folic acid deficiency anemia", "uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "urinary tract infection (disease)", "Ureaplasma urethritis", "gonococcal urethritis"]
description: "Pantothenic Acid: predicted new indication Congenital prothrombin deficiency (evidence level L5). In India: 1 listed product (1 not discontinued)"
---

# Pantothenic Acid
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

## Pantothenic Acid: Congenital prothrombin deficiency
{: .text-alpha }

## One-Sentence Summary

Pantothenic acid (vitamin B5) is a coenzyme A precursor; its original indications are ascorbic acid deficiency and scurvy.
The TxGNN model predicts it may be effective for **congenital prothrombin deficiency**, but this is a model prediction only, with **0 clinical trials** and **0 publications** supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, pantothenic acid is a B vitamin and the precursor of coenzyme A, which takes part in lipid and energy metabolism.

Congenital prothrombin deficiency is a monogenic defect of coagulation factor II. Pantothenic acid is not known to affect prothrombin synthesis or function, so no mechanistic link can be identified. The very high score (0.9996) reflects a computational association only and is not backed by any trial or publication.

### Other Predictions Considered

Eight further predictions were reviewed. None has trial evidence.

| Predicted Indication | Score | Evidence Level | Assessment |
|------|------|------|------|
| Ochronosis disorder | 0.9978 | L5 | No known role in homogentisic acid metabolism; Hold |
| Glycerol metabolism disease | 0.9977 | L5 | Only a loose link through coenzyme A; the retrieved papers are incidental metabolomics studies; Hold |
| Folic acid deficiency anemia | 0.9960 | L4 | Plausible nutritional link, but evidence is old and indirect; research question |
| Uterine inflammatory disease | 0.9914 | L5 | One 2026 mouse study; no human data; research question |
| Xanthogranulomatous pyelonephritis | 0.9910 | L5 | No rationale; Hold |
| Urinary tract infection | 0.9910 | L5 | Retrieved papers are unrelated; Hold |
| Gonococcal urethritis | 0.9910 | L5 | No antibacterial role; Hold |
| Ureaplasma urethritis | 0.9910 | L5 | No antibacterial role; Hold |

Of these, folic acid deficiency anemia and uterine inflammatory disease have the most plausible rationale. Folate is the established treatment for the former, so pantothenic acid would at most be adjunctive.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For the top-ranked prediction (congenital prothrombin deficiency), currently no related literature is available.

The literature found for the next most relevant predictions is listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [41223999](https://pubmed.ncbi.nlm.nih.gov/41223999/) | 2026 | Preclinical (mouse) | Mucosal Immunology | Pantothenic acid alleviated vagotomy-induced endometrial injury in mice (uterine inflammatory disease) |
| [3724048](https://pubmed.ncbi.nlm.nih.gov/3724048/) | 1986 | Review | Laboratory Animal Science | Review of nutritional deficiency anemias in nonhuman primates, including pantothenic acid and folic acid deficiency |
| [21021037](https://pubmed.ncbi.nlm.nih.gov/21021037/) | 1946 | Historical study | Nutrition Reviews | Anemia and granulocytopenia in relation to pantothenic acid and folic acid deficiencies |
| [21929634](https://pubmed.ncbi.nlm.nih.gov/21929634/) | 2011 | Review | Maternal & Child Nutrition | Fortified foods in pregnancy and lactation and their effect on nutritional status |

The five papers retrieved for glycerol metabolism disease are metabolomics or microbiota profiling studies. The two papers retrieved for urinary tract infection are a case series on a multivitamin transporter deficiency and a zoledronic acid case report. These appear to be incidental keyword matches and are not listed as evidence.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 153595 | Nervic-Plus Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-pantothenic_acid-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pantothenic Acid the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Calcium Pantothenate (12.5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pantothenic_acid-1 -->

## Safety Considerations

- **Knowledge-graph contraindication signals** (from drug-disease relationships in the knowledge graph, not from label text): kidney disease, pyoureter, sickle cell anemia, hereditary persistence of fetal hemoglobin, primary hyperoxaluria, hereditary hemochromatosis, hemosiderosis, iron metabolism disease, Wilson disease.

No package insert warnings, contraindications or drug interaction data were available. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, congenital prothrombin deficiency, has no mechanistic link, no clinical trials and no literature. It is supported only by a model score. Of the alternatives, folic acid deficiency anemia and uterine inflammatory disease are worth follow-up as research questions, but neither has human evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator (a blocking gap for safety screening)
- Mechanism of action data for pantothenic acid
- Human clinical evidence for any candidate indication, with priority on folic acid deficiency anemia and uterine inflammatory disease
- Review of the knowledge-graph contraindication signals, especially kidney disease and iron metabolism disorders
- Route compatibility assessment: the only registered product is an injectable multi-ingredient-style brand, and its approved indication text is not available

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

