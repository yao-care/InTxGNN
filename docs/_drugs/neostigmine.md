---
layout: default
title: Neostigmine
parent: Model Prediction Only (L5)
nav_order: 586
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Neostigmine"
predicted_indications: ["autoimmune disease of peripheral nervous system", "disease of receptor activity", "hypersplenism (disease)", "atypical hemolytic-uremic syndrome with B factor anomaly", "bronchitis", "fetal akinesia deformation sequence", "myasthenia, congenital, refractory to acetylcholinesterase inhibitors"]
description: "Neostigmine: predicted new indication Autoimmune disease of peripheral nervous system (evidence level L5). In India: 10 listed products (10 not discontinued)"
---

# Neostigmine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Neostigmine: Autoimmune disease of peripheral nervous system
{: .text-alpha }

## One-Sentence Summary

Neostigmine is a reversible acetylcholinesterase inhibitor, originally used to treat myasthenia gravis and other neuromuscular junction diseases.
This is essentially a model prediction that sits very close to the already approved indication, not a new repurposing opportunity.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Autoimmune disease of peripheral nervous system |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (10 of 10) – CDSCO approval status is not included in this data |
| Number of Listed Products | 10 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for neostigmine: "Neostigmine methylsulfate is a competitive cholinesterase inhibitor. By reducing the breakdown of acetylcholine, neostigmine methylsulfate induces an increase in acetylcholine in the synaptic cleft which competes for the same binding site as nondepolarizing neuromuscular blocking agents, and reverses the neuromuscular blockade." ([DailyMed: neostigmine prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=95fb1b3d-be9a-fdb4-e053-2a95a90a5e90), label version 2023-05-15; accessed 2026-11-19.) Based on known pharmacology, neostigmine inhibits acetylcholinesterase, which raises acetylcholine levels at the neuromuscular junction. This compensates for the loss of functional acetylcholine receptors in myasthenia gravis.

Thymic hyperplasia is a common pathological feature of autoimmune myasthenia gravis. The high TxGNN score therefore mainly reflects how close this subtype is to the approved myasthenia gravis indication. It does not point to a genuinely new therapeutic use.

**Other predictions in the top 10 (for context):**
- The supporting literature consists of case reports and reviews with no controlled neostigmine data. It is classed as a research question, and neonatal dosing and safety would need separate review.
- **Limb-girdle autoimmune myasthenia and autoimmune disease of the peripheral nervous system (L4):** These are clinical variants or broad categories that overlap with approved myasthenia gravis. The literature is mostly mechanistic, animal or case-level work.
- **Bronchitis (L4):** Cholinesterase inhibition raises bronchial secretions and muscarinic tone, which is unfavourable in airway disease. The only support is a 1952 single case report.
- **Congenital myasthenia refractory to acetylcholinesterase inhibitors:** By definition these patients do not respond to such drugs, and some forms can worsen with them. This should be treated as a safety flag, not a candidate.
- **Hypersplenism, atypical haemolytic-uraemic syndrome, fetal akinesia sequence, and "disease of receptor activity":** No credible mechanistic link or only indirect or preclinical material was found. These are likely TxGNN model (deep learning) artefacts.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for myasthenia gravis with thymus hyperplasia.

They are indirect evidence only.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [40544117](https://pubmed.ncbi.nlm.nih.gov/40544117/) | 2025 | Review | Disease-a-month | Comprehensive overview of treatment options in myasthenia gravis |
| [9535308](https://pubmed.ncbi.nlm.nih.gov/9535308/) | 1998 | Case report | Pediatric Neurology | Preterm infant with transient neonatal MG treated with neostigmine, exchange transfusions and high-dose IVIG |
| [35103168](https://pubmed.ncbi.nlm.nih.gov/35103168/) | 2021 | Case report | Cureus | Transient neonatal MG in a newborn of a mother with MG |
| [37453109](https://pubmed.ncbi.nlm.nih.gov/37453109/) | 2023 | Case report | Prilozi | Transient neonatal MG with hypotonia and respiratory distress |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 134666 | Myostigmin 2.5mg Injection | Vial of 5 ml Injection | Valid |
| 135116 | Myostigmin 0.5mg Injection 1ml | Packet of 10 injections | Valid |
| 152342 | Neotagmin Injection | Vial of 5 ml Injection | Valid |
| 152460 | Neomine 0.5mg Injection | Vial of 1 ml Injection | Valid |
| 152720 | Neomine 2.5mg Injection | Vial of 5 ml Injection | Valid |
| 153909 | Neotroy Injection | Vial of 1 ml Injection | Valid |
| 153984 | Neotroy 0.5mg Injection | Vial of 5 ml Injection | Valid |
| 170196 | Ostig 0.5mg Injection | Vial of 1 ml Injection | Valid |
| 215485 | Tilstigmin Tablet | Strip of 10 tablets | Valid |
| 218793 | Tilstigmin 0.5mg Injection | Vial of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, neostigmine is recorded mostly as injections, with an oral tablet (Tilstigmin Tablet). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-neostigmine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 10 registrations are valid single-ingredient products. Nine are injections and one is an oral tablet (Tilstigmin, Tablets India Limited)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-neostigmine-1 -->

<!-- review:begin in-lf-20261225-neostigmine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Neostigmine the data hold 10 product entries; entries not marked as discontinued: 10; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 4 |
| Pack and dosage form | vial of 5 ml Injection | 4 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Pack and dosage form | packet of 10 injections | 1 |
| Strength (first ingredient only, as recorded) | Neostigmine (0.5mg) | 5 |
| Strength (first ingredient only, as recorded) | Neostigmine (NA) | 2 |
| Strength (first ingredient only, as recorded) | Neostigmine (2.5mg) | 2 |
| Strength (first ingredient only, as recorded) | Neostigmine (15mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 10 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-neostigmine-1 -->

## Safety Considerations

- **Diseases linked to contraindication in the knowledge graph (not label text):** epilepsy, peptic ulcer disease, asthma (including intrinsic and allergic asthma), sudden cardiac arrest, heart conduction disease, peritonitis, hyperthyroidism (including Graves disease and thyrotoxicosis), urinary tract obstruction, and Hirschsprung disease and related syndromes (including Mowat-Wilson syndrome).
- **Drug interactions:** 47 interactions were recorded. The one rated **Major** is **bupropion**. The rest of those listed are rated Moderate, including:
  - Corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide).
  - Anticholinergics and antispasmodics (atropine, hyoscyamine, glycopyrronium, dicyclomine, trospium, clidinium, methscopolamine, mepenzolate), which may oppose neostigmine's effect.
  - Aminoglycosides (neomycin, kanamycin, paromomycin).
  - Bowel preparations (sodium sulfate, polyethylene glycol with electrolytes, picosulfuric acid).
- **Subtype-specific concern:** In congenital myasthenia refractory to acetylcholinesterase inhibitors, the drug may be ineffective or harmful.

Package insert warnings and contraindications were not available in the data compiled for this report. Please refer to the package insert for label-based safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predicted indication is a subtype of myasthenia gravis, which neostigmine already addresses. No trials or literature support it specifically, so the high score reflects model proximity to the approved indication.

**To proceed, the following is needed:**
- Package insert warnings, contraindications and approved indication text from the Indian registrations (currently a blocking gap for safety screening).
- Detailed mechanism of action data.
- Clarification of whether myasthenia gravis with thymus hyperplasia is a clinically distinct target beyond the existing myasthenia gravis indication.
- For neonatal myasthenia gravis, a dedicated review of neonatal dosing, safety and any controlled evidence.
- Route compatibility assessment (not yet performed).

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: neostigmine prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=95fb1b3d-be9a-fdb4-e053-2a95a90a5e90) |
| 2026-12-01 | "All 10 registrations are valid single-ingredient products. Nine are injections and one is " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 10 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

