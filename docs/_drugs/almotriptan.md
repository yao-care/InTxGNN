---
layout: default
title: Almotriptan
parent: Model Prediction Only (L5)
nav_order: 37
evidence_level: L5
indication_count: 2
monitor_inn: "Almotriptan"
predicted_indications: ["atrophoderma vermiculata", "ulerythema ophryogenesis"]
last_modified_at: 2026-11-24
description: "Almotriptan: predicted new indication atrophoderma vermiculata (evidence level L5). In India: 6 listed products (6 not discontinued)"
---

# Almotriptan
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Almotriptan: 5-HT1B/1D receptor agonist → atrophoderma vermiculata
{: .text-alpha }

## One-Sentence Summary

Almotriptan is a serotonin 5-HT1B/1D receptor agonist (triptan class) marketed in India as oral tablets.
The TxGNN model predicts it may be relevant to **atrophoderma vermiculata**, a rare follicular atrophic skin disorder,
but **no clinical trials and no publications** currently support this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | atrophoderma vermiculata |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for almotriptan: "Almotriptan binds with high affinity to 5-HT 1D, 5-HT 1B, and 5-HT 1F receptors. Almotriptan has weak affinity for 5-HT 1A and 5-HT 7 receptors, but has no significant affinity or pharmacological activity at 5-HT 2, 5-HT 3, 5-HT 4, 5-HT 6; alpha or beta adrenergic; adenosine (A 1, A 2 ); angiotensin (AT 1, AT 2 ); dopamine (D 1, D 2 ); endothelin (ET A, ET B ); or tachykinin (NK 1, NK 2, NK 3 ) binding sites." ([DailyMed: almotriptan prescribing information, Ajanta Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa380c4-c885-4743-85bf-88819ae68645), label version 2025-12-31; accessed 2026-11-19.) Almotriptan belongs to the triptan class, which acts as a 5-HT1B/1D receptor agonist and causes vasoconstriction of cranial blood vessels.

For atrophoderma vermiculata, no credible mechanistic link was identified. It is a rare atrophic disorder of hair follicles affecting the cheeks, and serotonergic vasoconstrictive action has no known role in its pathology. The high TxGNN score is therefore best treated as a model output without biological or clinical backing, possibly driven by shared genetic or phenotype associations in the underlying network. It should not be read as evidence of efficacy.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1265 | Almotan 6.25 Tablet | Strip of 4 tablets | Valid |
| 1638 | Almotan 12.5 Tablet | Strip of 4 tablets | Valid |
| 5657 | Almogril 12.5mg Tablet | Strip of 10 tablets | Valid |
| 8436 | Almogril 6.25mg Tablet | Strip of 10 tablets | Valid |
| 9291 | Amlotan 6.25mg Tablet | Strip of 4 tablets | Valid |
| 17044 | Almigra 6.25mg Tablet | Strip of 4 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-almotriptan-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All six registered single-ingredient licences are valid." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-almotriptan-1 -->

## Safety Considerations

- **Drug Interactions**: 56 interactions were recorded. Major-level interactions include the serotonergic or 5-HT-related agents dexfenfluramine, fenfluramine, lorcaserin and sibutramine, and the 5-HT3 antagonists dolasetron, granisetron, ondansetron and palonosetron. Moderate-level interactions include aprepitant, clarithromycin and morphine (including liposomal).
- **Conditions flagged as cautions for this drug class**: hypertension, coronary artery disease, myocardial infarction, stroke and cerebrovascular disorders, peripheral vascular disease, Raynaud disease, Prinzmetal angina, liver disease, serotonin syndrome and hemiplegic migraine, among others. These are relationships recorded in the data compiled for this report, not label text, and should be checked against the package insert.

Package insert warnings and contraindications were not available and should be reviewed directly.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score (0.9977). There are no trials or publications on this disease, no plausible mechanism links a 5-HT1B/1D agonist to atrophoderma vermiculata, and the cardiovascular cautions of the drug class add risk. Evidence level is L5.

**To proceed, the following is needed:**
- A credible mechanistic hypothesis connecting 5-HT1B/1D agonism to follicular atrophic skin pathology
- Preclinical or case-level evidence directly addressing atrophoderma vermiculata
- Package insert warnings and contraindications from the India regulatory records
- Detailed mechanism-of-action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: almotriptan prescribing information, Ajanta Pharma USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa380c4-c885-4743-85bf-88819ae68645) |
| 2026-12-01 | "All six registered single-ingredient licences are valid." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

