---
layout: default
title: Sulfadiazine
parent: Model Prediction Only (L5)
nav_order: 796
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
monitor_inn: "Sulfadiazine"
predicted_indications: ["pneumocystosis", "punctate epithelial keratoconjunctivitis"]
description: "Sulfadiazine: predicted new indication Pneumocystosis (evidence level L5). In India: 16 listed products (16 not discontinued)"
---

# Sulfadiazine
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

## Sulfadiazine: Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Sulfadiazine is a sulfonamide antibacterial and antiparasitic agent, originally used for toxoplasmosis and related conditions.
The TxGNN model predicts it may be effective for **pneumocystosis**,
but **no clinical trials** are registered and the supporting **literature (19 publications)** is mostly reviews and case reports that do not directly test sulfadiazine for this condition.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9939 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (16 of 16) – CDSCO approval status is not included in this data |
| Number of Listed Products | 16 (valid: 16) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for sulfadiazine: "The systemic sulfonamides are bacteriostatic agents having a similar spectrum of activity. Sulfonamides competitively inhibit bacterial synthesis of folic acid (pteroylglutamic acid) from aminobenzoic acid. Resistant strains are capable of utilizing folic acid precursors or preformed folic acid." ([DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91), label version 2024-09-24; accessed 2026-11-19.) Sulfadiazine belongs to the sulfonamide class, which inhibits dihydropteroate synthase (DHPS) in the folate synthesis pathway. Its efficacy in toxoplasmosis is established, and mechanistically it may be applicable to pneumocystosis.

*Pneumocystis jirovecii* depends on the same folate pathway. The related sulfonamide sulfamethoxazole, combined with trimethoprim, is the standard treatment and prophylaxis for *Pneumocystis* pneumonia. This gives a plausible class-level rationale. One supplied paper also shows that DHPS mutations in *P. jirovecii* confer cross-resistance to sulfa drugs, which supports the idea that sulfonamides act on this target.

However, none of the supplied records shows direct evidence of sulfadiazine efficacy against *Pneumocystis*. Most of the literature covers sulfadiazine in toxoplasmosis and AIDS-related opportunistic infections, or discusses trimethoprim-sulfamethoxazole. Sulfadiazine is not a recognised first-line agent for this indication, and cotrimoxazole is far better established. The very high TxGNN score is a computational prediction and does not replace clinical evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29604970](https://pubmed.ncbi.nlm.nih.gov/29604970/) | 2018 | Review | Handbook of Clinical Neurology | CNS *Toxoplasma* infection in HIV patients; discusses prophylaxis with trimethoprim-sulfamethoxazole |
| [7355683](https://pubmed.ncbi.nlm.nih.gov/7355683/) | 1980 | Review | American Family Physician | Drugs of choice for parasitic diseases; quinine-pyrimethamine-sulfadiazine for resistant malaria, trimethoprim-sulfamethoxazole for pneumocystis pneumonia |
| [2121456](https://pubmed.ncbi.nlm.nih.gov/2121456/) | 1990 | Review | Drugs | Therapy and prophylaxis of systemic protozoan infections, including *Pneumocystis* and *Toxoplasma* |
| [9097375](https://pubmed.ncbi.nlm.nih.gov/9097375/) | 1997 | Review | Seminars in Respiratory Infections | Toxoplasma pneumonia in AIDS and other cell-mediated immunity defects |
| [7909657](https://pubmed.ncbi.nlm.nih.gov/7909657/) | 1994 | Review | Annals of Internal Medicine | Advances in managing AIDS-related opportunistic infections |
| [2645082](https://pubmed.ncbi.nlm.nih.gov/2645082/) | 1989 | Not classified | Clinical Pharmacy | Pyrimethamine-sulfadiazine for *Pneumocystis carinii* pneumonia and toxoplasmosis in AIDS (no abstract available) |
| [2060528](https://pubmed.ncbi.nlm.nih.gov/2060528/) | 1991 | Retrospective chart review | Eur J Clin Microbiol Infect Dis | 35 AIDS patients on toxoplasmosis maintenance therapy; relapses of both toxoplasmosis and pneumocystosis seen |
| [15673759](https://pubmed.ncbi.nlm.nih.gov/15673759/) | 2005 | Laboratory study | Antimicrob Agents Chemother | *P. jirovecii* DHPS mutations confer cross-resistance to sulfa drugs |
| [9122147](https://pubmed.ncbi.nlm.nih.gov/9122147/) | 1997 | Not classified | Presse Médicale | Prevention of parasitic infections in HIV; trimethoprim-sulfamethoxazole is the treatment of choice for *Pneumocystis* prophylaxis |
| [34941194](https://pubmed.ncbi.nlm.nih.gov/34941194/) | 2021 | Case report and review | Medicine | Acute exacerbation of pulmonary toxoplasmosis during corticosteroid therapy |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 6067 | AG X Cream | Tube of 10 gm Cream | Valid |
| 9283 | Argedin Cream | Tube of 10 gm Cream | Valid |
| 14201 | Argisept 1%/0.2% Cream | Tube of 10 gm Cream | Valid |
| 27486 | Burnheal Plus Ointment | Tube of 20 gm Ointment | Valid |
| 29192 | Burnosil Ointment | Tube of 25 gm Ointment | Valid |
| 38277 | Clavora Cream | Tube of 20 gm Cream | Valid |
| 200254 | Salphaz Tablet | Strip of 10 tablets | Valid |
| 201048 | Silvez Plus 1%/0.2% Cream | Tube of 15 gm Cream | Valid |
| 202277 | Silva Cream | Tube of 20 gm Cream | Valid |
| 204669 | Silverine 1% Cream | Tube of 20 gm Cream | Valid |
| 208317 | Safoderm 10% Cream | Tube of 15 gm Cream | Valid |
| 208672 | Silverpin Cream | Tube of 30 gm Cream | Valid |
| 208782 | Saphrine 1%/0.2% Cream | Tube of 250 gm Cream | Valid |
| 209656 | Saphrine 1%/0.2% Ointment | Tube of 15 gm Ointment | Valid |
| 211818 | Silvisyn Cream | Tube of 25 gm Cream | Valid |
| 241802 | Wbc Cream | Tube of 15 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, sulfadiazine is recorded mostly as topical creams and ointments, with an oral tablet (Salphaz Tablet). The Quick Overview and the product table under India Market Information show the current number and status of the product records. Pneumocystosis would require systemic (oral or intravenous) dosing, so the topical products are not relevant to this indication.

<!-- review:begin in-lic-20261201s-sulfadiazine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Of the 16 valid registrations, 15 are topical creams or ointments. Only Salphaz Tablet is an oral product." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-sulfadiazine-1 -->

<!-- review:begin in-lf-20261225-sulfadiazine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Sulfadiazine the data hold 16 product entries; entries not marked as discontinued: 16; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 20 gm Cream | 3 |
| Pack and dosage form | tube of 15 gm Cream | 3 |
| Pack and dosage form | tube of 10 gm Cream | 3 |
| Pack and dosage form | tube of 15 gm Ointment | 1 |
| Pack and dosage form | tube of 25 gm Cream | 1 |
| Pack and dosage form | tube of 25 gm Ointment | 1 |
| Pack and dosage form | tube of 20 gm Ointment | 1 |
| Pack and dosage form | tube of 30 gm Cream | 1 |
| Pack and dosage form | Other items: 2 | 2 |
| Strength (first ingredient only, as recorded) | Sulfadiazine (NA) | 7 |
| Strength (first ingredient only, as recorded) | Sulfadiazine (1%) | 7 |
| Strength (first ingredient only, as recorded) | Sulfadiazine (10%) | 1 |
| Strength (first ingredient only, as recorded) | Sulfadiazine (500mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 16 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-sulfadiazine-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: Conditions linked to sulfadiazine include porphyria, kidney disease, liver disease, gallbladder disease, haematologic disease (thrombocytopenia, neutropenia, agranulocytosis, leukopenia, aplastic anaemia, macrocytic anaemia, folic acid deficiency anaemia), G6PD deficiency, slow acetylation, asthma, urinary tract obstruction, cystinuria, galactosemia and glycogen storage disease.
- **Drug Interactions**: 82 interactions were recorded. The main ones listed are Moderate and include:
  - Sulfonylureas and meglitinides (chlorpropamide, glimepiride, glipizide, glyburide, tolazamide, repaglinide, nateglinide), with a risk of hypoglycaemia
  - Multiple insulin products (aspart, degludec, detemir, glargine, glulisine, lispro, human insulins)
  - Balsalazide, picosulfuric acid and naltrexone
- **Other considerations**: Systemic sulfonamides carry risks such as hypersensitivity and crystalluria.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The only support is a class-level mechanistic link (DHPS inhibition) and a computational prediction. No trials are registered, and no supplied study shows sulfadiazine efficacy against *Pneumocystis*. Established alternatives, especially trimethoprim-sulfamethoxazole, are far better supported, so the evidence is insufficient to advance.

**To proceed, the following is needed:**
- Direct evidence of sulfadiazine activity against *Pneumocystis* (in vitro or animal models, or clinical data)
- A comparison with trimethoprim-sulfamethoxazole to show a clinical niche, such as cotrimoxazole intolerance
- Detailed mechanism of action data
- Package insert warnings and contraindications for the systemic (oral) product, which are currently missing and block safety screening
- A safety monitoring plan for haematologic, renal and hypersensitivity risks

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: sulfadiazine prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6032d6f7-cbce-4e5d-841c-a1e24b616f91) |
| 2026-12-01 | "Of the 16 valid registrations, 15 are topical creams or ointments. Only Salphaz Tablet is " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 16 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

