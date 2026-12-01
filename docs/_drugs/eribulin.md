---
layout: default
title: Eribulin
parent: Model Prediction Only (L5)
nav_order: 319
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Eribulin: predicted new indication Autosomal recessive familial Mediterranean fever (evidence level L5). Approved use: Liposarcoma"
monitor_inn: "Eribulin"
predicted_indications: ["autosomal recessive familial Mediterranean fever", "dermatofibrosarcoma protuberans", "pleural mesothelioma", "malignant peritoneal mesothelioma", "pleural adenomatoid tumor", "pleural biphasic mesothelioma", "fibroblastic neoplasm", "pleural epithelioid mesothelioma", "heart fibrosarcoma"]
---

# Eribulin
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

## Eribulin: From Liposarcoma to Autosomal Recessive Familial Mediterranean Fever
{: .text-alpha }

## One-Sentence Summary

Eribulin is a microtubule-targeting cytotoxic chemotherapy, originally used for liposarcoma.
The TxGNN model (deep learning) predicts it may be effective for **autosomal recessive familial Mediterranean fever**, but **no clinical trials and no publications** currently support this prediction. The score comes from the TxGNN model and may reflect similarities the model learned between related diseases, not biological evidence.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Liposarcoma |
| Predicted New Indication | Autosomal recessive familial Mediterranean fever |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Eribulin is a synthetic analog of halichondrin B that inhibits microtubule dynamics. It is used in cytotoxic oncology. The mechanistic description relies on its known drug class. According to the Mechanism of Action section of the US FDA-approved prescribing information for eribulin: "Eribulin inhibits the growth phase of microtubules without affecting the shortening phase and sequesters tubulin into nonproductive aggregates. Eribulin exerts its effects via a tubulin-based antimitotic mechanism leading to G 2 /M cell-cycle block, disruption of mitotic spindles, and, ultimately, apoptotic cell death after prolonged mitotic blockage." ([DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822), label version 2025-11-07; accessed 2026-11-19.)

Familial Mediterranean fever is an autoinflammatory disease driven by dysregulation of the pyrin inflammasome. The standard therapy, colchicine, is also a microtubule-targeting agent. This shared target class may explain the high model score. However, eribulin binds tubulin differently from colchicine. Its cytotoxic profile is also unsuitable for a chronic, non-malignant condition. The score is therefore most likely a TxGNN model (deep learning) artifact rather than a true mechanistic signal.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

Eribulin is listed in the Indian Medicine Dataset as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text was not available for these registrations, so it is not shown.

<!-- review:begin in-lic-20261201s-eribulin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eribulin is marketed in India as an injectable. Eight valid single-ingredient registrations are on file." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-eribulin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 75256 | Embremma Injection | Vial of 2 ml Injection | Valid |
| 75269 | Eribilin Injection | Vial of 2 ml Solution for Injection | Valid |
| 75829 | Ebunat 0.5mg Injection | Vial of 1 Injection | Valid |
| 77600 | Epbriv 0.44mg Injection | Vial of 2 ml Injection | Valid |
| 78834 | Evaira Injection | Vial of 2 ml Injection | Valid |
| 104185 | Halaven 1mg Injection | Vial of 2 ml Injection | Valid |
| 135674 | Mitobulin Solution for Injection | Vial of 1 Solution for Injection | Valid |
| 220046 | Teceris Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (microtubule dynamics inhibitor) |
| Myelosuppression Risk | High. Neutropenia and thrombocytopenia appear among the knowledge-graph contraindication-related conditions |
| Emetogenicity Classification | Low to moderate (general drug-class knowledge) |
| Monitoring Items | CBC with differential, liver and renal function, electrolytes (including potassium), ECG/QT, and peripheral neuropathy assessment |
| Handling Protection | Must follow cytotoxic drug handling regulations |

## Safety Considerations

- **Conditions flagged in the knowledge graph (not label text)**: long QT syndrome (including familial), thrombocytopenia, neutropenia, agranulocytosis, potassium deficiency, peripheral neuropathy and other peripheral nervous system disease, and constipation disorder.
- **Drug Interactions**: 375 interactions were identified.
  - **Major**: dolasetron and cisapride, both QT-prolonging agents.
  - **Moderate**: ondansetron, palonosetron, clarithromycin, levofloxacin, metronidazole, tinidazole, famotidine, loperamide, rosuvastatin and simvastatin. Several laxatives and bowel-preparation agents also appear, such as bisacodyl, lactulose, lactitol, castor oil, sodium sulfate and polyethylene glycol.

Please refer to the package insert for label warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on model score alone (L5), with no trials or publications. The mechanistic link is weak, and a cytotoxic agent with significant myelosuppression and QT-related risks is a poor fit for a chronic autoinflammatory disease. Established therapies such as colchicine already exist.

**To proceed, the following is needed:**
- Any mechanistic or preclinical evidence linking eribulin to pyrin inflammasome regulation
- Detailed mechanism-of-action data
- Package insert warnings and contraindications from the India regulatory source
- A risk-benefit assessment for a non-malignant chronic indication

**Note on other predictions:** Among the other model predictions, **fibroblastic neoplasm** (rank 8, score 0.9936) has the strongest support. It has a completed Phase 2 trial of eribulin in advanced solitary fibrous tumor (ERASING, [NCT03840772](https://clinicaltrials.gov/study/NCT03840772), n=16) and supportive preclinical literature. Its results were not available, so efficacy is unconfirmed. If this evaluation is redirected toward oncology, that indication is the more promising candidate for follow-up.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the data compiled for this report, so the mechanistic description relies on its known drug class" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Halaven (eribulin mesylate) prescribing information, Eisai Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=31ce4750-ded5-4a0b-95e9-f229fa6bc822) |
| 2026-12-01 | "Eribulin is marketed in India as an injectable. Eight valid single-ingredient registration" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

