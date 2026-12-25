---
layout: default
title: Camphor
parent: Model Prediction Only (L5)
nav_order: 135
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Camphor: predicted new indication Migraine disorder (evidence level L5). Approved use: Not stated in the approval records compiled for this report (marketed…"
monitor_inn: "Camphor"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "erectile dysfunction (disease)", "pulmonary hypertension", "kyphoscoliotic heart disease", "ulerythema ophryogenesis", "Raynaud disease", "atrophoderma vermiculata", "Tourette syndrome"]
---

# Camphor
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

## Camphor: From Topical Ophthalmic/Counter-Irritant Use to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Camphor is a long-established topical agent, marketed in India mainly as an ingredient in eye drops and in a liniment.
The TxGNN model predicts it may be effective for **migraine disorder**, but the support is thin: **no registered clinical trials** and only **3 indirect publications** (two case reports or series and one historical review) were found.
This is best regarded as a research question rather than an established repurposing candidate.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the approval records compiled for this report (marketed mainly as eye drops and a liniment) |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9985 |
| Evidence Level | L5 for the prediction as retrieved (model prediction with no human efficacy studies); a related migraine-susceptibility prediction has an L4 preclinical study |
| India Market Status | Listed in a compiled Indian medicine price dataset (19 of 19) – CDSCO approval status is not included in this data |
| Number of Listed Products | 19 (valid: 19) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Detailed mechanism-of-action data is not currently available in the data compiled for this report. Based on general pharmacology, camphor is known to modulate TRP channels (TRPV1, TRPA1, TRPM8) and acts as a topical counter-irritant and analgesic. These channels are plausibly involved in trigeminovascular pain pathways, which are central to migraine. This is the main basis for a mechanistic link.

The relationship between the original use and migraine is indirect. Camphor's marketed products are topical or ophthalmic, and its pain-relieving effect is local. Migraine is a central neurovascular disorder, so it is unclear whether a local counter-irritant effect would translate into migraine benefit.

The retrieved literature does not strengthen the case. The two cluster headache reports describe headaches **temporally related to** toothpastes containing camphor and eucalyptus essential oils, which is a potential harm signal rather than a benefit. The third article is a historical review of paediatric neuropsychopharmacotherapy of unclear relevance. The high TxGNN score is a computational prediction only.

A 2026 animal study (PMID 42849823) reported that natural (+)-camphor alleviated reserpine-induced migraine with local cerebral vasospasm, via the p38β MAPK/ATF2 pathway. This is the most direct supportive signal in the dataset, but it is preclinical only.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [35856604](https://pubmed.ncbi.nlm.nih.gov/35856604/) | 2022 | Case series | Headache | Five cases of cluster headache linked to toothpastes containing pro-convulsant essential oils; a potential harm signal, not evidence of benefit |
| [34373243](https://pubmed.ncbi.nlm.nih.gov/34373243/) | 2021 | Case report | BMJ Case Reports | Two cases of cluster headache temporally related to toothpastes containing camphor and eucalyptus oils |
| [27058833](https://pubmed.ncbi.nlm.nih.gov/27058833/) | 2016 | Review | Z Kinder Jugendpsychiatr Psychother | Historical analysis of paediatric neuropsychopharmacotherapy in the 1940s and 1950s; relevance to camphor in migraine is unclear |
| [42849823](https://pubmed.ncbi.nlm.nih.gov/42849823/) | 2026 | Preclinical animal study | J Ethnopharmacol | Natural (+)-camphor alleviated reserpine-induced migraine with cerebral vasospasm in an animal model via p38β MAPK/ATF2 (found under the related migraine-susceptibility prediction) |

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approval records do not include indication text.

<!-- review:begin in-lic-20261106-camphor-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Camphor has 19 valid single-ingredient registrations and none are cancelled or combination products." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-camphor-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 166 | Andre I-Kul Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 6000 | Astacool Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 35072 | Cooleye Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 59558 | Doil-MR Liniment | Bottle of 30 ml Liniment | Valid |
| 74550 | Eyce Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 108579 | Iboric Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 117620 | Kono-CP Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 124746 | Lacricool Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 150994 | Neph-M Plus Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 152530 | Nezol Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 157296 | Nephla Plus Eye Drop | Bottle of 5 ml Eye Drop | Valid |
| 165085 | Ocvlin Plus Ophthalmic Solution | Bottle of 10 ml Ophthalmic Solution | Valid |
| 185152 | Recool Plus Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 185475 | Recool Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 187998 | Relax Plus Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 242574 | Welcee Eye Drop | Bottle of 10 ml Eye Drop | Valid |
| 243166 | Well Neph Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 246634 | Zoline-Plus Eye Drops | Bottle of 10 ml Ophthalmic Solution | Valid |
| 248357 | Zoline Gold Eye Drop | Packet of 10 ml Eye Drop | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The registrations are almost all eye drops or ophthalmic solutions. Only the liniment is a non-ophthalmic product.

<!-- review:begin in-lic-20261124b-camphor-1 -->

> **Review correction (2026-11-24)**: Originally stated: "The remaining registrations are almost all eye drops or ophthalmic solutions." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-camphor-1 -->

---

<!-- review:begin in-lf-20261225-camphor-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Camphor the data hold 19 product entries; entries not marked as discontinued: 19; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 10 ml Eye Drop | 11 |
| Pack and dosage form | packet of 10 ml Eye Drop | 4 |
| Pack and dosage form | bottle of 10 ml Ophthalmic Solution | 2 |
| Pack and dosage form | bottle of 30 ml Liniment | 1 |
| Pack and dosage form | bottle of 5 ml Eye Drop | 1 |
| Strength (first ingredient only, as recorded) | Camphor (0.01% w/v) | 17 |
| Strength (first ingredient only, as recorded) | Camphor (NA) | 1 |
| Strength (first ingredient only, as recorded) | Camphor (10mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 19 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-camphor-1 -->

## Safety Considerations

- **Neurotoxicity signal:** The case reports link camphor and essential-oil products to cluster headache. Essential oils with pro-convulsant properties are known to cause seizures and may worsen migraine. The data compiled for this report also notes camphor's seizure risk on ingestion.
- **Preclinical toxicity:** A rat study of edible camphor (a product that may not be pure camphor) reported oxidative stress and tissue histopathology changes after oral dosing, relevant to any systemic use.

No drug interaction data were found. Please refer to the package insert for further safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a computational score with no registered trials and no controlled human data. The only direct support is a single animal study, while the human reports suggest possible harm (headache triggering) and camphor carries a recognised seizure risk. The migraine prediction should be treated as a hypothesis-generating research question.

**To proceed, the following is needed:**
- Mechanism-of-action data from DrugBank to evaluate the TRP-channel hypothesis properly
- Package insert warnings and contraindications for the marketed products
- Replication of the preclinical migraine findings and a dose-exposure assessment
- A route and formulation strategy, since current marketed forms are topical or ophthalmic
- A safety assessment of seizure and headache-trigger risk before any human study

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient or combination products" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 19 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

