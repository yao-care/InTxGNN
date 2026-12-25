---
layout: default
title: Stavudine
parent: Model Prediction Only (L5)
nav_order: 790
evidence_level: L5
indication_count: 3
last_modified_at: 2026-11-24
monitor_inn: "Stavudine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter"]
description: "Stavudine: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). In India: 13 listed products (13 not discontinued)"
---

# Stavudine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **3** 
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

## Stavudine: Feline acquired immunodeficiency syndrome
{: .text-alpha }

## One-Sentence Summary

Stavudine is a nucleoside reverse transcriptase inhibitor originally used to treat HIV infection and AIDS.
The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**, but there are **no clinical trials** and **no publications** supporting this specific prediction.
This is a veterinary indication, so it falls outside the scope of human drug repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9955 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (13 of 13) – CDSCO approval status is not included in this data |
| Number of Listed Products | 13 (valid: 13) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of stavudine as: Human immunodeficiency virus type 1 reverse transcriptase inhibitor ([ChEMBL CHEMBL991 (stavudine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL991), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, stavudine is a thymidine analogue nucleoside reverse transcriptase inhibitor (NRTI). It terminates viral DNA chain elongation, and its efficacy in HIV/AIDS is established.

Feline immunodeficiency virus (FIV) is a lentivirus whose reverse transcriptase is related to that of HIV-1, so a mechanistic rationale is plausible. The very high TxGNN score is most likely driven by the close similarity to the original HIV/AIDS indication, not by independent evidence for FIV.

Two other predictions were also reviewed:
- **Simian immunodeficiency virus (SIV) infection (score 0.9955)**: SIV is a primate lentivirus closely related to HIV, and its reverse transcriptase is susceptible to NRTIs. However, this is a non-human animal infection model. It is best viewed as a preclinical model of the existing HIV indication, not a new human indication.
- **Neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter (score 0.9951)**: No clear mechanistic link exists. Stavudine's mitochondrial toxicity and its risk of peripheral neuropathy argue against benefit and may raise safety concerns. The score likely reflects network-level associations only.

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked predicted indication (or for the two other predictions reviewed).

## Literature Evidence

Currently no related literature is available for the top-ranked indication (feline acquired immunodeficiency syndrome).

For the second-ranked prediction (SIV infection), the following preclinical and indirect publications were found:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22013040](https://pubmed.ncbi.nlm.nih.gov/22013040/) | 2012 | Animal study (non-human primate) | Journal of Virology | Fatal pancreatitis in SIV-infected macaques treated with didanosine and stavudine after CTLA-4 and IDO blockade; a safety signal |
| [15040537](https://pubmed.ncbi.nlm.nih.gov/15040537/) | 2004 | In vitro study | Antiviral Therapy | Susceptibility of HIV-2, SIV and SHIV to 16 approved anti-HIV drugs and one experimental drug |
| [11435599](https://pubmed.ncbi.nlm.nih.gov/11435599/) | 2001 | In vitro study | Journal of Virology | Dideoxynucleoside efficacy against human foamy virus; tangential to SIV |

One further retrieved paper (PMID 9021177) concerns a different compound (SRR-SB3) and has low relevance to stavudine, so it is not listed.

<!-- review:begin in-lt-20261225-stavudine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Stavudine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | NARI Clinic at Gadikhana Dr. Kotnis Municipal Dispensary CRS · NARI Clinic at NIV CRS · NARI Pune CRS and 1 more | 2005-02 – 2015-05 |
| [NCT02670772](https://clinicaltrials.gov/study/NCT02670772) | Dose Optimisation of Stavudine for the Treatment of HIV Infection | Phase 3 | Completed | 1077 | VHS-YRG Care Medical Centre | 2012-07 – 2015-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-stavudine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 80569 | Emduo E 30 Kit | Packet of 3 kit | Valid |
| 82421 | Emduo E 40 mg/150 mg/600 mg Kit | Packet of 3 kit | Valid |
| 125521 | Levemir SE Kit | Packet of 1 Kit | Valid |
| 205204 | Stavex 30mg Capsule | Strip of 10 capsules | Valid |
| 207961 | Stavex 40mg Capsule | Strip of 10 capsules | Valid |
| 208600 | Stadin 40mg Tablet | Strip of 10 tablets | Valid |
| 209713 | Stag 30mg Capsule | Strip of 10 capsules | Valid |
| 209879 | Stag 40mg Capsule | Strip of 10 capsules | Valid |
| 211828 | Stahope 40mg Tablet | Bottle of 60 tablets | Valid |
| 212384 | Stadin 30mg Tablet | Strip of 10 tablets | Valid |
| 238384 | Virolis E 30mg/150mg/600mg Kit | Strip of 3 kit | Valid |
| 240904 | Virostav 40mg Tablet | Strip of 10 tablets | Valid |
| 241251 | Virostav 30mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-stavudine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 13 registrations are currently valid single-ingredient licences." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-stavudine-1 -->

<!-- review:begin in-lf-20261225-stavudine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Stavudine the data hold 13 product entries; entries not marked as discontinued: 13; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | strip of 10 capsules | 4 |
| Pack and dosage form | packet of 3 kit | 2 |
| Pack and dosage form | bottle of 60 tablets | 1 |
| Pack and dosage form | strip of 3 kit | 1 |
| Pack and dosage form | packet of 1 Kit | 1 |
| Strength (first ingredient only, as recorded) | Stavudine (30mg) | 7 |
| Strength (first ingredient only, as recorded) | Stavudine (40mg) | 6 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 13 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-stavudine-1 -->

## Safety Considerations

- **Contraindications / conditions of concern (knowledge graph, not label text)**: kidney disease, pancreatitis, liver disease, fatty liver disease, non-alcoholic steatohepatitis, gallbladder disease, hyperglycemia, diabetes mellitus, diabetic ketoacidosis, peripheral neuropathy and other peripheral nervous system disease, lactic acidosis, substance abuse/dependence, obesity disorder, and monogenic obesity.
- **Drug Interactions**: 134 interactions were identified in total. Those rated moderate include metronidazole, naltrexone, orlistat, rosuvastatin, simvastatin and tinidazole. Others are of unknown severity, for example metformin, omeprazole, pantoprazole, lansoprazole, prednisone, morphine and vancomycin.
- **Mechanism-related concerns**: stavudine's mitochondrial toxicity (inhibition of mitochondrial DNA polymerase gamma) is associated with peripheral neuropathy and lactic acidosis. The macaque study also reported fatal pancreatitis with dideoxynucleoside combinations.

Please refer to the package insert for full warnings and precautions.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The predictions rest on model scores alone (Evidence Level L5 for the top indication, L4 for SIV). The top two are veterinary or animal-model infections that do not support human repurposing. The third has no plausible mechanism and raises safety concerns.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-marketed products
- Mechanism of action data from DrugBank
- A decision on whether veterinary indications are in scope; if not, a review of lower-ranked predictions for human diseases
- Any human clinical or mechanistic evidence for a new indication before reconsidering the decision

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL991 (stavudine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL991) |
| 2026-12-25 | Registration facts for India (counted over 13 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

