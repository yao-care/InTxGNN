---
layout: default
title: Eptifibatide
parent: Model Prediction Only (L5)
nav_order: 317
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Eptifibatide: predicted new indication Rheumatoid arthritis (evidence level L5). Approved use: Acute coronary syndrome"
monitor_inn: "Eptifibatide"
predicted_indications: ["rheumatoid arthritis", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin E disease syndrome", "sickle cell-hemoglobin d disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "sickle cell-hemoglobin c disease syndrome", "hemoglobinopathy", "female breast carcinoma", "beta-thalassemia with other manifestations", "partial deletion of the short arm of chromosome 16"]
---

# Eptifibatide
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

## Eptifibatide: From Acute Coronary Syndrome to Rheumatoid Arthritis
{: .text-alpha }

## One-Sentence Summary

Eptifibatide is a glycoprotein IIb/IIIa antagonist originally used to treat acute coronary syndrome.
The TxGNN model's top-ranked prediction is **rheumatoid arthritis**, but this prediction rests on the model alone, with **no clinical trials** and **no publications** supporting it.
The best-supported alternative direction is **hemoglobinopathy (sickle cell disease)**, backed by **1 clinical trial** and **4 publications**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Acute coronary syndrome |
| Predicted New Indication | Rheumatoid arthritis |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 (model prediction only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for eptifibatide: "Eptifibatide reversibly inhibits platelet aggregation by preventing the binding of fibrinogen, von Willebrand factor, and other adhesive ligands to GP IIb/IIIa. When administered intravenously, eptifibatide inhibits ex vivo platelet aggregation in a dose- and concentration-dependent manner." ([DailyMed: eptifibatide prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0781dae-3ef6-4cab-b084-01d2e45f3764), label version 2026-10-02; accessed 2026-11-19.) Based on known information, eptifibatide is a GP IIb/IIIa (αIIbβ3 integrin) antagonist that blocks platelet aggregation. Its efficacy in acute coronary syndrome is established, and mechanistically it may be applicable to conditions in which platelet activation drives disease.

For rheumatoid arthritis, the link is speculative: platelets contribute to synovial inflammation, but no trials or literature support this use. Patients with rheumatoid arthritis often take NSAIDs and corticosteroids, which adds to the bleeding risk of an antiplatelet drug.

Among the other predictions, **hemoglobinopathy (sickle cell disease)** has the most coherent rationale. Activated platelets and GP IIb/IIIa-mediated adhesion contribute to microvascular occlusion and inflammation during vaso-occlusive crises, and eptifibatide blocks this pathway. Several other sickle cell genotypes (HbSD, HbSE, HbSC, HbF-persistence, sickle-beta-thalassemia) share this biology but have no genotype-specific data. Female breast carcinoma has preclinical support only. Beta-thalassemia has only a speculative link through hypercoagulability. Partial deletion of the short arm of chromosome 16 has no plausible pharmacological mechanism, and its high score likely reflects network proximity.

---

## Clinical Trial Evidence

No clinical trials are registered for the top-ranked indication (rheumatoid arthritis). The only related trial was found for hemoglobinopathy (sickle cell disease):

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00834899](https://clinicaltrials.gov/study/NCT00834899) | Phase 1/2 | Terminated | 13 | Randomized, double-blind, placebo-controlled safety study of eptifibatide for acute pain episodes in sickle cell disease. Directly relevant, but terminated early and underpowered, so it cannot establish efficacy. |

---

## Literature Evidence

No publications are linked to rheumatoid arthritis. The following are linked to the related predictions:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17916103](https://pubmed.ncbi.nlm.nih.gov/17916103/) | 2007 | Phase I study | Br J Haematol | Safety and pharmacodynamics of eptifibatide in four steady-state sickle cell anaemia patients, based on the rationale that platelet reactivity and CD40L play a role similar to that in ACS. |
| [23973010](https://pubmed.ncbi.nlm.nih.gov/23973010/) | 2013 | Pilot clinical study | Thromb Res | Pilot evaluation of safety and efficacy of eptifibatide during acute painful episodes in sickle cell disease. |
| [29322543](https://pubmed.ncbi.nlm.nih.gov/29322543/) | 2018 | Biomarker study (secondary analysis) | Am J Hematol | Effect of eptifibatide on inflammation markers during acute pain episodes in sickle cell disease. |
| [22156199](https://pubmed.ncbi.nlm.nih.gov/22156199/) | 2012 | In vitro model | J Clin Invest | Microfluidic model of microvascular occlusion and thrombosis in hematologic diseases such as sickle cell disease. |
| [25090985](https://pubmed.ncbi.nlm.nih.gov/25090985/) | 2015 | In vitro cell-line study | Curr Drug Targets | Eptifibatide and abciximab showed proapoptotic effects in MCF-7 breast cancer cells. |
| [33522559](https://pubmed.ncbi.nlm.nih.gov/33522559/) | 2021 | Preclinical organ-on-chip | Lab Chip | Inhibition of integrin β3 affected breast cancer cell extravasation in a metastatic niche model. |
| [24678072](https://pubmed.ncbi.nlm.nih.gov/24678072/) | 2005 | Tolerability/feasibility study | Curr Ther Res | Eptifibatide in ACS patients at high cardiovascular risk. It does not test HbSC disease and is not direct evidence for that indication. |

---

## India Market Information

Eptifibatide is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not listed for these products.

<!-- review:begin in-lic-20261201p-eptifibatide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eptifibatide is marketed in India under 20 valid single-ingredient registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-eptifibatide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 48418 | Clotide 20mg Injection | Vial of 10 ml Injection | Valid |
| 73745 | Eptiflo Injection | Vial of 10 ml Injection | Valid |
| 77081 | Eptifab 0.75mg/ml Infusion | Bottle of 100 ml Infusion | Valid |
| 79961 | Eptiflo 0.75mg/ml Infusion | Bottle of 100 ml Infusion | Valid |
| 83167 | Eptigrilin 20mg Injection | Vial of 10 ml Injection | Valid |
| 83270 | Eptibind 0.75mg/ml Infusion | Bottle of 100 ml Infusion | Valid |
| 83271 | Eptibind 20mg Injection | Vial of 10 ml Injection | Valid |
| 83357 | Eptide 20mg Injection | Vial of 10 ml Injection | Valid |
| 83539 | Eptiba Infusion | Bottle of 100 ml Infusion | Valid |
| 83540 | Eptiba 20mg Injection | Vial of 10 ml Injection | Valid |
| 83934 | Eptigrilin 0.75mg/ml Infusion | Bottle of 100 ml Infusion | Valid |
| 87800 | Fleta Bolus 20mg Injection | Vial of 10 ml Injection | Valid |
| 108424 | Intiflo 20mg Injection | Vial of 10 ml Injection | Valid |
| 108485 | Intiflo 0.75mg/ml Infusion | Bottle of 100 ml Infusion | Valid |
| 109891 | Integrilin Injection | Bottle of 100 ml Infusion | Valid |
| 113111 | Intifyrex-Taj 2mg/ml Injection | Vial of 10 ml Injection | Valid |
| 113413 | Interiglin 20mg Injection | Vial of 10 ml Injection | Valid |
| 113698 | Intifyrex-Taj 0.75mg Injection | Vial of 100 ml Injection | Valid |
| 231301 | Unigrilin 75 Injection | Vial of 100 ml Injection | Valid |
| 232044 | Unigrilin 20mg Injection | Vial of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are injectable or infusion forms.

---

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: thrombocytopenia, blood coagulation disease, impaired renal function disease.
- **Drug Interactions**: 100 interactions were identified. Notable ones:
  - **Major**: deferasirox, ibritumomab tiuxetan, tositumomab (I-131)
  - **Moderate**: acetylsalicylic acid, dexfenfluramine, fenfluramine, sibutramine
- **Bleeding risk**: this is the key concern for any new use, especially in rheumatoid arthritis (concurrent NSAIDs and corticosteroids) and oncology patients.

Package insert warnings and contraindications were not available. Please refer to the package insert for the full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, rheumatoid arthritis, is supported only by the model score (L5), with no trials or literature. The sickle cell direction is mechanistically coherent (L2) but rests on small early-phase studies, and the only randomized trial was terminated with 13 participants.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India product labels (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- For rheumatoid arthritis: any preclinical or clinical evidence, plus a bleeding-risk assessment with NSAIDs and corticosteroids
- For sickle cell disease: a better-powered efficacy trial and a bleeding-safety plan, as a possible research question
- Assessment of route compatibility (the drug is available only as injection or infusion) for each candidate indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: eptifibatide prescribing information, Avenacy, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0781dae-3ef6-4cab-b084-01d2e45f3764) |
| 2026-12-01 | "Eptifibatide is marketed in India under 20 valid single-ingredient registrations." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

