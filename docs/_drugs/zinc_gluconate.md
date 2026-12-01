---
layout: default
title: Zinc Gluconate
parent: Model Prediction Only (L5)
nav_order: 906
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Zinc gluconate"
predicted_indications: ["anemia of prematurity", "injury", "cell proliferation disorder", "florid cemento-osseous dysplasia", "segmental odontomaxillary dysplasia", "perinatal disease", "radiation or chemically induced disorder", "disease by subcellular system affected", "iatrogenic disease", "regional odontodysplasia"]
description: "Zinc Gluconate: predicted new indication Anemia of prematurity (evidence level L5). In India: 9 listed products (9 not discontinued)"
---

# Zinc Gluconate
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

## Zinc Gluconate: Anemia of prematurity
{: .text-alpha }

## One-Sentence Summary

Zinc gluconate is a zinc salt, and it is marketed in India as oral zinc products.
The TxGNN model predicts it may be useful for **anemia of prematurity** (score 0.9994), but **no clinical trials and no publications** were found for this indication, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Anemia of prematurity |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (9 of 9) – CDSCO approval status is not included in this data |
| Number of Listed Products | 9 (valid: 9) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for zinc gluconate: "Zinc is an essential trace element. Zinc functions as a cofactor of various enzymes including DNA polymerases, RNA polymerases, alcohol dehydrogenase, and alkaline phosphatases. Zinc is a coordinator of protein structural folding, such as folding of “Zinc finger” motif that interacts with a variety of proteins, lipids, and nucleic acids." ([DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757), label version 2026-03-04; accessed 2026-11-19.) Zinc is an essential trace element involved in many enzymatic processes, including erythropoiesis and the balance of iron and copper in the body. This gives a plausible biological link to anemia in premature infants.

The original indications (ascorbic acid deficiency and scurvy) are nutritional deficiencies, and anemia of prematurity is also partly related to nutrient status. That is a loose conceptual connection, not direct evidence. The prediction has not been tested in any trial or publication compiled for this report. Note also that chronic excess zinc is known to cause copper-deficiency anemia (see the case report PMID 12728841 in the data), so the direction of effect on blood parameters needs careful study.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 4450 | Adrovit Z Syrup | Bottle of 30 ml Syrup | Valid |
| 109187 | IZinc Oral Suspension | Bottle of 100 ml Oral Suspension | Valid |
| 113921 | Jink Syrup | Bottle of 100 ml Oral Solution | Valid |
| 215980 | T-Zinc Syrup | Bottle of 100 ml Oral Solution | Valid |
| 223034 | Tedyzin Syrup Mango | Bottle of 100 ml Syrup | Valid |
| 246658 | Zioral Drops | Bottle of 15 ml Oral Drops | Valid |
| 248473 | Zincotus Syrup | Bottle of 100 ml Syrup | Valid |
| 249882 | Zincorun Oral Solution | Bottle of 100 ml Oral Solution | Valid |
| 249889 | Zincium Oral Syrup | Bottle of 60 ml Syrup | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, zinc gluconate is recorded as oral syrups, suspensions, solutions and drops. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-zinc_gluconate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 9 registrations are valid single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-zinc_gluconate-1 -->

## Safety Considerations

- **Drug Interactions**: 103 interactions were recorded. Most listed ones are Minor (for example abatacept, adalimumab, hydrocortisone, dexamethasone). The Moderate ones include alendronic acid, risedronic acid, ibandronate, tetracycline and baloxavir marboxil. These are consistent with zinc reducing the absorption of some drugs, so dosing should be separated in time.
- **Knowledge-graph contraindication signals** (not label text): hypertension, rheumatoid arthritis, systemic lupus erythematosus, multiple sclerosis, allergic rhinitis, blood coagulation disease, sickle cell anemia, iron metabolism diseases (hereditary hemochromatosis, hemosiderosis), Wilson disease, primary hyperoxaluria, asthma, diarrheal disease, HIV/AIDS and leukemia. These need verification against the package insert.
- **Other safety signals in the literature**: intranasal zinc gluconate has been linked to loss of smell (anosmia), and chronic excessive zinc intake can cause copper-deficiency anemia. Both are relevant to any new use, particularly in infants.

Package insert warnings and contraindications for the Indian products were not available and should be obtained.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for anemia of prematurity is supported only by the TxGNN score, with no trials or literature. The broader zinc-related literature for the other predicted indications is mostly animal or mechanistic work, and the safety record includes anemia from zinc excess in humans.

**To proceed, the following is needed:**
- A literature and trial search specific to zinc supplementation in preterm infants and anemia of prematurity
- Mechanism of action data (for example from DrugBank)
- Package insert warnings and contraindications from the Indian regulator's records
- A dose and copper-status safety assessment for neonates and preterm infants
- Confirmation of the original approved indications, since the licence records contain no indication text

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: zinc sulfate prescribing information, Camber Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=49698d00-f44b-4b1f-ae34-6b9067911757) |
| 2026-12-01 | "All 9 registrations are valid single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

