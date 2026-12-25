---
layout: default
title: Pancuronium
parent: Model Prediction Only (L5)
nav_order: 640
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Pancuronium"
drugbank_id: DB01337
predicted_indications: ["cauda equina syndrome", "irritable bowel syndrome", "obsolete neurogenic bladder (disease)", "neurocirculatory asthenia", "migraine disorder", "migraine with brainstem aura", "familial mitral valve prolapse", "mitral valve prolapse (disease)", "autonomic nervous system disease", "MVP1"]
description: "Pancuronium: predicted new indication Cauda equina syndrome (evidence level L5). In India: 3 listed products (3 not discontinued)"
---

# Pancuronium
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

## Pancuronium: Cauda equina syndrome
{: .text-alpha }

## One-Sentence Summary

Pancuronium is a non-depolarizing neuromuscular blocker, used as a muscle relaxant during anesthesia and mechanical ventilation. The TxGNN model predicts it may be effective for **cauda equina syndrome**, but **no clinical trials and no directly relevant publications** currently support this prediction. It rests on the model score alone.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Cauda equina syndrome |
| TxGNN Prediction Score | 0.9995 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (3 of 3) – CDSCO approval status is not included in this data |
| Number of Listed Products | 3 (valid: 3) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pancuronium as: Muscle-type nicotinic acetylcholine receptor antagonist ([ChEMBL CHEMBL1200757 (pancuronium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200757), CC BY-SA 3.0; accessed 2026-12-01.) Based on general pharmacology, pancuronium is a non-depolarizing neuromuscular blocker. It antagonizes nicotinic acetylcholine receptors at the motor endplate and also has vagolytic activity.

The link to cauda equina syndrome is weak. Cauda equina syndrome is a compressive neurological emergency that normally requires surgical decompression, and neuromuscular blockade has no plausible disease-modifying role. The high TxGNN score (0.9995) is a model output only. It is not backed by trials or literature. It comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence or a pharmacological rationale.

Other predictions had similarly weak rationale:

- **Irritable bowel syndrome** (0.9993): a theoretical antimuscarinic or vagolytic effect on gut motility, but a systemic neuromuscular blocker that needs ventilatory support is impractical for a chronic functional disorder.
- **Neurogenic bladder (obsolete term)** (0.9989): weak M2 blocking activity, but not a recognized or practical therapeutic route.
- **Neurocirculatory asthenia** (0.9981): pancuronium's sympathomimetic-like hemodynamic effects are the opposite of what would be needed.
- **Migraine and migraine with brainstem aura** (0.9970 and 0.9962): no established mechanism.
- **Mitral valve prolapse (familial, general, and MVP1)** (0.9948, 0.9948, 0.9940): a structural valve disorder, and pancuronium's tachycardic effect could be undesirable.
- **Autonomic nervous system disease** (0.9945): the only prediction with a genuine pharmacological link, because pancuronium acts on autonomic pathways. However, the literature describes drug behavior in patients who already have autonomic dysfunction, not treatment of the disease.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for cauda equina syndrome.

---

## Literature Evidence

Currently no related literature available for cauda equina syndrome.

For reference, the publications found for the lower-ranked prediction **autonomic nervous system disease** are indirect. They are mostly anesthesia-management reports, hemodynamic studies, and animal experiments, and none shows that pancuronium treats autonomic disease:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7793215](https://pubmed.ncbi.nlm.nih.gov/7793215/) | 1995 | Clinical hemodynamic study | Acta Anaesthesiol Scand | Compared hemodynamic effects of vecuronium and pancuronium in diabetic patients with autonomic neuropathy during vitrectomy |
| [156745](https://pubmed.ncbi.nlm.nih.gov/156745/) | 1979 | Clinical observational | Intensive Care Med | Autonomic dysfunction in tetanus: morphine controlled sympathetic overactivity; sympathetic effects of pancuronium, d-tubocurarine and alcuronium discussed |
| [24558930](https://pubmed.ncbi.nlm.nih.gov/24558930/) | 2014 | Review | Masui | Anesthetic management in arrhythmogenic right ventricular cardiomyopathy |
| [2677433](https://pubmed.ncbi.nlm.nih.gov/2677433/) | 1989 | Case report | Masui | Anesthesia in a patient with Shy-Drager syndrome |
| [9227591](https://pubmed.ncbi.nlm.nih.gov/9227591/) | 1997 | Preclinical (rat) | Am J Physiol | Esophagocardiovascular reflex in rats |

For neurocirculatory asthenia, one retrieved paper ([2633661](https://pubmed.ncbi.nlm.nih.gov/2633661/), 1989, Ann Fr Anesth Reanim) concerns hemodynamics in liver transplantation with a veno-venous shunt. It is not about the predicted disease and provides no therapeutic evidence.

---

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 152603 | Neocuron Injection | Vial of 2 ml Injection | Valid |
| 175813 | Pancuronium Bromide 2mg Injection | Vial of 2 ml Injection | Valid |
| 180269 | Panconium Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, pancuronium is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-pancuronium-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All three registrations are valid single-ingredient injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-pancuronium-1 -->

---

<!-- review:begin in-lf-20261225-pancuronium-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pancuronium the data hold 3 product entries; entries not marked as discontinued: 3; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 2 ml Injection | 3 |
| Strength (first ingredient only, as recorded) | Pancuronium (4mg) | 2 |
| Strength (first ingredient only, as recorded) | Pancuronium (2mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 3 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pancuronium-1 -->

## Safety Considerations

**Drug Interactions:** 71 interactions were recorded. Major-level examples include:
- Paromomycin
- Kanamycin
- Neomycin

Moderate-level examples include:
- Aminoglycoside and glycopeptide antibiotics (vancomycin)
- Tetracyclines (doxycycline, tetracycline, minocycline)
- Corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone)
- Amphotericin B
- Magnesium salts (magnesium sulfate, magnesium chloride)
- Mannitol
- Metoclopramide
- Trospium

Minor-level example: ranitidine.

Concomitant use with these agents may potentiate or alter neuromuscular blockade. The literature also notes that pancuronium's autonomic and hemodynamic effects (vagolytic tachycardia) could be a safety concern in patients with autonomic instability or arrhythmic conditions.

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for further safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for cauda equina syndrome is supported only by a model score (Evidence Level L5). There are no trials or literature, and no plausible mechanism links neuromuscular blockade to this condition. Pancuronium is also a hospital-administered injectable that requires ventilatory support, which limits practical repurposing. None of the other nine predicted indications has stronger support.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- A credible mechanistic hypothesis and preclinical evidence for any candidate indication
- Route and setting compatibility assessment (injectable, ventilator-supported use)
- Evidence for **autonomic nervous system disease** reviewed first, as the only prediction with a pharmacological link, though current literature is indirect and safety-oriented

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "All three registrations are valid single-ingredient injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200757 (pancuronium bromide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200757) |
| 2026-12-25 | Registration facts for India (counted over 3 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

