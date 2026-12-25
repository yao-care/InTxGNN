---
layout: default
title: Terfenadine
parent: Model Prediction Only (L5)
nav_order: 822
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Terfenadine"
predicted_indications: ["nasal cavity disease", "rosacea conjunctivitis"]
description: "Terfenadine: predicted new indication Nasal cavity disease (evidence level L5). In India: 8 listed products (8 not discontinued)"
---

# Terfenadine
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

## Terfenadine: Nasal cavity disease
{: .text-alpha }

## One-Sentence Summary

Terfenadine is a selective H1-receptor antagonist (antihistamine), originally used for allergic rhinitis, conjunctivitis and idiopathic urticaria.
Because this prediction largely overlaps with its existing indications and the drug has well-known cardiac safety problems, the practical repurposing value is low.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9960 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of terfenadine as: Histamine H1 receptor antagonist ([ChEMBL CHEMBL17157 (terfenadine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL17157), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, terfenadine is a selective peripheral H1-receptor antagonist. It blocks histamine from binding to its receptors, which reduces symptoms in histamine-driven allergic conditions.

Allergic urticaria is histamine-mediated, and terfenadine is already used for the closely related idiopathic urticaria. The mechanistic link is therefore highly plausible.

However, the high TxGNN score largely reflects overlap with the existing indication rather than a genuinely new opportunity. Terfenadine was withdrawn from many markets because of QT prolongation and torsades de pointes. Fexofenadine, its active metabolite, is a safer alternative, so there is little rationale to pursue terfenadine itself.

Other predictions follow the same pattern:

| Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|
| Nasal cavity disease | 0.9960 | L5 | Restates the approved rhinitis use; only indirect and preclinical literature |
| Rosacea conjunctivitis | 0.9933 | L5 | Prediction only; histamine is not the main driver of the disease |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

The most relevant publications for allergic urticaria are listed below. All are reviews; none reports terfenadine-specific trial data for this indication.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [1972050](https://pubmed.ncbi.nlm.nih.gov/1972050/) | 1990 | Review | Drugs | Updated review of terfenadine: 60 mg twice daily effectively relieves symptoms of allergic rhinitis and allergic skin conditions, particularly chronic urticaria |
| [25097491](https://pubmed.ncbi.nlm.nih.gov/25097491/) | 2014 | Review | Postepy Dermatol Alergol | Cardiovascular safety of antihistamines; terfenadine and astemizole were withdrawn because of QT prolongation |
| [9506246](https://pubmed.ncbi.nlm.nih.gov/9506246/) | 1998 | Review | Drugs | Fexofenadine (active metabolite of terfenadine) did not prolong QTc at doses up to 480 mg/day |
| [9951950](https://pubmed.ncbi.nlm.nih.gov/9951950/) | 1999 | Review | Drugs | Comparative review of second-generation antihistamines, including terfenadine |
| [7530629](https://pubmed.ncbi.nlm.nih.gov/7530629/) | 1994 | Review | Drugs | Urticaria causes and treatment; non-sedating antihistamines are the mainstay for chronic idiopathic urticaria |
| [1715267](https://pubmed.ncbi.nlm.nih.gov/1715267/) | 1991 | Review | Drugs | Acrivastine was similar in efficacy to terfenadine in seasonal allergic rhinitis |
| [1683523](https://pubmed.ncbi.nlm.nih.gov/1683523/) | 1991 | Review | Ann Allergy | Comparative efficacy of second-generation H1 antihistamines, including terfenadine |
| [1979802](https://pubmed.ncbi.nlm.nih.gov/1979802/) | 1990 | Review | J Allergy Clin Immunol | Terfenadine, astemizole, loratadine and cetirizine are first-line options for allergic rhinoconjunctivitis and chronic urticaria |
| [8630719](https://pubmed.ncbi.nlm.nih.gov/8630719/) | 1996 | Comparative study | Ann Allergy Asthma Immunol | Cetirizine and terfenadine versus placebo in seasonal allergic rhinitis |
| [8103973](https://pubmed.ncbi.nlm.nih.gov/8103973/) | 1993 | Review | Ann Allergy | Evolution of H1-antagonist treatment; second-generation agents are less sedating |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 218740 | Trexyl 60mg Tablet | Strip of 10 tablets | Valid |
| 222731 | Tofrin 60mg Tablet | Strip of 10 tablets | Valid |
| 223058 | Tedin 30mg Syrup | Bottle of 60 ml Syrup | Valid |
| 223459 | Tedin 60mg Tablet | Strip of 10 tablets | Valid |
| 223916 | Terfed 30mg Syrup | Bottle of 50 ml Syrup | Valid |
| 224163 | Trexyl 30mg Suspension | Bottle of 60 ml Suspension | Valid |
| 224458 | Tefdin 60mg Tablet | Strip of 10 tablets | Valid |
| 227829 | Tedin 120mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, terfenadine is recorded as oral tablets, syrups and a suspension. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Manufacturers include Sun Pharmaceutical, Gufic Bioscience, Torrent, Cipla and Psycormedies.

<!-- review:begin in-lic-20261201s-terfenadine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight valid single-ingredient registrations exist in total." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-terfenadine-1 -->

<!-- review:begin in-lf-20261225-terfenadine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Terfenadine the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 5 |
| Pack and dosage form | bottle of 60 ml Suspension | 1 |
| Pack and dosage form | bottle of 60 ml Syrup | 1 |
| Pack and dosage form | bottle of 50 ml Syrup | 1 |
| Strength (first ingredient only, as recorded) | Terfenadine (60mg) | 4 |
| Strength (first ingredient only, as recorded) | Terfenadine (30mg) | 3 |
| Strength (first ingredient only, as recorded) | Terfenadine (120mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-terfenadine-1 -->

## Safety Considerations

- **Contraindications (from knowledge-graph drug-disease associations, not label text)**: hypertension, diabetes mellitus and diabetic ketoacidosis, benign prostatic hyperplasia, coronary artery disease and atherosclerosis, angle-closure glaucoma, and hyperthyroidism (Graves disease, thyrotoxicosis).
- **Cardiac risk**: The published literature reports that terfenadine was withdrawn from many markets because of QT prolongation and torsades de pointes, which depends on CYP3A4 metabolism.
- **Drug Interactions**: 292 interactions are recorded. Major-level examples include:
  - Aprepitant
  - Cimetidine
  - Clarithromycin
  - Dolasetron
  - Miconazole
  - Picosulfuric acid
  - Sodium sulfate
  - Polyethylene glycol (3350 with electrolytes)

  Moderate-level examples include famotidine, loperamide, ondansetron and levofloxacin.

Please also refer to the package insert for label warnings, as these were not available in the data compiled for this report.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is mechanistically plausible but largely duplicates existing indications, and no terfenadine-specific trials support it. Cardiac risk (QT prolongation) and extensive CYP3A4 interactions, together with the availability of safer alternatives such as fexofenadine, argue against further development.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory sources
- Detailed mechanism of action data
- Terfenadine-specific clinical evidence in urticaria, with a head-to-head comparison against fexofenadine or other second-generation antihistamines
- A cardiac safety assessment (QT monitoring and CYP3A4 interaction management plan)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL17157 (terfenadine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL17157) |
| 2026-12-01 | "Eight valid single-ingredient registrations exist in total." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

