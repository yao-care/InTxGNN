---
layout: default
title: Daptomycin
parent: Model Prediction Only (L5)
nav_order: 233
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Daptomycin: predicted new indication Osteoarthritis (evidence level L5). Approved use: Gram-positive bacterial infections"
monitor_inn: "Daptomycin"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "gout", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia-amelogenesis imperfecta syndrome"]
---

# Daptomycin
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **9** 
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

## Daptomycin: From Gram-Positive Bacterial Infections to Osteoarthritis
{: .text-alpha }

## One-Sentence Summary

Daptomycin is a cyclic lipopeptide antibiotic marketed in India as an injectable for Gram-positive bacterial infections.
The TxGNN model predicts it may be effective for **Osteoarthritis**, but there are **no registered clinical trials** and the **10 publications** retrieved concern joint *infections*, not osteoarthritis itself.
This prediction is best viewed as a model artefact rather than a genuine repurposing signal.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Gram-positive bacterial infections (the approved indication text is not recorded in the licence data compiled for this report; this is based on the known antibacterial use of the drug) |
| Predicted New Indication | Osteoarthritis |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for daptomycin: "Daptomycin is an antibacterial drug. […] Daptomycin binds to bacterial cell membranes and causes a rapid depolarization of membrane potential. This loss of membrane potential causes inhibition of DNA, RNA, and protein synthesis, which results in bacterial cell death." ([DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8), label version 2022-01-25; accessed 2026-11-19.) Based on known information, daptomycin is a cyclic lipopeptide antibiotic with activity against Gram-positive bacteria, and its efficacy in bacterial infections is established.

For osteoarthritis, however, no mechanistic link has been established. The retrieved literature covers daptomycin as an antibacterial treatment for osteoarticular and prosthetic joint infections caused by organisms such as *Staphylococcus*. These are infectious conditions, not degenerative osteoarthritis. The high TxGNN score (0.9986) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Other predictions worth noting:**
- **Rheumatoid arthritis** (score 0.9984): this is the only prediction with a plausible hypothesis. A 2025 animal study (PMID 39571268) reported that daptomycin alleviated collagen-induced arthritis by suppressing inflammatory cytokines and the NF-κB pathway, and a follow-up study (PMID 40923559) tested derived lipopeptides. The evidence is preclinical only (Level L4), with no human data. It is better treated as a research question than as a candidate for development.
- **Gout** (score 0.9979): the only report describes daptomycin-induced rhabdomyolysis complicated by acute gouty arthritis. This is an adverse-event signal and potentially harmful.
- **Rare skeletal dysplasias and genetic syndromes** (ranks 5–10, such as pseudoachondroplasia and brachyolmia): prediction only, with no literature and no plausible mechanism.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [23519823](https://pubmed.ncbi.nlm.nih.gov/23519823/) | 2013 | Cohort | Int Orthop | Safety and efficacy of high-dose daptomycin plus rifampicin in Gram-positive osteoarticular infections (infection, not osteoarthritis) |
| [17999973](https://pubmed.ncbi.nlm.nih.gov/17999973/) | 2008 | Cohort | J Antimicrob Chemother | Daptomycin versus standard therapy for osteoarticular infections with *S. aureus* bacteraemia |
| [22511636](https://pubmed.ncbi.nlm.nih.gov/22511636/) | 2012 | Cohort | J Antimicrob Chemother | Clinical experience with daptomycin in knee and hip periprosthetic joint infections |
| [26235888](https://pubmed.ncbi.nlm.nih.gov/26235888/) | 2015 | Cohort | Int J Antimicrob Agents | High-dose daptomycin (>6 mg/kg) for complicated bone, joint and implant-associated infections |
| [21477701](https://pubmed.ncbi.nlm.nih.gov/21477701/) | 2010 | Cohort | Med Clin (Barc) | Spanish experience with daptomycin from the EU-CORE registry |
| [22854340](https://pubmed.ncbi.nlm.nih.gov/22854340/) | 2012 | In vitro | J Antibiot | Susceptibility of *S. aureus* and *S. epidermidis* from prosthetic joint infections |
| [25650692](https://pubmed.ncbi.nlm.nih.gov/25650692/) | 2015 | Cohort | Surg Infect | Ten-year evolution of staphylococcal profiles in osteoarticular infections |
| [23312602](https://pubmed.ncbi.nlm.nih.gov/23312602/) | 2013 | Survey | Int J Antimicrob Agents | Survey of current practice in managing prosthetic joint infections |
| [32206362](https://pubmed.ncbi.nlm.nih.gov/32206362/) | 2020 | Case report | Case Rep Orthop | Chronic *Corynebacterium striatum* septic arthritis in a patient with known osteoarthritis |
| [41853106](https://pubmed.ncbi.nlm.nih.gov/41853106/) | 2026 | Case report | ASM Case Rep | Septic arthritis due to *Corynebacterium propinquum* in a native joint |

None of these studies tests daptomycin as a treatment for osteoarthritis.

<!-- review:begin in-lt-20261225-daptomycin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Daptomycin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00711802](https://clinicaltrials.gov/study/NCT00711802) | Safety and Efficacy Study of Daptomycin in Pediatric Participants (1 to 17 Years-old) With Skin and Skin Structure Infections | Phase 4 | Completed | 396 | Medisys Hospital · MS Ramaiah · MV Hospital and Research Center and 4 more | 2008-07-23 – 2013-10-11 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-daptomycin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 36322 | Cubicin 350mg Injection | Vial of 1 Injection | Valid |
| 60273 | Dapmicin 350mg Injection | Vial of 1 Injection | Valid |
| 61793 | Dapute 350mg Injection | Vial of 1 Injection | Valid |
| 63125 | Daptobio 350mg Injection | Vial of 1 Injection | Valid |
| 64001 | Daptojub 350mg Injection | Vial of 1 Injection | Valid |
| 64857 | Daptovan 350mg Injection | Vial of 1 Injection | Valid |
| 64994 | Daptocure 350mg Injection | Vial of 1 Injection | Valid |
| 109788 | Ivdapt 350mg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, daptomycin is recorded as injectable products, including Cubicin, Ivdapt and Daptojub. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261124b-daptomycin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight valid single-ingredient licences exist in total (the three others are Cubicin by Novartis India, Ivdapt by Fusion Healthcare and Daptojub by Jubilant). All are injectables." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-daptomycin-1 -->

<!-- review:begin in-lf-20261225-daptomycin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Daptomycin the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 8 |
| Strength (first ingredient only, as recorded) | Daptomycin (350mg) | 8 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-daptomycin-1 -->

## Safety Considerations

- **Contraindication signals from the knowledge graph** (these are graph associations, not label text): myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, diarrhoeal disease, *Clostridium difficile* colitis, perinatal necrotising enterocolitis, eosinophilic pneumonia, pulmonary eosinophilia, peripheral neuropathy and peripheral nervous system disease.
- **Muscle toxicity**: a published case describes daptomycin-induced rhabdomyolysis followed by acute gouty arthritis (PMID 36693494).
- **Drug interactions** (12 recorded):
  - Moderate: picosulfuric acid, rosuvastatin, simvastatin, iobenguane (I-131), ibuprofen, diclofenac, ethinylestradiol, celecoxib, cyclosporine, mycophenolic acid. Statins are of particular note given the myopathy and rhabdomyolysis risk.
  - Minor: dicoumarol, warfarin.
- Package insert warnings and contraindications were not available for this report; please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The osteoarthritis prediction has no clinical trials and no supporting literature. The retrieved papers describe joint infections, not degenerative joint disease. The only scientifically interesting lead is rheumatoid arthritis, which rests on animal data alone. Using an antibiotic of last resort in a chronic non-infectious condition also raises concerns about resistance and long-term muscle toxicity.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator (a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- For the rheumatoid arthritis hypothesis: confirmatory preclinical studies, dose translation for an immunomodulatory effect, and a safety and resistance-risk assessment
- Approved indication text for the Indian licences, to confirm the original indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8) |
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

