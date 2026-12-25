---
layout: default
title: Fluticasone Furoate
parent: Model Prediction Only (L5)
nav_order: 374
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
description: "Fluticasone Furoate: predicted new indication Atopic eczema (evidence level L5). Approved use: Asthma, allergic asthma, intrinsic asthma, allergic rhinitis…"
monitor_inn: "Fluticasone furoate"
predicted_indications: ["atopic eczema", "bronchitis", "2-hydroxyethyl methacrylate sensitization", "dermatitis, atopic", "contact dermatitis", "occupational dermatitis", "phototoxic dermatitis"]
---

# Fluticasone Furoate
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

## Fluticasone Furoate: From Asthma and Allergic Rhinitis to Atopic Eczema
{: .text-alpha }

## One-Sentence Summary

Fluticasone furoate is an intranasal and inhaled corticosteroid, originally used to treat asthma and allergic rhinitis.
The TxGNN model predicts it may be effective for **atopic eczema**, but there are **no registered clinical trials** and **2 publications** that only touch on the topic indirectly (one on adrenal suppression with intranasal steroids, one immunotherapy case report). This is a model-only prediction with very limited direct support.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Asthma, allergic asthma, intrinsic asthma, allergic rhinitis, vasomotor rhinitis |
| Predicted New Indication | Atopic eczema |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluticasone furoate: "Fluticasone furoate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone furoate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is approximately 29.9 times that of dexamethasone and 1.7 times that of fluticasone propionate." ([DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440), label version 2025-03-06; accessed 2026-11-19.) Based on known pharmacology, fluticasone furoate is a potent glucocorticoid receptor agonist with anti-inflammatory and immunosuppressive effects. Its efficacy in allergic airway disease (asthma and allergic rhinitis) is established.

Atopic eczema, asthma and allergic rhinitis are all allergic (atopic) conditions that often occur together. Topical corticosteroids are standard therapy for atopic eczema, so a class-level rationale exists.

The main limitation is formulation. Fluticasone furoate is developed for intranasal and inhaled delivery, and no dermal formulation or skin trial is supported by the data. The prediction therefore rests on class-level reasoning rather than drug-specific evidence.

### Other predicted indications

| Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|
| Bronchitis | 0.9989 | L5 | The most evidence-supported alternative. Indirect evidence from COPD, chronic cough and asthma studies; phenotype and drug-specific contribution unclear |
| 2-Hydroxyethyl methacrylate sensitization | 0.9987 | L5 | Score only, no studies |
| Dermatitis, atopic | 0.9981 | L5 | Duplicate of atopic eczema; consider merging |
| Contact dermatitis | 0.9946 | L5 | Class-level rationale only |
| Occupational dermatitis | 0.9933 | L5 | Computational prediction only |
| Phototoxic dermatitis | 0.9912 | L5 | Computational prediction only |

## Clinical Trial Evidence

Currently no related clinical trials registered for atopic eczema.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19571596](https://pubmed.ncbi.nlm.nih.gov/19571596/) | 2009 | Review | Neuroimmunomodulation | Reviews adrenal suppression with intranasal corticosteroids in allergic rhinitis, which often coexists with asthma and atopic dermatitis. This is a safety topic and does not test the drug in eczema |
| [40066386](https://pubmed.ncbi.nlm.nih.gov/40066386/) | 2025 | Case report | Indian J Otolaryngol Head Neck Surg | Allergen immunotherapy in a patient with autoimmune disease. It does not test fluticasone furoate in eczema |

<!-- review:begin in-lt-20261225-fluticasone_furoate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Fluticasone Furoate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02516592](https://clinicaltrials.gov/study/NCT02516592) | Assessment of Switching From Salmeterol/Fluticasone to Indacaterol/Glycopyrronium in a symtomaticCOPD Patient Cohort | Phase 4 | Completed | 500 | Novartis Investigative Site | 2015-10-13 – 2017-05-04 |
| [NCT00542880](https://clinicaltrials.gov/study/NCT00542880) | Evaluation of Onset of Effect in Patients With Severe Chronic Obstructive Pulmonary Disease (COPD) Treated With Symbicort® Compared to Seretide® | Phase 4 | Completed | 442 | Research Site | 2007-09 – 2008-08 |
| [NCT01313676](https://clinicaltrials.gov/study/NCT01313676) | Study to Evaluate the Effect of Fluticasone Furoate/Vilanterol on Survival in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 16568 | GSK Investigational Site | 2011-01-25 – 2015-07-15 |
| [NCT02571777](https://clinicaltrials.gov/study/NCT02571777) | Study to Compare the Efficacy and Safety of QVM149 With QMF149 in Patients With Asthma | Phase 3 | Completed | 3092 | Novartis Investigative Site | 2015-12-08 – 2019-06-14 |
| [NCT02554786](https://clinicaltrials.gov/study/NCT02554786) | A Multicenter Randomized 52 Week Treatment Double-blind, Triple Dummy Parallel Group Study to Assess the Efficacy and Safety of QMF149 Compared to Mom… | Phase 3 | Completed | 2216 | Novartis Investigative Site | 2015-12-29 – 2019-06-28 |
| [NCT00242775](https://clinicaltrials.gov/study/NCT00242775) | Comparison of the Efficacy/Safety of Symbicort® Turbuhaler®,Seretide™ Diskus™ 50/500 µg & Terbutaline Turbuhaler® 0.4 mg | Phase 3 | Completed | 2100 | Research Site | 2005-05 – 2006-05 |
| [NCT03158311](https://clinicaltrials.gov/study/NCT03158311) | Study to Compare QVM149 and Free Triple Combination of Salmeterol/Fluticasone + Tiotropium | Phase 3 | Completed | 1426 | Novartis Investigative Site | 2018-02-05 – 2019-07-19 |
| [NCT05363202](https://clinicaltrials.gov/study/NCT05363202) | To Study Generic Fluticasone Propionate Inhalation Aerosol for the Treatment of Bronchial Asthma | Phase 3 | Unknown | 790 | Investigational Site 9 · Investigational Site 2 · Investigational Site 6 and 8 more | 2022-04-15 – 2024-08-30 |
| [NCT01511367](https://clinicaltrials.gov/study/NCT01511367) | Comparison of Flutiform, Fluticasone and Seretide in Treatment of Moderate to Severe Asthma in Paediatric Patients | Phase 3 | Completed | 498 | New Dehli | 2012-03 – 2013-11 |
| [NCT01860066](https://clinicaltrials.gov/study/NCT01860066) | A 12 Week Study of QVA149 Compared to Fluticasone/Salmeterol (Advair) for Treatment of COPD | Phase 3 | Withdrawn | 0 | Novartis Investigative Site | 2013-12 – 2014-09 |
| [NCT01836471](https://clinicaltrials.gov/study/NCT01836471) | A Study to Assess the Effect of QAW039 in Non-atopic Asthmatic Patients | Phase 2 | Completed | 345 | Novartis Investigative Site | 2013-05 – 2016-02 |
| [NCT00814216](https://clinicaltrials.gov/study/NCT00814216) | Efficacy, Safety and Pharmacokinetics of QAV680 in Asthma Patients | Phase 2 | Completed | 37 | Novartis Investigative Site | 2008-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-fluticasone_furoate-1 -->

## India Market Information

The recorded products are nasal sprays; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The data compiled for this report do not include approved indication text.

<!-- review:begin in-lic-20261124c-fluticasone_furoate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty single-ingredient registrations are valid in India, all nasal sprays;" Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-fluticasone_furoate-1 -->

<!-- review:begin in-lic-20261201p-fluticasone_furoate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "none are cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-fluticasone_furoate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 5449 | Aramol-F 2 Nasal Spray | Bottle of 120 MDI Nasal Spray | Valid |
| 72535 | Ezicas F 360 Nasal Spray | Bottle of 16 gm Nasal Spray | Valid |
| 84092 | Furamist Nasal Spray | Bottle of 6 gm Nasal Spray | Valid |
| 84258 | Flutiways AZ Nasal Spray | Pump bottle of 70 MDI Nasal Spray | Valid |
| 84752 | Fluoren Nasal Spray | Bottle of 120 MDI Nasal Spray | Valid |
| 85196 | Flution-F Nasal Spray | Bottle of 120 MDI Nasal Spray | Valid |
| 86054 | Furasan Nasal Spray | Bottle of 10 ml Nasal Spray | Valid |
| 86420 | Flyzone-FT Nasal Spray | Pump bottle of 12 ml Nasal Spray | Valid |
| 87090 | Flocare 27.5mcg Nasal Spray | Bottle of 6 gm Nasal Spray | Valid |
| 87998 | FT For 27.5mcg Nasal Spray | Bottle of 1 Nasal Spray | Valid |
| 89142 | Flovetol FT Nasal Spray | Bottle of 6 gm Nasal Spray | Valid |
| 89574 | Flospray 50mcg Nasal Spray | Bottle of 10 ml Nasal Spray | Valid |
| 108857 | Innomist-F 27.5mcg Nasal Spray | Bottle of 120 MDI Nasal Spray | Valid |
| 152092 | Nozispray Nasal Spray | Pump bottle of 120 MDI Nasal Spray | Valid |
| 162387 | Odnase Nasal Spray | Bottle of 6 gm Nasal Spray | Valid |
| 162797 | Orpa Nasal Spray | Bottle of 120 MDI Nasal Spray | Valid |
| 186895 | Ryno Nasal Spray | Bottle of 120 MDI Nasal Spray | Valid |
| 187637 | Rinomist-FP Nasal Spray | Bottle of 100 MDI Nasal Spray | Valid |
| 200078 | Spiroflut Nasal Spray | Bottle of 6 gm Nasal Spray | Valid |
| 200258 | Spiroflut A Nasal Spray | Packet of 7 ml Nasal Spray | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-fluticasone_furoate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fluticasone Furoate the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 120 MDI Nasal Spray | 6 |
| Pack and dosage form | bottle of 6 gm Nasal Spray | 5 |
| Pack and dosage form | bottle of 10 ml Nasal Spray | 2 |
| Pack and dosage form | bottle of 1 Nasal Spray | 1 |
| Pack and dosage form | pump bottle of 120 MDI Nasal Spray | 1 |
| Pack and dosage form | packet of 7 ml Nasal Spray | 1 |
| Pack and dosage form | bottle of 100 MDI Nasal Spray | 1 |
| Pack and dosage form | pump bottle of 70 MDI Nasal Spray | 1 |
| Pack and dosage form | Other items: 2 | 2 |
| Strength (first ingredient only, as recorded) | Fluticasone Furoate (27.5mcg) | 17 |
| Strength (first ingredient only, as recorded) | Fluticasone Furoate (50mcg) | 2 |
| Strength (first ingredient only, as recorded) | Fluticasone Furoate (27.50mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fluticasone_furoate-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text)**: measles, herpes simplex virus keratitis, adrenocortical insufficiency, Addison disease, varicella zoster infection, fungal infectious disease, dermatophytosis, pulmonary tuberculosis, ocular hypertension, glaucoma, parasitic infection, infectious disease, lower respiratory tract disease, paranasal sinus disease, nasal cavity disease, upper respiratory tract disease, adrenal gland hyperfunction, Cushing syndrome.
- **Related literature note**: Intranasal corticosteroids can suppress the hypothalamic-pituitary-adrenal axis (PMID 19571596), which matters if the drug were used over larger skin areas or for long periods.

Please refer to the package insert for full warnings, contraindications and drug interaction information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction score is high, but there are no clinical trials, the literature does not test the drug in eczema, and there is no dermal formulation. The evidence is class-level reasoning only. Of the predicted indications, bronchitis (L3) has the most supporting evidence and may be worth separate consideration as a research question.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator (currently missing and blocking safety screening)
- Mechanism of action data from DrugBank
- Evidence that fluticasone furoate works in atopic eczema, or a feasible dermal formulation
- Comparison against established topical corticosteroids
- If pursuing bronchitis, a defined phenotype (chronic bronchitis within COPD, eosinophilic bronchitis, or chronic cough) and drug-specific evidence

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Fluticasone Furoate Ellipta (fluticasone furoate) prescribing information, Prasco Laboratories](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=d3e797fc-2636-49a0-b89e-5246b18ee440) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "none are cancelled." → points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

