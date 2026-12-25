---
layout: default
title: Moclobemide
parent: High Evidence (L1-L2)
nav_order: 564
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-24
description: "Moclobemide: predicted new indication Agoraphobia (evidence level L2). Approved use: Anxiety disorder, neurotic disorder, dysthymic disorder"
monitor_inn: "Moclobemide"
predicted_indications: ["agoraphobia", "benign paroxysmal torticollis of infancy"]
---

# Moclobemide
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **2** 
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

## Moclobemide: From Anxiety Disorder to Agoraphobia
{: .text-alpha }

## One-Sentence Summary

Moclobemide is a reversible inhibitor of monoamine oxidase A, originally used for anxiety disorder, neurotic disorder and dysthymic disorder.
The TxGNN model predicts it may be effective for **agoraphobia**, with **no registered clinical trials** but **10 publications** (2 randomised controlled trials among them) currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Anxiety disorder, neurotic disorder, dysthymic disorder |
| Predicted New Indication | Agoraphobia |
| TxGNN Prediction Score | 0.9943 |
| Evidence Level | L2 |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of moclobemide as: Monoamine oxidase A inhibitor ([ChEMBL CHEMBL86304 (moclobemide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL86304), CC BY-SA 3.0; accessed 2026-11-19.) Based on known pharmacology, moclobemide is a reversible inhibitor of monoamine oxidase A (RIMA). It raises synaptic serotonin, norepinephrine and dopamine. This is an inference from the drug class and not from the supplied record. The pharmacology data compiled for this report confirm that it targets MAO-A and MAO-B.

Agoraphobia usually occurs together with panic disorder, and it sits within the same family of anxiety disorders as moclobemide's original indications. Panic disorder with agoraphobia responds to serotonergic and noradrenergic modulation, including SSRIs, tricyclic antidepressants and classical MAO inhibitors. This makes a benefit from moclobemide mechanistically plausible.

The published studies reinforce this. They include randomised trials in panic disorder with agoraphobia and open-label work in social phobia, a closely related condition.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10448444](https://pubmed.ncbi.nlm.nih.gov/10448444/) | 1999 | RCT | Br J Psychiatry | Placebo-controlled trial of moclobemide, cognitive-behavioural therapy and their combination in panic disorder with agoraphobia |
| [10361962](https://pubmed.ncbi.nlm.nih.gov/10361962/) | 1999 | RCT | Eur Arch Psychiatry Clin Neurosci | Moclobemide (450 mg/day) vs clomipramine (150 mg/day) in panic disorder with and without agoraphobia; 135 patients, double-blind |
| [28867934](https://pubmed.ncbi.nlm.nih.gov/28867934/) | 2017 | Review | Dialogues Clin Neurosci | Guideline-based treatment recommendations for anxiety disorders, including panic disorder/agoraphobia |
| [32002937](https://pubmed.ncbi.nlm.nih.gov/32002937/) | 2020 | Review | Adv Exp Med Biol | Psychopharmacological treatment of anxiety disorders based on guidelines and meta-analyses |
| [7717094](https://pubmed.ncbi.nlm.nih.gov/7717094/) | 1995 | Review | Acta Psychiatr Scand Suppl | Reversible MAO-A inhibitors (including moclobemide) in mental disorders; unequivocal antidepressant activity |
| [8313401](https://pubmed.ncbi.nlm.nih.gov/8313401/) | 1993 | Review | Clin Neuropharmacol | Reversible MAO-A inhibitors in panic disorder; they need no dietary restrictions and are better tolerated |
| [12006898](https://pubmed.ncbi.nlm.nih.gov/12006898/) | 2002 | Review / conceptual model | J Clin Psychopharmacol | Interactive model of therapeutic response in panic disorder, using moclobemide data |
| [7954487](https://pubmed.ncbi.nlm.nih.gov/7954487/) | 1994 | Open-label pilot | Clin Neuropharmacol | 35 social phobia outpatients given 300–600 mg/day for 12 weeks; improvement in both fear and avoidance |
| [16850261](https://pubmed.ncbi.nlm.nih.gov/16850261/) | 2006 | Comparative imaging study | Metab Brain Dis | Citalopram vs moclobemide effects on resting brain perfusion in social anxiety disorder |
| [7892341](https://pubmed.ncbi.nlm.nih.gov/7892341/) | 1995 | Case report | Psychiatr Prax | Treatment-refractory panic disorder remitted with imipramine, moclobemide and behaviour therapy |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 138905 | Morex 150mg Tablet | Strip of 10 tablets | Valid |
| 143057 | Morex 300mg Tablet | Strip of 10 tablets | Valid |
| 189367 | Rimarex 150mg Capsule | Strip of 10 capsules | Valid |
| 191809 | Rimarex 300mg Capsule | Strip of 10 capsules | Valid |
| 220789 | Trima 300mg Tablet | Strip of 10 tablets | Valid |
| 221418 | Trima 150mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, moclobemide is recorded as oral tablets and capsules. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124b-moclobemide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Six valid single-ingredient registrations exist in total. The sixth is Trima 300mg Tablet (220789, Intas Pharmaceuticals)." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-moclobemide-1 -->

<!-- review:begin in-lf-20261225-moclobemide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Moclobemide the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | strip of 10 capsules | 2 |
| Strength (first ingredient only, as recorded) | Moclobemide (150mg) | 3 |
| Strength (first ingredient only, as recorded) | Moclobemide (300mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-moclobemide-1 -->

## Safety Considerations

- **Drug Interactions**: The pharmacology data show that moclobemide acts on monoamine oxidase A (MAOA) and monoamine oxidase B (MAOB). No specific interacting drugs or severity levels were identified. As with other MAO inhibitors, combinations with serotonergic or sympathomimetic agents need caution.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Two randomised controlled trials in panic disorder with agoraphobia, plus several reviews, support efficacy, and the drug is already marketed in India. However, no clinical trial is registered for this indication, and the key safety and mechanism data are missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the manufacturers (a blocking gap for safety screening)
- Detailed mechanism of action data
- Confirmation of the approved indication text for the Indian registrations
- Review of the two RCTs for agoraphobia-specific outcomes, since both enrolled panic disorder patients with or without agoraphobia
- A safety monitoring plan, with attention to interactions with serotonergic drugs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL86304 (moclobemide): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL86304) |
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

