---
layout: default
title: Amikacin
parent: Model Prediction Only (L5)
nav_order: 48
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Amikacin: predicted new indication Paratyphoid fever (evidence level L5). Approved use: Bacterial pneumonia, Pseudomonas aeruginosa infection…"
monitor_inn: "Amikacin"
predicted_indications: ["paratyphoid fever", "diffuse scleroderma", "punctate epithelial keratoconjunctivitis", "typhoid fever", "epiglottitis", "salmonellosis", "congenital analbuminemia", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "meningococcemia"]
---

# Amikacin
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

## Amikacin: From Bacterial Infections to Paratyphoid Fever
{: .text-alpha }

## One-Sentence Summary

Amikacin is an aminoglycoside antibiotic originally used for serious Gram-negative and other bacterial infections, such as bacterial pneumonia, Pseudomonas aeruginosa infection and bacterial meningitis.
The TxGNN model predicts it may be effective for **paratyphoid fever**, but the evidence is thin: **no clinical trials** are registered and the **8 publications** retrieved are almost entirely epidemiology, antibiogram data and case reports.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Bacterial pneumonia, Pseudomonas aeruginosa infection, bacterial meningitis and other bacterial infections (approved indication text is not available in the India registrations) |
| Predicted New Indication | Paratyphoid fever |
| TxGNN Prediction Score | 0.9982 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for amikacin: "Amikacin, an aminoglycoside, binds to the prokaryotic ribosome, inhibiting protein synthesis in susceptible bacteria. It is bactericidal in vitro against Gram-positive and Gram-negative bacteria." ([DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890), label version 2026-07-27; accessed 2026-11-19.) Based on known information, amikacin is an aminoglycoside that inhibits the bacterial 30S ribosomal subunit and has activity against Gram-negative bacteria. Its efficacy in Gram-negative infections is established, and *Salmonella* Paratyphi is a Gram-negative Enterobacterales pathogen, so activity is biologically plausible.

There are important limits. *Salmonella* is an intracellular pathogen, and aminoglycosides penetrate cells poorly, which restricts their usefulness in enteric fever. The retrieved literature does not show controlled evidence of amikacin efficacy in paratyphoid fever. The high TxGNN score mostly reflects similarity to other antibacterial uses.

The closely related prediction of typhoid fever (rank 4) has somewhat stronger support. An in vitro study (PMID 19554971) found 464 *S.* Typhi isolates sensitive to amikacin and gentamicin. Amikacin has also appeared in case reports as part of combination regimens. However, a small clinical study (PMID 2598731) reported a clinical effective rate of only 36.4% with amikacin (11 patients) versus 100% with ofloxacin. Amikacin might at most be a salvage option for extensively drug-resistant isolates, which would need clinical validation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10505326](https://pubmed.ncbi.nlm.nih.gov/10505326/) | 1999 | Case report | Pediatric Hematology and Oncology | Child with leukaemia and acalculous cholecystitis due to *S.* Paratyphi B treated successfully with cefepime, amikacin and granulocyte support |
| [18383953](https://pubmed.ncbi.nlm.nih.gov/18383953/) | 2007 | Cohort | Journal of the Indian Medical Association | Prospective study of 145 children with enteric fever, covering clinical profile and antibiotic sensitivity of *S.* Typhi and Paratyphi |
| [27407999](https://pubmed.ncbi.nlm.nih.gov/27407999/) | 2007 | Observational | Medical Journal, Armed Forces India | Susceptibility of 45 enteric fever isolates in northern India; chloramphenicol sensitivity re-emerging |
| [2516600](https://pubmed.ncbi.nlm.nih.gov/2516600/) | 1989 | Clinical report | Mikrobiyoloji Bulteni | Treatment and antibiogram results in 48 patients with resistant paratyphi B infection |
| [16410091](https://pubmed.ncbi.nlm.nih.gov/16410091/) | 2006 | Case series | Journal of Pediatric Surgery | Four children with splenic abscess managed by percutaneous drainage plus antibiotics |
| [8354556](https://pubmed.ncbi.nlm.nih.gov/8354556/) | 1993 | Surveillance | Indian Journal of Pathology & Microbiology | Multidrug-resistant *S.* Typhi in Ludhiana; resistant strains remained sensitive to aminoglycosides and ciprofloxacin |
| [14596347](https://pubmed.ncbi.nlm.nih.gov/14596347/) | 2003 | Epidemiology | The New Microbiologica | Occurrence of *S.* Typhi and Paratyphi in Jordan |
| [30724049](https://pubmed.ncbi.nlm.nih.gov/30724049/) | 2018 | Surveillance | Pakistan Journal of Biological Sciences | Isolation and identification of *S.* Paratyphi from enteric fever patients in Quetta |
| [26905550](https://pubmed.ncbi.nlm.nih.gov/26905550/) | 2014 | Surveillance | JNMA | Blood culture isolates and antibiogram in a teaching hospital |

<!-- review:begin in-lt-20261225-amikacin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Amikacin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00360607](https://clinicaltrials.gov/study/NCT00360607) | A Comparative Phase IV Study Evaluating Efficacy & Safety Of Magnex(Cefoperazone-Sulbactam) In Intraabdominal Infections | Phase 4 | Completed | 307 | Pfizer Investigational Site | 2004-07 – 2005-04 |
| [NCT06808074](https://clinicaltrials.gov/study/NCT06808074) | A Study to Evaluate Role of Inhaled Amikacin to Prevent Ventilator Associated Pneumonia in Patients With Cirrhosis | Phase 4 | Recruiting | 162 | AIG Hospitals · Asian Institute of Gastroenterology | 2025-02-12 – 2026-05 |
| [NCT01290003](https://clinicaltrials.gov/study/NCT01290003) | Role of Antibiotics in Preventing Infection in Babies Born Through Meconium Stained Liquor | N/A | Completed | 250 | Kalawati Saran children's Hospital, Lady Hardinge Medical College | 2010-06 – 2011-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 3 trials found, 3 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-amikacin-1 -->

## India Market Information

Approved indication text is not available for these registrations.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 18068 | Amitus 100mg Injection | Vial of 1 Injection | Valid |
| 20010 | Ambix 500mg Injection | Vial of 1 Injection | Valid |
| 21336 | Amikamin 100mg Injection | Vial of 2 ml Injection | Valid |
| 22646 | Amtric 250 Injection | Vial of 1 Injection | Valid |
| 24332 | Amizom 100mg Injection | Vial of 1 Injection | Valid |
| 25160 | Amicid 250mg Injection | Vial of 1 Injection | Valid |
| 25443 | Amitop 500mg Injection | Vial of 2 ml Injection | Valid |
| 33349 | Betakacin 500mg Injection | Vial of 2 ml Injection | Valid |
| 82501 | Elmik 500mg Injection | Vial of 2 ml Injection | Valid |
| 112688 | Ikacin 500mg Injection | Vial of 2 ml Injection | Valid |
| 140878 | Mik 250mg Injection | Vial of 2 ml Injection | Valid |
| 148230 | Mikmor 100mg Injection | Vial of 1 Injection | Valid |
| 149015 | Mikadil 100 Injection | Vial of 2 ml Injection | Valid |
| 149071 | Mikadef 500mg Injection | Vial of 2 ml Injection | Valid |
| 150047 | Mikawinn 500mg Injection | Vial of 1 Injection | Valid |
| 150086 | Mikanes 500mg Injection | Vial of 1 Injection | Valid |
| 160847 | Narish 250mg Injection | Vial of 1 Injection | Valid |
| 170930 | Oin 500mg Injection | Vial of 1 Injection | Valid |
| 241229 | Vesnik 500mg Injection | Vial of 2 ml Injection | Valid |
| 241405 | Vicemika 100mg Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The recorded products are injectables. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-amikacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient injectable products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-amikacin-1 -->

<!-- review:begin in-lf-20261225-amikacin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Amikacin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 10 |
| Pack and dosage form | vial of 2 ml Injection | 10 |
| Strength (first ingredient only, as recorded) | Amikacin (500mg) | 10 |
| Strength (first ingredient only, as recorded) | Amikacin (100mg) | 6 |
| Strength (first ingredient only, as recorded) | Amikacin (250mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-amikacin-1 -->

## Safety Considerations

- **Disease-level cautions (from the knowledge graph, not label text)**: the following conditions are linked to amikacin as contraindications or cautions: kidney disease, pyoureter, hypercalcemia, nephrocalcinosis, phosphorus metabolism disease, central nervous system origin vertigo, myasthenia gravis (including adult-onset), neuromuscular junction disease, and parkinsonian disorders including Parkinson disease.
- **Drug Interactions**: 212 interactions were identified. The major-level interactions in the data compiled for this report are **magnesium sulfate** and **mannitol**. Moderate interactions include other aminoglycosides (kanamycin, neomycin), amphotericin B formulations, acetylsalicylic acid, mesalazine and related drugs, and several proton pump inhibitors (omeprazole, esomeprazole, lansoprazole, pantoprazole, rabeprazole).

Please refer to the package insert for key warnings and contraindications, as label text was not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The paratyphoid fever prediction has no clinical trials and only epidemiology, surveillance and case-level literature, with no controlled evidence of amikacin efficacy. Poor intracellular penetration of aminoglycosides, together with their nephrotoxicity and ototoxicity risks, argues against advancing this indication, and established alternatives exist for enteric fever.

**To proceed, the following is needed:**
- Package insert warnings and contraindications (a blocking gap for safety screening)
- Detailed mechanism of action data
- Controlled or comparative clinical data on amikacin in enteric fever, ideally focused on drug-resistant isolates
- Review of the related typhoid fever prediction (rank 4, evidence L3), which is a stronger candidate for a research question than paratyphoid fever alone

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: amikacin sulfate prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f260ff2a-76a0-4672-9516-91c344b67890) |
| 2026-12-01 | "All 20 registrations are valid single-ingredient injectable products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 3 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

