---
layout: default
title: Vancomycin
parent: Model Prediction Only (L5)
nav_order: 881
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Vancomycin: predicted new indication Diffuse scleroderma (evidence level L5). Approved use: Clostridium difficile colitis (also staphylococcal infections…"
monitor_inn: "Vancomycin"
predicted_indications: ["diffuse scleroderma", "paratyphoid fever", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "typhoid fever", "blood group incompatibility", "streptococcal pneumonia", "premalignant hematological system disease"]
---

# Vancomycin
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

## Vancomycin: From Clostridium difficile Colitis to Diffuse Scleroderma
{: .text-alpha }

## One-Sentence Summary

Vancomycin is a glycopeptide antibiotic, originally used to treat Gram-positive bacterial infections such as *Clostridium difficile* colitis, staphylococcal infections and endocarditis.
The TxGNN model's top-ranked prediction is **diffuse scleroderma**, but there are **no clinical trials** and only **1 unrelated case report** behind it, so the prediction is essentially model-only and has no plausible biological support.
Among the ten predictions reviewed, only **streptococcal pneumonia** has a credible mechanistic rationale, and it is closer to an extension of existing antibacterial use than to true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | *Clostridium difficile* colitis (also staphylococcal infections, endocarditis, bacterial arthritis, staphylococcal pneumonia) |
| Predicted New Indication | Diffuse scleroderma |
| TxGNN Prediction Score | 0.9992 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for vancomycin: "Vancomycin is an antibacterial drug. […] The bactericidal action of vancomycin results primarily from inhibition of cell-wall biosynthesis. In addition, vancomycin alters bacterial-cell-membrane permeability and RNA synthesis." ([DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560), label version 2026-08-19; accessed 2026-11-19.) Based on established pharmacology, vancomycin binds the D-Ala-D-Ala termini of peptidoglycan precursors and so inhibits bacterial cell wall synthesis. This makes it active against Gram-positive bacteria but not against Gram-negative organisms, whose outer membrane it cannot cross.

For **diffuse scleroderma**, there is no plausible mechanistic link. It is an autoimmune fibrotic disease, and a cell wall synthesis inhibitor has no known action on it. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The only retrieved paper is a case report on erythroderma with sepsis, which is not about scleroderma.

The other predictions follow a similar pattern:
- **Paratyphoid fever, salmonellosis and typhoid fever** are caused by Gram-negative *Salmonella*, which vancomycin cannot effectively penetrate. The retrieved literature consists of resistance surveys, veterinary papers, reviews and case reports, none showing vancomycin benefit.
- **Congenital analbuminemia, polyclonal hyperviscosity syndrome, hyperamylasemia, blood group incompatibility and premalignant hematological system disease** have no mechanistic rationale and no supporting trials or relevant literature.
- **Streptococcal pneumonia** is the exception. *Streptococcus pneumoniae* is Gram-positive, and vancomycin is used clinically for penicillin-resistant pneumococcal infection. Staphylococcal pneumonia is already among its original indications. This is rated L4 and framed as a research question, but the literature is mostly reviews and resistance surveillance rather than comparative efficacy data.

## Clinical Trial Evidence

Currently no related clinical trials registered for diffuse scleroderma, or for any of the other nine predicted indications.

## Literature Evidence

For diffuse scleroderma, the only publication retrieved is a case report that does not address the predicted indication:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [31541072](https://pubmed.ncbi.nlm.nih.gov/31541072/) | 2019 | Case report | The American Journal of Case Reports | Diffuse exfoliative rash with sepsis and eosinophilia in a 56-year-old man, evaluated as possible erythroderma; not about scleroderma |

For the most relevant alternative prediction, streptococcal pneumonia, the best-matched publications are reviews and surveillance studies:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16735146](https://pubmed.ncbi.nlm.nih.gov/16735146/) | 2006 | Review | The American Journal of Medicine | Rising antibiotic-resistant Gram-positive infections (MRSA, VRE) in hospitalised patients |
| [15360092](https://pubmed.ncbi.nlm.nih.gov/15360092/) | 2004 | Review | The American Journal of Medicine | Epidemiology and resistance patterns of *S. pneumoniae* |
| [36028454](https://pubmed.ncbi.nlm.nih.gov/36028454/) | 2022 | Cohort | Indian Journal of Medical Microbiology | Antibiotic resistance rates and penicillin MIC distribution in streptococcal pneumonia, 2013–2019 |
| [10501315](https://pubmed.ncbi.nlm.nih.gov/10501315/) | 1999 | Review | Seminars in Respiratory Infections | Treatment of pneumococcal pneumonia in the setting of emerging resistance |
| [16341681](https://pubmed.ncbi.nlm.nih.gov/16341681/) | 2005 | Review | Eur J Clin Microbiol Infect Dis | Antibiotic management of ventilator-associated pneumonia caused by resistant Gram-positive bacteria |

## India Market Information

The recorded products are injectables. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The data compiled for this report does not include approved indication text for any of them.

<!-- review:begin in-lic-20261201p-vancomycin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty single-ingredient injectable licences are valid in India, with none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-vancomycin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 119513 | Kosvan 500mg Injection | Vial of 1 Injection | Valid |
| 155175 | Nexivan 1gm Injection | Vial of 20 ml Injection | Valid |
| 233499 | Vanking 500mg Injection | Vial of 10 ml Injection | Valid |
| 234085 | Vanking 250mg Injection | Vial of 1 ml Injection | Valid |
| 234302 | Vantox-CP 500mg Injection | Vial of 2 ml Injection | Valid |
| 234558 | Vancocin CP 500mg Injection | Vial of 10 ml Injection | Valid |
| 235341 | Vancocin 500mg Injection | Vial of 1 Injection | Valid |
| 235475 | Vansafe CP 500mg Injection | Vial of 10 ml Injection | Valid |
| 235916 | Vancoled 1gm Injection | Vial of 1 Injection | Valid |
| 236503 | Vantinel 500 Injection | Vial of 1 Powder for Injection | Valid |
| 236610 | Vancoled 500mg Injection | Vial of 1 Injection | Valid |
| 237032 | Vanconom-CP Injection | Vial of 1 Injection | Valid |
| 237628 | Vancozyne Injection | Vial of 1 Injection | Valid |
| 239325 | Vistovanc 1000mg Injection | Vial of 1 Injection | Valid |
| 239528 | Vanconox 500mg Injection | Vial of 1 Injection | Valid |
| 240449 | Vancowel 1000mg Injection | Vial of 1 Injection | Valid |
| 240618 | Vancomate 500mg Injection | Vial of 1 Injection | Valid |
| 240751 | Vancosat 500mg Injection | Vial of 1 Injection | Valid |
| 240987 | Vanconem 500mg Injection | Vial of 1 Injection | Valid |
| 241079 | Vancopark 500mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text)**: kidney disease, pyoureter, neutropenia, agranulocytosis, hearing disorder, and auditory system disease.
- **Drug Interactions**: 454 interactions are recorded. Major-level interactions include human immunoglobulin G (intravenous), human botulinum neurotoxin A/B immune globulin, and live cholera vaccine (*Vibrio cholerae* CVD 103-HgR strain). Moderate-level interactions include nephrotoxic or ototoxic agents (amphotericin B, amikacin, capreomycin, carboplatin, bacitracin), NSAIDs (ketorolac, ibuprofen, diclofenac, celecoxib), and others (metformin, estradiol, ethinylestradiol, mesalazine, balsalazide, ibandronate, cholestyramine).

Package insert warnings and contraindications were not available and should be reviewed separately.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, diffuse scleroderma, has no clinical trials, no relevant literature, and no plausible mechanism. Its high score appears to be a TxGNN model (deep learning) artefact. The Gram-negative infections (typhoid, paratyphoid, salmonellosis) are biologically contradicted by vancomycin's spectrum. Only streptococcal pneumonia is plausible, and it is an extension of existing antibacterial use.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India label (a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- For streptococcal pneumonia, comparative efficacy data and registered trials, if it is pursued as a research question
- No further work is justified for diffuse scleroderma without new biological evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Tyzavan (vancomycin) prescribing information, Hikma Pharmaceuticals USA Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=72e9c5e2-07cc-4a8b-ba64-b2e7619ea560) |
| 2026-12-01 | "Twenty single-ingredient injectable licences are valid in India, with none cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

