---
layout: default
title: Ampicillin
parent: Model Prediction Only (L5)
nav_order: 58
evidence_level: L5
indication_count: 9
monitor_inn: "Ampicillin"
predicted_indications: ["laryngitis", "Ureaplasma urethritis", "chronic rhinosinusitis", "chronic ethmoidal sinusitis", "gingivitis", "paranasal sinus neoplasm (disease)", "bacterial arthritis", "conjunctivitis", "pericoronitis"]
last_modified_at: 2026-11-24
description: "Ampicillin: predicted new indication laryngitis (evidence level L5). In India: at least 20 listed products"
---

# Ampicillin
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

## Ampicillin: beta-lactam inhibitor of bacterial cell wall synthesis → laryngitis
{: .text-alpha }

## One-Sentence Summary

Ampicillin is a beta-lactam antibiotic that inhibits bacterial cell wall synthesis and is marketed in India in many products.
The TxGNN model predicts it may be effective for **laryngitis**, but no clinical trials are registered, and the 19 retrieved publications are mostly case reports, reviews and unrelated studies, with no direct ampicillin efficacy data for laryngitis.
The evidence for this prediction is therefore weak, and the recommendation is to hold.

<!-- review:begin in-lic-20261124c-ampicillin-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Ampicillin is a beta-lactam antibiotic that inhibits bacterial cell wall synthesis and is marketed in India in many single-ingredient products." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-ampicillin-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | laryngitis |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Ampicillin is a beta-lactam antibiotic that blocks bacterial cell wall synthesis. This description rests on the drug's known class behaviour. According to the Mechanism of Action section of the US FDA-approved prescribing information for ampicillin: "Ampicillin is similar to penicillin in its bactericidal action against susceptible bacteria during the stage of active multiplication. It acts through the inhibition of cell wall biosynthesis that leads to the death of the bacteria." ([DailyMed: ampicillin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4134cd79-c895-4e6e-b1d5-8e01c38bf2d1), label version 2026-07-27; accessed 2026-11-20.)

Some bacterial infections of the upper airway, such as epiglottitis, laryngeal abscess and deep neck infection, overlap biologically with laryngitis. Ampicillin has been used in several of these conditions, for example in paediatric epiglottitis, so a bacterial-airway link is plausible.

There are important limits. Most laryngitis is viral, so an antibacterial would not be expected to help in most cases. The retrieved papers mostly concern epiglottitis, abscess, croup or neck infections rather than laryngitis itself. They contain no direct efficacy data for ampicillin in laryngitis. Under the evidence rules, this places the prediction at L5: model prediction only, with no cited study that directly addresses the disease.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

The publications below are the most relevant retrieved. None studies ampicillin in laryngitis itself.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [3977063](https://pubmed.ncbi.nlm.nih.gov/3977063/) | 1985 | Review | Anaesth Intensive Care | Chart review of 161 children with acute epiglottitis; 45 complications and 5 deaths; airway management is the priority |
| [3026014](https://pubmed.ncbi.nlm.nih.gov/3026014/) | 1986 | Not classified | Rev Infect Dis | Sulbactam/ampicillin for acute epiglottitis in children, where about 25% of Hib strains produce beta-lactamase |
| [3290661](https://pubmed.ncbi.nlm.nih.gov/3290661/) | 1988 | Not classified | Monatsschr Kinderheilkd | 27 children with epiglottitis; ampicillin-resistant Hib appeared and changed treatment choices |
| [6881564](https://pubmed.ncbi.nlm.nih.gov/6881564/) | 1983 | Not classified | Anesth Analg | 23 children with epiglottitis treated with ampicillin or chloramphenicol; duration of intubation and fever reviewed |
| [3322611](https://pubmed.ncbi.nlm.nih.gov/3322611/) | 1987 | Not classified | Clin Otolaryngol Allied Sci | 19 adult epiglottitis cases; bacteriology and treatment principles |
| [2603419](https://pubmed.ncbi.nlm.nih.gov/2603419/) | 1989 | Review | West J Med | 9 adults with acute epiglottitis; 4 needed intubation |
| [35923122](https://pubmed.ncbi.nlm.nih.gov/35923122/) | 2023 | Case report/Review | Ann Otol Rhinol Laryngol | Spontaneous laryngeal abscess case with review of reported cases |
| [25944348](https://pubmed.ncbi.nlm.nih.gov/25944348/) | 2015 | Cohort | Otolaryngol Head Neck Surg | Perioperative antibiotic choice in laryngectomy and its link to complications |
| [39879424](https://pubmed.ncbi.nlm.nih.gov/39879424/) | 2025 | Not classified | CoDAS | Quality assessment of laryngitis and pharyngitis clinical guidelines (AGREE II) |
| [41536375](https://pubmed.ncbi.nlm.nih.gov/41536375/) | 2025 | Not classified | Cureus | Case showing when a croup diagnosis should be reconsidered |

---

## India Market Information

At least 20 valid licences are recorded, and the list may be partial.

<!-- review:begin in-lic-20261124c-ampicillin-2 -->

> **Review correction (2026-11-24)**: Originally stated: "At least 20 valid single-ingredient licences are recorded, and the list may be partial." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-ampicillin-2 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 149 | Ampilox Capsule | Strip of 15 capsules | Valid |
| 3376 | Ampoxin 250mg Injection | Vial of 5 ml Injection | Valid |
| 6942 | Ampilox 250 mg/250 mg Injection | Vial of 1 Injection | Valid |
| 18307 | Allclox 125 mg/125 mg Capsule | Strip of 10 capsules | Valid |
| 28056 | Biocilin 500mg Injection | Vial of 1 Injection | Valid |
| 64016 | Dicillin Forte 500mg Capsule | Strip of 4 capsules | Valid |
| 98378 | Gerciclox Kid Tablet | Strip of 10 tablets | Valid |
| 118507 | KLOXAMP 250MG/250MG CAPSULE | Strip of 10 capsules | Valid |
| 126706 | Lactoclox 250mg/250mg Capsule | Strip of 10 capsules | Valid |
| 137962 | Megapen 125mg/125mg Injection | Vial of 2 ml Injection | Valid |
| 140771 | Magalox DC 250mg/250mg Tablet | Strip of 10 tablets | Valid |
| 143300 | MPClox L Capsule | Strip of 10 capsules | Valid |
| 186416 | Roscillin 125mg Dry Syrup | Bottle of 30 ml Dry Syrup | Valid |
| 202146 | Sultapro 1.5gm Injection | Vial of 1 Injection | Valid |
| 205417 | Sulbact 1000 mg/500 mg Injection | Vial of 1 ml Injection | Valid |
| 212580 | Synthocilin 100mg Oral Drops | Bottle of 10 ml Oral Drops | Valid |
| 212743 | Syncocin 250mg/250mg Capsule | Strip of 10 capsules | Valid |
| 220902 | T Cillin 250mg Capsule | Strip of 10 capsules | Valid |
| 224818 | Topclox 250 mg/250 mg Capsule | Strip of 10 capsules | Valid |
| 250002 | Zyclox 250 mg/250 mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-ampicillin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ampicillin the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 8 |
| Pack and dosage form | vial of 1 Injection | 3 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | bottle of 10 ml Oral Drops | 1 |
| Pack and dosage form | vial of 2 ml Injection | 1 |
| Pack and dosage form | bottle of 30 ml Dry Syrup | 1 |
| Pack and dosage form | strip of 4 capsules | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | Other items: 2 | 2 |
| Strength (first ingredient only, as recorded) | Ampicillin (250mg) | 10 |
| Strength (first ingredient only, as recorded) | Ampicillin (125mg) | 4 |
| Strength (first ingredient only, as recorded) | Ampicillin (500mg) | 2 |
| Strength (first ingredient only, as recorded) | Ampicillin (1000mg) | 2 |
| Strength (first ingredient only, as recorded) | Ampicillin (100mg) | 1 |
| Strength (first ingredient only, as recorded) | Ampicillin (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ampicillin-1 -->

## Safety Considerations

- **Drug Interactions**: 61 interactions are recorded. Moderate-level interactions include doxycycline, minocycline, tetracycline, kanamycin, balsalazide, lansoprazole, dexlansoprazole and picosulfuric acid. Clarithromycin is rated minor.

Please refer to the package insert for warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is very high, but there are no clinical trials and no publication directly studies ampicillin in laryngitis. Most laryngitis is viral, so a benefit is doubtful, and antibiotic stewardship also argues against use without stronger evidence.

**To proceed, the following is needed:**
- Controlled studies of ampicillin in bacterially confirmed laryngitis
- Detailed mechanism of action data
- Package insert warnings and contraindications from the local licences
- A clear definition of which bacterial laryngeal subtypes, if any, are the target

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism of action data are not otherwise available in the data compiled for this report, so this description rests on the drug's known class behaviour" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: ampicillin prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4134cd79-c895-4e6e-b1d5-8e01c38bf2d1) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-24 | Removed: the single-ingredient claim | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

