---
layout: default
title: Pregabalin
parent: Model Prediction Only (L5)
nav_order: 697
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Pregabalin"
predicted_indications: ["tendinitis", "idiopathic granulomatous myositis", "myositis fibrosa", "inclusion body myositis", "migraine disorder", "migraine with brainstem aura"]
description: "Pregabalin: predicted new indication Tendinitis (evidence level L5). In India: at least 20 listed products"
---

# Pregabalin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Pregabalin: Tendinitis
{: .text-alpha }

## One-Sentence Summary

Pregabalin is a calcium-channel-modulating drug originally used for postherpetic neuralgia, fibromyalgia, myofascial pain syndrome and anxiety disorder.
The TxGNN model's top-ranked prediction is tendinitis, but that prediction has no direct supporting evidence. The best-supported candidate is **Migraine Disorder**, with **2 clinical trials** (one withdrawn, one indirect) and **19 publications**, including several pediatric randomized trials.
This report therefore focuses on migraine disorder as the most evidence-backed candidate and notes the top-ranked prediction for comparison.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Tendinitis |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 (migraine disorder) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold (a research question, not yet ready for a clinical recommendation) |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for pregabalin: "Pregabalin binds with high affinity to the alpha 2 ‑delta site (an auxiliary subunit of voltage‑gated calcium channels) in central nervous system tissues. Although the mechanism of action of pregabalin has not been fully elucidated, results with genetically modified mice and with compounds structurally related to pregabalin (such as gabapentin) suggest that binding to the alpha 2 ‑delta subunit may be involved in pregabalin’s anti‑nociceptive and antiseizure effects in animals." ([DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd), label version 2026-03-12; accessed 2026-11-19.) From known pharmacology, pregabalin binds the alpha2-delta subunit of voltage-gated calcium channels and reduces release of excitatory neurotransmitters such as glutamate. This is the basis of its use in neuropathic pain, fibromyalgia and anxiety.

Migraine shares features with these conditions: central sensitization, neuronal hyperexcitability and trigeminal nociceptive transmission. Preclinical studies show that pregabalin raises the threshold for cortical spreading depression, the phenomenon underlying migraine aura. It also protects against spreading depolarization in a familial hemiplegic migraine mouse model. This makes a mechanistic link plausible.

The practical evidence is modest. Pediatric randomized trials compared pregabalin with propranolol and with sodium valproate for prophylaxis. Adult randomized evidence is lacking.

For the other predictions, evidence is weaker. Tendinitis, myositis fibrosa, idiopathic granulomatous myositis and inclusion body myositis rest mainly on the model score. The retrieved literature for tendinitis concerns post-surgical analgesia and unrelated case reports, and the single paper for inclusion body myositis is a spurious match. Migraine with brainstem aura has only preclinical and indirect support (L4).

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00447369](https://clinicaltrials.gov/study/NCT00447369) | Phase 3 | Withdrawn | 70 (planned) | Randomized blinded crossover comparison of pregabalin vs sodium valproate for migraine prevention. Withdrawn, so no efficacy or safety data |
| [NCT02747940](https://clinicaltrials.gov/study/NCT02747940) | Phase 4 | Completed | 200 | Brain imaging signatures of chronic pain disorders (chronic migraine and fibromyalgia). A mechanistic study, not a migraine efficacy trial of pregabalin |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [37637787](https://pubmed.ncbi.nlm.nih.gov/37637787/) | 2023 | RCT | Iran J Child Neurol | Pregabalin vs sodium valproate for pediatric migraine prophylaxis |
| [26024701](https://pubmed.ncbi.nlm.nih.gov/26024701/) | 2015 | RCT | Acta Med Iran | Pregabalin vs propranolol for childhood migraine prophylaxis (99 children) |
| [39388181](https://pubmed.ncbi.nlm.nih.gov/39388181/) | 2024 | Network meta-analysis | JAMA Netw Open | Efficacy and safety of preventive medications in pediatric migraine |
| [23797675](https://pubmed.ncbi.nlm.nih.gov/23797675/) | 2013 | Systematic review | Cochrane Database Syst Rev | Gabapentin or pregabalin for prophylaxis of episodic migraine in adults |
| [21479703](https://pubmed.ncbi.nlm.nih.gov/21479703/) | 2011 | Follow-up study | J Headache Pain | Efficacy and tolerability of pregabalin as migraine preventive over 3 months |
| [25669613](https://pubmed.ncbi.nlm.nih.gov/25669613/) | 2015 | Clinical study | Int J Clin Pharmacol Ther | Effect of pregabalin on central sensitization and allodynia in migraine |
| [30880369](https://pubmed.ncbi.nlm.nih.gov/30880369/) | 2019 | Review | Curr Treat Options Neurol | Antiepileptic drugs as preventive migraine therapy |
| [37924146](https://pubmed.ncbi.nlm.nih.gov/37924146/) | 2023 | Preclinical | Mol Brain | Chronic pregabalin protects against spreading depolarization in an FHM-1 model |
| [30001248](https://pubmed.ncbi.nlm.nih.gov/30001248/) | 2018 | Review (adverse effects) | Clin Neuropharmacol | Sexual dysfunction reported with pregabalin, mostly dose related |
| [28223480](https://pubmed.ncbi.nlm.nih.gov/28223480/) | 2017 | Preclinical | PNAS | Pregabalin inhibits cortical spreading depression in vivo |

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved indication text.

<!-- review:begin in-lic-20261124-pregabalin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid licences are registered, all for single-ingredient products (no combination licences)." Removed: it described the products as single-ingredient (or as having no combination products), which does not match the Indian medicine data (the Indian Medicine Dataset): some of the recorded products are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124-pregabalin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 21967 | Acwak-N Tablet SR | Strip of 10 tablet sr | Valid |
| 29387 | Branefit NT 75mg/10mg/1500mcg Tablet | Strip of 10 tablets | Valid |
| 122351 | Lycegalin-NT Tablet | Strip of 10 tablets | Valid |
| 141584 | Micolex-NT Tablet | Strip of 10 tablets | Valid |
| 152703 | Nurosam-NT Tablet | Strip of 10 tablets | Valid |
| 152724 | Nuromark-NT Tablet SR | Strip of 10 tablet sr | Valid |
| 152869 | Neurostab Trio 75mg/10mg/1500mcg Tablet | Strip of 10 tablets | Valid |
| 153188 | Nurobel NT 75mg/10mg Tablet | Strip of 10 tablets | Valid |
| 154080 | Nanocob-NP Tablet SR | Strip of 10 tablet sr | Valid |
| 156102 | Nuroxa PN 75mg/10mg/1500mcg Tablet SR | Strip of 10 tablet sr | Valid |
| 156582 | Nortizane P 75mg/10mg Tablet | Strip of 10 tablets | Valid |
| 160541 | Neurocag P 75mg/10mg Tablet | Strip of 10 tablets | Valid |
| 174382 | Pregalin SR 150 Tablet | Strip of 10 tablet sr | Valid |
| 174572 | Pregabid 150 Capsule | Strip of 10 capsules | Valid |
| 176356 | Pregamax-D Capsule | Strip of 10 capsules | Valid |
| 178845 | Pregnir NT Tablet | Strip of 10 tablets | Valid |
| 181350 | Preega 150 Tablet | Strip of 10 tablets | Valid |
| 181473 | Prenuron M NT 75mg/10mg/1500mcg Tablet | Strip of 10 tablets | Valid |
| 235209 | Veintree 50mg Tablet | Strip of 10 tablets | Valid |
| 248801 | Zonuron NT 75mg/10mg/1500mcg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral (tablets, SR tablets and capsules). Many of the registered products carry "NT" or similar names, and the Indian Medicine Dataset lists a second active ingredient for them (fixed combinations with other agents).

<!-- review:begin in-lic-20261124b-pregabalin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Many of the registered products carry "NT" or similar names, suggesting fixed combinations with other agents, although they are classified as single-ingredient in the records." Revised: the sentence said the data classify these products as single-ingredient, but the Indian Medicine Dataset lists a second active ingredient for several of them (they are fixed-dose combinations). Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-pregabalin-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph (not label text):** anxiety and neurotic disorders, dysthymic disorder, thrombocytopenia, angioedema (including hereditary and ACE-inhibitor-type), myopathy and rhabdomyolysis, impaired renal function, and atrioventricular block. These should be verified against the product label.
- **Drug interactions:** 183 interactions were identified. Major-level interactions include morphine (including liposomal morphine), which is relevant given additive central nervous system and respiratory depression. Moderate-level interactions include pioglitazone, rosiglitazone, troglitazone, difenoxin, diphenoxylate, dronabinol, nabilone, metoclopramide, opium and sibutramine.
- **Adverse effects noted in the literature:** sexual dysfunction (mostly dose related) and sedation.

Please refer to the package insert for full warnings and contraindications, which were not available for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Migraine disorder has the strongest support among the predictions, with randomized pediatric trials against propranolol and valproate (L2). The top-scoring prediction (tendinitis) and the myositis predictions rest on the model score alone. Package insert safety data are also missing, so safety screening cannot proceed.

<!-- review:begin in-lic-20261031-pregabalin-1 -->

> **Review correction (2026-10-31)**: Originally stated: "Migraine disorder has the strongest support among the predictions, with randomized pediatric trials against propranolol and valproate (L2). However, the only Phase 3 trial was withdrawn, adult randomized evidence is lacking, and the trials are small." Removed: it said the product records were cancelled, discontinued, or not current, which did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-10-31). Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261031-pregabalin-1 -->

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory source (a blocking gap)
- Detailed mechanism of action data from DrugBank
- Adult randomized controlled trials of pregabalin for migraine prevention
- Review of sedation and sexual dysfunction risks, and of the interaction with opioids
- Confirmation of the pediatric trial results, and a decision on target population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-10-31 | Removed: "However, the only Phase 3 trial was withdrawn, adult randomized evidence is lacking, and the trials are small" | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lyrica Cr (pregabalin) prescribing information, Viatris Specialty LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f280bbd8-2af2-444a-bd96-e409337ca6dd) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Revised: the single-ingredient classification | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

