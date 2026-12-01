---
layout: default
title: Paliperidone
parent: Model Prediction Only (L5)
nav_order: 638
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Paliperidone: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). Approved use: Schizophrenia (also psychotic disorder, schizophreniform disorder…"
monitor_inn: "Paliperidone"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "myopia X-linked", "syndromic myopia", "hydranencephaly (disease)", "congenital disorder of glycosylation with defective fucosylation", "myopia 26, X-linked, female-limited", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "atypical glycine encephalopathy"]
---

# Paliperidone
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

## Paliperidone: From Schizophrenia to Retinal Dystrophy with or without Extraocular Anomalies
{: .text-alpha }

## One-Sentence Summary

Paliperidone is an antipsychotic originally used to treat schizophrenia and related psychotic disorders.
The TxGNN model predicts it may be effective for **retinal dystrophy with or without extraocular anomalies**, but this is a **model prediction only**, with **0 clinical trials** and **0 publications** supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Schizophrenia (also psychotic disorder, schizophreniform disorder, schizoaffective disorder, mental disorder) |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (17 of 17) – CDSCO approval status is not included in this data |
| Number of Listed Products | 17 (valid: 17) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for paliperidone: "Paliperidone is the major active metabolite of risperidone. The mechanism of action of paliperidone in schizophrenia is unclear. However, the drug's therapeutic effect in schizophrenia could be mediated through a combination of central dopamine Type 2 (D 2 ) and serotonin Type 2 (5HT 2A ) receptor antagonism." ([DailyMed: Invega (paliperidone) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7b8e5b26-b9e4-4704-921b-3c3c0d159916), label version 2025-01-31; accessed 2026-11-19.) Paliperidone is an atypical antipsychotic, the active metabolite of risperidone, and is generally understood to act through dopamine D2 and serotonin 5-HT2A receptor antagonism. Its efficacy in schizophrenia is established.

For retinal dystrophy, no plausible mechanistic link has been established. Retinal dystrophies are mostly genetic degenerative conditions, and nothing shows that D2/5-HT2A antagonism would slow or reverse them. The very high score (rank 1,886 in the model's overall ranking) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

The other top-ranked predictions have the same weakness: X-linked and syndromic myopia, hydranencephaly, a congenital glycosylation disorder, Charcot-Marie-Tooth disease type 1G and others. None has any clinical or literature support.

- The three Phase 4 trials are only indirectly relevant. One is terminated with 5 patients, one has unknown status, and one concerns recovery-oriented programs.
- The two publications are general reviews.
- Clozapine remains the guideline-supported option for this population.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

Paliperidone is listed in the Indian Medicine Dataset as oral tablets and injections (Invega Sustenna). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-paliperidone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Paliperidone is marketed in India, with 17 valid single-ingredient registrations and no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-paliperidone-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 108344 | Invega Sustenna 150mg Injection | Vial of 1 Injection | Valid |
| 108501 | Invega Sustenna 75mg Injection | Vial of 1 Injection | Valid |
| 108599 | Invega Sustenna 100mg Injection | Vial of 1 ml Injection | Valid |
| 174553 | Palido-OD 3 Tablet ER | Strip of 10 tablet er | Valid |
| 175005 | Palido-OD 6 Tablet ER | Strip of 10 tablet er | Valid |
| 175544 | Palip XR 3 Tablet | Strip of 10 tablet er | Valid |
| 177340 | Palip 6mg Tablet XR | Strip of 10 tablet xr | Valid |
| 178539 | Paliris 3 Tablet ER | Strip of 14 tablet er | Valid |
| 178661 | Paliris 9mg Tablet | Strip of 14 tablets | Valid |
| 179034 | Palido-OD 1.5 Tablet ER | Strip of 10 tablet er | Valid |
| 180405 | Peridol-OD 3 Tablet | Strip of 10 tablet er | Valid |
| 180758 | Paliris 6mg Tablet | Strip of 7 tablets | Valid |
| 180934 | Palicalm 6mg Tablet ER | Strip of 10 tablet er | Valid |
| 181560 | Palica OD 9mg Tablet | Strip of 10 tablets | Valid |
| 181678 | Palica OD 6mg Tablet | Strip of 10 tablets | Valid |
| 182538 | Palido-OD 9mg Tablet | Strip of 10 tablets | Valid |
| 182626 | Peridol-OD 1.5 Tablet | Strip of 10 tablet er | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The registrations include oral tablets (1.5 mg to 9 mg) and Invega Sustenna 75 mg, 100 mg and 150 mg injections.

<!-- review:begin in-lic-20261124b-paliperidone-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Other registrations include further oral strengths (1.5 mg to 9 mg) and Invega Sustenna 100 mg and 150 mg injections." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-paliperidone-1 -->

## Safety Considerations

- **Disease conditions flagged as contraindications (from the model's knowledge graph, not label text)**: long QT syndrome and torsades de pointes, orthostatic hypotension and other hypotensive disorders, myocardial infarction and coronary thrombosis, epilepsy, diabetes mellitus and diabetic ketoacidosis, hyperglycemia, hyperlipidemia, obesity disorders, neutropenia and agranulocytosis, impaired renal function, Crohn disease and inflammatory bowel disease, basal ganglia disease, potassium deficiency, and others.
- **Drug Interactions**: 235 interactions were identified. Major interactions include **bupropion** and **morphine**. Moderate interactions include antidiabetic agents (metformin, pioglitazone, canagliflozin, alogliptin, acarbose, chlorpropamide, albiglutide), anticholinergic agents (atropine, hyoscyamine, glycopyrronium), amphotericin B, epinephrine, hydrocortisone, famotidine, loperamide, bisacodyl and lorcaserin.

Please refer to the package insert for label warnings and contraindications, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for retinal dystrophy rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. There are no trials or publications, and no plausible mechanistic link to paliperidone's pharmacology. The evidence level is L5.

**To proceed, the following is needed:**
- Detailed mechanism of action data (MOA) and a testable biological hypothesis connecting paliperidone to retinal pathology
- Preclinical evidence (for example retinal cell or animal models) supporting benefit in retinal dystrophy
- Package insert warnings and contraindications from the India regulatory source

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Invega (paliperidone) prescribing information, Janssen Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7b8e5b26-b9e4-4704-921b-3c3c0d159916) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Paliperidone is marketed in India, with 17 valid single-ingredient registrations and no ca" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

