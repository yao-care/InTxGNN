---
layout: default
title: Fentanyl
parent: Model Prediction Only (L5)
nav_order: 345
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Fentanyl: predicted new indication Nephrogenic syndrome of inappropriate antidiuresis (evidence level L5). Approved use: Not stated in the available India licence records"
monitor_inn: "Fentanyl"
predicted_indications: ["nephrogenic syndrome of inappropriate antidiuresis", "Tourette syndrome"]
---

# Fentanyl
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

## Fentanyl: From Opioid Analgesia to Nephrogenic Syndrome of Inappropriate Antidiuresis
{: .text-alpha }

## One-Sentence Summary

Fentanyl is a potent mu-opioid receptor agonist marketed in India as transdermal patches and injections. The TxGNN model predicts it may be effective for **Nephrogenic Syndrome of Inappropriate Antidiuresis (NSIAD)**, but **no clinical trials and no publications** support this prediction. It rests on a computational score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available India licence records |
| Predicted New Indication | Nephrogenic syndrome of inappropriate antidiuresis |
| TxGNN Prediction Score | 0.9946 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (15 of 15) – CDSCO approval status is not included in this data |
| Number of Listed Products | 15 (valid: 15) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fentanyl: "Fentanyl Citrate Injection is an opioid agonist, whose principal actions of therapeutic value are analgesia and sedation." ([DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11), label version 2026-10-23; accessed 2026-11-19.) Fentanyl is known to be a mu-opioid receptor agonist, and the original indication text is missing from the licence records.

NSIAD is caused by gain-of-function mutations in the vasopressin V2 receptor (AVPR2). These mutations cause water retention in the kidney independent of vasopressin. Opioids can influence vasopressin release through central pathways. However, NSIAD is driven by constitutive receptor activation in the kidney, so a central opioid effect would not be expected to correct it. Opioids are also more often associated with SIADH-like effects (increased antidiuretic hormone activity), which suggests possible harm rather than benefit.

**The prediction is therefore not mechanistically supported.** The high score of 0.9946 is a computational output only.

A second predicted indication, **Tourette syndrome** (score 0.9905, also L5, Hold), has a weak and speculative link. Opioid-modulating agents such as buprenorphine and naltrexone have been explored in small tic-suppression studies. Fentanyl is a short-acting, high-abuse-liability opioid with respiratory depression risk. It is poorly suited to a chronic neuropsychiatric condition normally managed with alpha-2 agonists, antipsychotics, or behavioural therapy (CBIT). No trials or publications support this prediction either.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

Currently no related literature available.

---

## India Market Information

In the Indian Medicine Dataset, fentanyl is recorded as transdermal patches and injections. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved indication text.

<!-- review:begin in-lic-20261201s-fentanyl-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 15 registrations are valid single-ingredient products, and none has been cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-fentanyl-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 59004 | Durogesic 25mcg Patch | Packet of 3 transdermal patches | Valid |
| 59860 | Durogesic 50mcg Patch | Packet of 3 transdermal patches | Valid |
| 84345 | Fent 50mcg Injection | Vial of 2 ml Injection | Valid |
| 84738 | Fentrans 25mcg Transdermal Patch | Box of 3 transdermal patches | Valid |
| 84753 | Fenstud 50mcg Injection | Vial of 2 ml Injection | Valid |
| 85177 | Fendrop 25mcg Patch | Packet of 1 Transdermal Patch | Valid |
| 85214 | Fenspar 50mg Patch | Box of 3 patches | Valid |
| 85495 | Fenspar 25mg Patch | Box of 3 patches | Valid |
| 86021 | Fendrop 50mcg Patch | Packet of 1 Transdermal Patch | Valid |
| 86097 | Fenspar 12.5mg Patch | Box of 3 patches | Valid |
| 86185 | Fentrans 50mcg Transdermal Patch | Box of 3 transdermal patches | Valid |
| 163854 | Opifent 100 Injection | Ampoule of 2 ml Injection | Valid |
| 164595 | Opifent 500 Injection | Ampoule of 10 ml Injection | Valid |
| 219914 | Trofentyl 50mcg Injection | Ampoule of 10 ml Injection | Valid |
| 233807 | Verfen Injection | Ampoule of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

Available forms are transdermal patches and injectables.

---

## Safety Considerations

- **Contraindication signals (knowledge graph, not label text):** The TxGNN knowledge graph links fentanyl to contraindications in several disease groups:
  - Cardiovascular: hypotensive disorder, orthostatic hypotension, hypertension, long QT syndrome, torsades de pointes
  - Respiratory: COPD, asthma (including allergic and intrinsic forms)
  - Hepatic and renal: liver failure, liver disease, kidney disease
  - Gastrointestinal: pancreatitis, gallbladder disease, inflammatory bowel disease
  - Neurological and psychiatric: multiple system atrophy, basal ganglia disease, focal hand dystonia, blepharospasm, anxiety disorder, substance abuse/dependence
  - Other: benign prostatic hyperplasia, potassium deficiency disease
- **Drug interactions:** 327 interactions were recorded. Examples of **Major** interactions include alvimopan, aprepitant, bupropion, clarithromycin, clotrimazole, dexamethasone, dolasetron, fenfluramine, dexfenfluramine, granisetron and lorcaserin. **Moderate** interactions include atropine, cimetidine, clidinium, dicyclomine, dronabinol, eluxadoline, glycopyrronium and hyoscyamine.

Please refer to the package insert for label warnings and contraindications. These were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a model score, with no clinical or literature support (L5). The mechanistic reasoning suggests the drug is unlikely to correct NSIAD and may worsen it. Fentanyl also carries serious safety risks, including respiratory depression and abuse liability.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator's website, which block safety screening
- Confirmed mechanism of action data from DrugBank
- Preclinical or mechanistic evidence that fentanyl affects AVPR2-driven water retention
- Original approved indication text for the India licences
- A review of the NSIAD safety concern, since opioids may increase antidiuretic hormone activity

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fentanyl citrate prescribing information, Phlow Corp.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58dcd3f7-e3d8-4929-a186-8f680a51ff11) |
| 2026-12-01 | "All 15 registrations are valid single-ingredient products, and none has been cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

