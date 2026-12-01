---
layout: default
title: Cefazolin
parent: Model Prediction Only (L5)
nav_order: 152
evidence_level: L5
indication_count: 8
monitor_inn: "Cefazolin"
predicted_indications: ["infectious otitis media", "bronchitis", "middle ear disease", "chronic otitis media", "suppurative otitis media", "otosalpingitis", "non-suppurative otitis media", "allergic otitis media"]
last_modified_at: 2026-11-24
description: "Cefazolin: predicted new indication infectious otitis media (evidence level L5). In India: at least 20 listed products"
---

# Cefazolin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **8** 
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

## Cefazolin: first-generation cephalosporin (inhibitor of bacterial cell wall synthesis) → infectious otitis media
{: .text-alpha }

## One-Sentence Summary

Cefazolin is a first-generation injectable cephalosporin antibiotic that is marketed in India.
The TxGNN model predicts it may be effective for **infectious otitis media**, with a score of **0.9944**.
There are **no registered clinical trials** and only **2 publications** retrieved, and neither directly studies cefazolin for this disease. The evidence is therefore model prediction only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | infectious otitis media |
| TxGNN Prediction Score | 0.9944 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Cefazolin is a beta-lactam antibiotic. It inhibits bacterial cell wall synthesis and covers gram-positive organisms such as streptococci and methicillin-susceptible staphylococci. These organisms are among those that cause otitis media. According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for cefazolin: "Cefazolin is an antibacterial drug. […] Cefazolin is a bactericidal agent that acts by inhibition of bacterial cell wall synthesis." ([DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4), label version 2026-08-31; accessed 2026-11-20.)

There are important limits to this rationale. Cefazolin has limited coverage of *Haemophilus* and gram-negative bacteria, which are common in otitis media. It also has poor oral bioavailability and limited middle-ear penetration. It is an injectable product only, which makes routine use in a mostly outpatient, often pediatric condition impractical.

The retrieved literature does not change this picture. One paper is a 2025 case report of ceftazidime-cefazolin empiric therapy in pediatric Gradenigo syndrome, a complication of otitis media. The combination makes it impossible to attribute any effect to cefazolin alone. The other paper, on Stevens-Johnson syndrome management, is not relevant to the question.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39567876](https://pubmed.ncbi.nlm.nih.gov/39567876/) | 2025 | Case report | Ann Otol Rhinol Laryngol | Ceftazidime-cefazolin empiric therapy in pediatric Gradenigo syndrome (a complication of otitis media); the combination prevents attributing the effect to cefazolin |
| [3742953](https://pubmed.ncbi.nlm.nih.gov/3742953/) | 1986 | Review | Clin Pharm | Stevens-Johnson syndrome case and literature review; otitis media appears only as the child's prior illness, so it is not relevant |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 7910 | Azolin 500mg Injection | Vial of 1 Injection | Valid |
| 8264 | Ancef XP 1.125gm Injection | Vial of 1 Injection | Valid |
| 8334 | Ancef XP 281.25mg Injection | Vial of 1 Injection | Valid |
| 10451 | Alcizon 1gm Injection | Vial of 1 Injection | Valid |
| 13081 | Alcizon 500mg Injection | Vial of 1 Injection | Valid |
| 14583 | Alcizon 250mg Injection | Vial of 1 Injection | Valid |
| 19263 | Ancef XP 140.625mg Injection | Vial of 1 Injection | Valid |
| 32660 | Bizo 500mg Injection | Vial of 1 Injection | Valid |
| 44638 | Cezolin 500mg Injection | Vial of 1 Injection | Valid |
| 45152 | Cefadin 1000mg Injection | Vial of 1 Injection | Valid |
| 49682 | Cezolin 250mg Injection | Vial of 1 Injection | Valid |
| 151913 | Nostof 1gm Injection | Vial of 1 Injection | Valid |
| 153715 | Nostof 250mg Injection | Vial of 1 Injection | Valid |
| 156194 | Negcin 1gm Injection | Vial of 1 Injection | Valid |
| 168602 | Ozolin 1000mg Injection | Vial of 1 Powder for Injection | Valid |
| 169724 | Ozolin 500mg Injection | Vial of 1 Powder for Injection | Valid |
| 172737 | Ozolin 250mg Injection | Vial of 1 Powder for Injection | Valid |
| 185235 | Reflin 1gm Injection | Vial of 5 ml Injection | Valid |
| 205773 | Sefazol 1000mg Injection | Vial of 1 Injection | Valid |
| 208611 | Sefazol 500mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The list above is partial, and the records may be incomplete.

<!-- review:begin in-lic-20261201p-cefazolin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The local data show 20 valid single-ingredient licences and no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-cefazolin-1 -->

## Safety Considerations

- **Drug Interactions**: 112 interactions were recorded. The moderate-level ones are with the aminoglycosides kanamycin, neomycin and streptomycin, and with picosulfuric acid. Other recorded interactions have unclassified severity, including calcitriol, epinephrine, amphotericin B, mannitol, acetylsalicylic acid, amoxicillin, metformin, omeprazole and morphine.

For warnings and contraindications, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high (0.9944), but no clinical trial or publication directly studies cefazolin for infectious otitis media. The single case report involves a combination regimen. Cefazolin's spectrum and injectable-only route also fit this condition poorly.

**To proceed, the following is needed:**
- Direct clinical evidence of cefazolin as a single agent in otitis media, or in its complications
- Review of the local pathogen spectrum and susceptibility, especially *Haemophilus influenzae* and *Streptococcus pneumoniae*
- Assessment of middle-ear penetration and whether an injectable-only route is practical
- Detailed mechanism of action data and the package insert warnings and contraindications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism of action data is not otherwise available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Cefazolin (cefazolin sodium) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d91a8d13-99a0-4d87-88dc-71cbd37922b4) |
| 2026-12-01 | "The local data show 20 valid single-ingredient licences and no cancelled ones." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

