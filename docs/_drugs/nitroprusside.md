---
layout: default
title: Nitroprusside
parent: Moderate Evidence (L3-L4)
nav_order: 604
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-24
description: "Nitroprusside: predicted new indication Migraine disorder (evidence level L4). Approved use: Not recorded in the licence data"
monitor_inn: "Nitroprusside"
drugbank_id: DB00325
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "alopecia", "congenital hypotrichosis milia", "diffuse alopecia areata", "hypotrichosis simplex of the scalp", "pulmonary hypertension", "benign prostatic hyperplasia (disease)", "kyphoscoliotic heart disease"]
---

# Nitroprusside
{: .fs-9 }

Evidence Level: **L4** | Predicted Indications: **9** 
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

## Nitroprusside: From Hypertensive Emergencies to Migraine Disorder
{: .text-alpha }

## One-Sentence Summary

Nitroprusside is an intravenous nitric oxide (NO) donor, marketed in India as a 50 mg injection. The approved indication text is not recorded in the data compiled for this report.
The TxGNN model predicts it may be effective for **migraine disorder**, but there are **no clinical trials** and the retrieved literature is mostly preclinical or observational.
The literature also suggests NO donors tend to *provoke* migraine rather than relieve it, so this top-ranked prediction is not supported mechanistically.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the licence data |
| Predicted New Indication | Migraine disorder |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L4 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for nitroprusside: "Sodium nitroprusside interacts with oxyhemoglobin to produce methemoglobin, cyanide, and nitric oxide (NO). NO then reacts with guanylate cyclase in vascular smooth muscle to produce cGMP that reduces intracellular calcium concentrations resulting in relaxation of vascular smooth muscle and consequent dilatation of peripheral arteries and veins." ([DailyMed: Nipride Rtu (sodium nitroprusside) prescribing information, EXELA PHARMA SCIENCES, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5acf0836-93ff-4064-b888-3f560e8a558d), label version 2018-07-20; accessed 2026-11-19.) From general pharmacology, nitroprusside releases nitric oxide, which activates soluble guanylate cyclase, raises cGMP and relaxes vascular smooth muscle.

The NO/cGMP and CGRP pathways are central to migraine biology. However, the direction of the link argues against benefit. NO donors such as nitroglycerin are established experimental migraine triggers, and sodium nitroprusside is used to *induce* migraine-like behaviour in the mouse models in the retrieved studies. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

For context, other predictions in the ranking fit better. **Pulmonary hypertension** (score 0.9998, evidence level L3) is mechanistically coherent with vasodilation and is supported by clinical studies and reviews. Pulmonary use is limited by systemic hypotension, ventilation-perfusion mismatch and cyanide toxicity. Hair-loss conditions (alopecia, hypotrichosis), kyphoscoliotic heart disease and benign prostatic hyperplasia have little or no direct evidence.

## Clinical Trial Evidence

Currently no related clinical trials are registered for migraine disorder.

For the more plausible prediction, pulmonary hypertension, one trial was found but is only loosely relevant:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02966665](https://clinicaltrials.gov/study/NCT02966665) | Phase 1 | Recruiting | 420 | Vascular function and exercise rehabilitation in hypertension. Nitroprusside is likely used only as a vascular probe, and the study is not specific to pulmonary hypertension. |

## Literature Evidence

Migraine disorder (selected from 20 retrieved papers; none are RCTs):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [21122149](https://pubmed.ncbi.nlm.nih.gov/21122149/) | 2010 | Cross-sectional | BMC Neurol | Tests whether endothelial dysfunction and NO release are impaired in migraine patients |
| [19528518](https://pubmed.ncbi.nlm.nih.gov/19528518/) | 2009 | Cohort | Neurology | Vascular smooth muscle cell dysfunction in migraine patients |
| [18384419](https://pubmed.ncbi.nlm.nih.gov/18384419/) | 2008 | Cohort | Cephalalgia | Compares CGRP and NO responses in the skin microcirculation of migraine and control subjects |
| [16396667](https://pubmed.ncbi.nlm.nih.gov/16396667/) | 2006 | Cohort | Cephalalgia | Forearm blood flow responses to nitroprusside and CGRP in 10 migraine patients and 10 controls |
| [39988876](https://pubmed.ncbi.nlm.nih.gov/39988876/) | 2025 | Preclinical | Cephalalgia | CBD and THC reduce migraine-like behaviour in mice, including a nitroprusside-triggered model |
| [36697259](https://pubmed.ncbi.nlm.nih.gov/36697259/) | 2023 | Preclinical | J Neurosci | Peroxynitrite contributes to NO-donor-triggered migraine-like responses in mice |
| [23152076](https://pubmed.ncbi.nlm.nih.gov/23152076/) | 2013 | Preclinical | Eur J Pain | St. John's wort relieves pain in a mouse migraine model induced by NO donors |
| [6745825](https://pubmed.ncbi.nlm.nih.gov/6745825/) | 1984 | Case series | Fortschr Med | Nitroprusside treated ergotamine-induced ergotism (arterial spasm) in 12 cases, a complication of migraine therapy rather than migraine itself |

Pulmonary hypertension (the more plausible alternative):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15725144](https://pubmed.ncbi.nlm.nih.gov/15725144/) | 2005 | Clinical study | J Card Surg | Compared inhaled prostacyclin, inhaled NO and IV nitroprusside for pulmonary hypertension after mitral valve replacement |
| [32176355](https://pubmed.ncbi.nlm.nih.gov/32176355/) | 2020 | Systematic review | J Card Surg | Nitroprusside versus nicardipine for hypertension after cardiac surgery |
| [42572609](https://pubmed.ncbi.nlm.nih.gov/42572609/) | 2026 | Review | JHLT Open | Inhaled pulmonary vasodilators in the perioperative setting. Nitroprusside lacks pulmonary selectivity. |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 151420 | Nipress 50mg Injection | Vial of 1 Injection | Valid |
| 152581 | Nitoside 50mg Injection | Vial of 1 Injection | Valid |
| 177604 | Pruside 50mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-nitroprusside-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Nitroprusside the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 3 |
| Strength (first ingredient only, as recorded) | Nitroprusside (50mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-nitroprusside-1 -->

## Safety Considerations

- **Drug Interactions**: 58 interactions were identified, all rated Moderate in the sources that were checked. Examples include corticosteroids (hydrocortisone, dexamethasone, prednisone, prednisolone, budesonide), SGLT2 inhibitors (canagliflozin, dapagliflozin, empagliflozin), morphine, opium, bupropion, promethazine, amifostine, dronabinol and nabilone.

For warnings and contraindications, please refer to the package insert. Known concerns for the route and drug class include systemic hypotension and cyanide toxicity.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The migraine prediction has no clinical trials and only preclinical or observational support, and the evidence suggests NO donors trigger migraine rather than treat it. The high TxGNN score is not backed by clinical evidence. If any indication is pursued, pulmonary hypertension has the most coherent mechanism and clinical literature, though inhaled delivery remains investigational.

**To proceed, the following is needed:**
- The package insert (warnings, contraindications and approved indications) from the three India registrations
- Mechanism of action data for the record
- A review of why the TxGNN migraine prediction conflicts with the known pro-migraine effect of NO donors
- If pulmonary hypertension is pursued, a focused evidence review and a plan for delivery route, haemodynamic monitoring and cyanide-toxicity risk

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the drug record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Nipride Rtu (sodium nitroprusside) prescribing information, EXELA PHARMA SCIENCES, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5acf0836-93ff-4064-b888-3f560e8a558d) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

