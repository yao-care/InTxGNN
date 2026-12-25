---
layout: default
title: Ciclesonide
parent: Model Prediction Only (L5)
nav_order: 182
evidence_level: L5
indication_count: 5
monitor_inn: "Ciclesonide"
predicted_indications: ["atopic eczema", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "bronchitis", "contact dermatitis"]
last_modified_at: 2026-11-24
description: "Ciclesonide: predicted new indication atopic eczema (evidence level L5). In India: 19 listed products (19 not discontinued)"
---

# Ciclesonide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ciclesonide: Inhaled corticosteroid prodrug → atopic eczema
{: .text-alpha }

## One-Sentence Summary

Ciclesonide is an inhaled corticosteroid prodrug that is converted in the body to an active glucocorticoid receptor agonist.
The TxGNN model predicts it may be useful for **atopic eczema**, but the data compiled for this report contain **no clinical trials and no publications** for this indication, so the prediction rests on the model alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | atopic eczema |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (19 of 19) – CDSCO approval status is not included in this data |
| Number of Listed Products | 19 (valid: 19) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ciclesonide: "Ciclesonide is a prodrug that is enzymatically hydrolyzed to a pharmacologically active metabolite, C21-desisobutyryl-ciclesonide (des-ciclesonide or RM1) following oral inhalation. Des-ciclesonide has anti-inflammatory activity with affinity for glucocorticoid receptors that is 120 times greater than the parent compound and 12 times greater than dexamethasone." ([DailyMed: Alvesco (ciclesonide) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6112fb-78ef-43cf-8ae3-36370eb45468), label version 2025-02-28; accessed 2026-11-19.) Based on general pharmacology, ciclesonide is an inhaled corticosteroid prodrug. Esterases activate it to des-ciclesonide, a glucocorticoid receptor agonist with anti-inflammatory activity.

Corticosteroids, applied to the skin or given systemically, are an established treatment for atopic eczema. A glucocorticoid-mediated anti-inflammatory effect is therefore mechanistically plausible.

There are important limits. No trials or literature were found for ciclesonide in this condition. The supplied data show no skin formulation or skin-specific pharmacology for ciclesonide. The score is a model prediction only. Two other entries in the prediction list, "dermatitis, atopic" (0.9973) and "atopic eczema", describe essentially the same disease, so they should be treated as one candidate rather than as independent signals.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

<!-- review:begin in-lt-20261225-ciclesonide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ciclesonide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00163449](https://clinicaltrials.gov/study/NCT00163449) | Efficacy and Safety of Ciclesonide in Preschool Children With Asthma (2 to 6 Years) (BY9010/M1-207) | Phase 3 | Completed | 1000 | Altana Pharma/Nycomed | 2005-11 – 2007-05 |
| [NCT00163410](https://clinicaltrials.gov/study/NCT00163410) | Efficacy of Ciclesonide Inhaled Once Daily Versus Fluticasone Propionate Inhaled Twice Daily in Children With Asthma (4 to 15 y) (BY9010/M1-205) | Phase 3 | Completed | 500 | Altana Pharma/Nycomed | 2003-04 – 2004-12 |
| [NCT00163436](https://clinicaltrials.gov/study/NCT00163436) | Efficacy and Safety of Ciclesonide Administered With or Without Different Spacers in Patients With Asthma (12 to 75 y) (BY9010/M1-145) | Phase 3 | Completed | 450 | Altana Pharma/Nycomed | 2005-09 – 2006-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ciclesonide-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 4047 | Alveocic-FT Rotacap | Bottle of 15 rotacaps | Valid |
| 18392 | Alveospre 50mcg Nasal Spray | Bottle of 120 MDI Nasal Spray | Valid |
| 35960 | Ciclohale 160mcg Inhaler | Packet of 120 MDI Inhaler | Valid |
| 36432 | Ciclohale 80mcg Inhaler | Packet of 120 MDI Inhaler | Valid |
| 43123 | Ciclohale 200mcg Rotacap | Packet of 30 rotacaps | Valid |
| 44473 | Ciclospray Nasal Spray | Packet of 100 MDI Nasal Spray | Valid |
| 45945 | Ciclomate 160 mcg/4.5 mcg Transcaps | Bottle of 30 transcaps | Valid |
| 45985 | Ciclomate 320 mcg/4.5 mcg Transcaps | Bottle of 30 transcaps | Valid |
| 52603 | Ciclez 160mcg Inhaler | Packet of 120 MDI Inhaler | Valid |
| 55530 | Cilomist Hfa 160mcg Inhaler | Packet of 120 MDI Inhaler | Valid |
| 208034 | Simply One 6mcg/400mcg Rotacap | Bottle of 30 rotacaps | Valid |
| 208192 | Simply One 80 mcg/4.5 mcg Inhaler | Packet of 200 MDI Inhaler | Valid |
| 209977 | Simply One 6mcg/100mcg Rotacap | Bottle of 30 rotacaps | Valid |
| 215301 | Triohale Inhaler | Packet of 200 MDI Inhaler | Valid |
| 215349 | Triohale Rotacap | Packet of 30 rotacaps | Valid |
| 215625 | Trimium Transhaler | Packet of 180 MDI Transhaler | Valid |
| 216181 | Trimium Transcaps | Bottle of 15 transcaps | Valid |
| 248850 | Zovair 160 Octacap | Strip of 30 capsules | Valid |
| 249503 | Zovair Octacap Capsule | Strip of 30 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-ciclesonide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Of 19 licences in total, all 19 are currently valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-ciclesonide-1 -->

<!-- review:begin in-lf-20261225-ciclesonide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ciclesonide the data hold 19 product entries; entries not marked as discontinued: 19; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | packet of 120 MDI Inhaler | 4 |
| Pack and dosage form | packet of 30 rotacaps | 2 |
| Pack and dosage form | bottle of 30 rotacaps | 2 |
| Pack and dosage form | packet of 200 MDI Inhaler | 2 |
| Pack and dosage form | bottle of 30 transcaps | 2 |
| Pack and dosage form | strip of 30 capsules | 2 |
| Pack and dosage form | packet of 100 MDI Nasal Spray | 1 |
| Pack and dosage form | packet of 180 MDI Transhaler | 1 |
| Pack and dosage form | Other items: 3 | 3 |
| Strength (first ingredient only, as recorded) | Ciclesonide (160mcg) | 5 |
| Strength (first ingredient only, as recorded) | Ciclesonide (400mcg) | 3 |
| Strength (first ingredient only, as recorded) | Ciclesonide (200mcg) | 3 |
| Strength (first ingredient only, as recorded) | Ciclesonide (50mcg) | 2 |
| Strength (first ingredient only, as recorded) | Ciclesonide (6mcg) | 2 |
| Strength (first ingredient only, as recorded) | Ciclesonide (80mcg) | 2 |
| Strength (first ingredient only, as recorded) | Other items: 1 | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 19 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ciclesonide-1 -->

## Safety Considerations

- **Drug Interactions**: 63 interactions were identified. Examples include:
  - **Major**: cladribine.
  - **Moderate**: clarithromycin, miconazole, cobicistat, atazanavir, fosamprenavir, amprenavir, boceprevir, ceritinib, conivaptan, fostamatinib, inhaled rapid-acting human insulin, topical abametapir.
  - **Minor**: formoterol, salbutamol, arformoterol.
  - **Unknown level**: omeprazole, lansoprazole, prednisolone, famotidine.
- Package insert warnings and contraindications are not available in the data compiled for this report. Please refer to the package insert for safety information.
- A related report for another prediction (contact dermatitis) describes a case of systemic allergic dermatitis from inhaled budesonide, with patch-test cross-reactivity to ciclesonide. This suggests corticosteroid hypersensitivity should be considered.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but no clinical trials or publications address atopic eczema for this drug. The evidence level is therefore L5. Ciclesonide is also marketed only in inhaled and nasal forms, with no skin formulation in the supplied data.

**To proceed, the following is needed:**
- Clinical or preclinical studies of ciclesonide in atopic eczema
- Mechanism of action data for ciclesonide and its active metabolite
- Assessment of whether a suitable skin formulation or route exists
- Package insert warnings and contraindications from the India regulator
- Review of the corticosteroid hypersensitivity and cross-reactivity risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Alvesco (ciclesonide) prescribing information, Covis Pharma US, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9f6112fb-78ef-43cf-8ae3-36370eb45468) |
| 2026-12-01 | "Of 19 licences in total, all 19 are currently valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 19 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

