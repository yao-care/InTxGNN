---
layout: default
title: Vitamin A
parent: Model Prediction Only (L5)
nav_order: 894
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Vitamin A"
predicted_indications: ["congenital prothrombin deficiency", "biotin metabolic disease", "non-syndromic esophageal malformation", "injury", "cell proliferation disorder", "florid cemento-osseous dysplasia", "segmental odontomaxillary dysplasia", "perinatal disease", "disease by subcellular system affected", "radiation or chemically induced disorder"]
description: "Vitamin A: predicted new indication Congenital prothrombin deficiency (evidence level L5). In India: 8 listed products (8 not discontinued)"
---

# Vitamin A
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

## Vitamin A: Congenital prothrombin deficiency (rank 1); best-supported alternative: perinatal disease (congenital prothrombin deficiency)
{: .text-alpha }

## One-Sentence Summary

Vitamin A is a fat-soluble vitamin originally used to treat vitamin deficiency disorders, including vitamin A deficiency.
The TxGNN model's top-ranked prediction is **congenital prothrombin deficiency**, but that prediction has **no clinical trials and no publications** behind it. Its score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.
Among the ten predictions, the best-supported is **perinatal disease** (specifically bronchopulmonary dysplasia in very-low-birth-weight infants), with **1 clinical trial** and **multiple Cochrane systematic reviews**.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Congenital prothrombin deficiency (rank 1); best-supported alternative: perinatal disease (congenital prothrombin deficiency) |
| TxGNN Prediction Score | 0.9997 |
| Evidence Level | L5 (congenital prothrombin deficiency); L1 (perinatal disease) |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold (congenital prothrombin deficiency); Proceed with Guardrails (perinatal disease, limited to BPD prevention in very-low-birth-weight infants) |

---

## Why is This Prediction Reasonable?

Currently, detailed mechanism of action data is not available. Based on known information, vitamin A (retinol) acts through its metabolite retinoic acid, which binds nuclear retinoic acid receptors to regulate cell differentiation, proliferation, and epithelial integrity. Its efficacy in correcting vitamin A deficiency is established.

**Top-ranked prediction (congenital prothrombin deficiency).** This is a coagulation factor II defect. Vitamin A has no established link to it; vitamin K is the vitamin relevant to prothrombin synthesis. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It should not be acted on without supporting studies.

**Best-supported prediction (perinatal disease).** Vitamin A is needed for lung epithelial integrity and repair. Preterm infants are born with low vitamin A stores, and this is associated with bronchopulmonary dysplasia (BPD). Cochrane reviews of randomised trials indicate that vitamin A supplementation in very-low-birth-weight infants modestly reduces death or oxygen requirement at 36 weeks' postmenstrual age. The supporting evidence covers BPD in preterm infants, a subset of "perinatal disease", not the whole category.

**Other predictions** were mostly weak or not actionable:
- *Biotin metabolic disease, non-syndromic esophageal malformation, florid cemento-osseous dysplasia, segmental odontomaxillary dysplasia*: no direct evidence; the scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. Retinoic acid signalling in foregut development is plausible for the esophageal malformation, but untested and not relevant to postnatal supplementation.
- *Disease by subcellular system affected*: an ontology classification node, not a clinical indication.
- *Injury* (L2): wound-healing reviews and two neonatal trials, but only indirectly relevant.
- *Cell proliferation disorder* and *radiation or chemically induced disorder* (L4): mechanistic and review literature only; categories too broad to define an indication.

---

## Clinical Trial Evidence

No clinical trials were found for the top-ranked prediction, congenital prothrombin deficiency. Trials for the best-supported prediction (perinatal disease) and for other predictions with trial data are shown below.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01115478](https://clinicaltrials.gov/study/NCT01115478) | Not applicable | Completed | 2500 | Zinc and/or vitamin A supplementation to reduce placental malaria and adverse pregnancy outcomes (perinatal disease; partly relevant) |
| [NCT01203488](https://clinicaltrials.gov/study/NCT01203488) | Phase 1/2 | Completed | 807 | Higher-dose vitamin A vs control in extremely-low-birth-weight infants, assessing survival without BPD and sepsis risk (injury; neonatal lung injury setting) |
| [NCT02102711](https://clinicaltrials.gov/study/NCT02102711) | Not applicable | Completed | 62 | Oral vitamin A in neonates under 1500 g to prevent BPD and retinopathy of prematurity (injury; indirectly relevant) |
| [NCT04000789](https://clinicaltrials.gov/study/NCT04000789) | Not applicable | Unknown | 96 | Vitamin A + vitamin E + sodium hyaluronate eye drops vs sodium hyaluronate alone in diabetic retinopathy dry eye (cell proliferation disorder; loosely related) |

---

## Literature Evidence

No publications were found for congenital prothrombin deficiency. Key publications for the best-supported prediction (perinatal disease) and for injury are listed below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27552058](https://pubmed.ncbi.nlm.nih.gov/27552058/) | 2016 | Systematic review (Cochrane) | Cochrane Database Syst Rev | Vitamin A supplementation to prevent mortality and morbidity in very-low-birth-weight infants |
| [21975731](https://pubmed.ncbi.nlm.nih.gov/21975731/) | 2011 | Systematic review (Cochrane) | Cochrane Database Syst Rev | Earlier version of the same review |
| [17943744](https://pubmed.ncbi.nlm.nih.gov/17943744/) | 2007 | Systematic review (Cochrane) | Cochrane Database Syst Rev | Earlier version of the same review |
| [12519545](https://pubmed.ncbi.nlm.nih.gov/12519545/) | 2002 | Systematic review (Cochrane) | Cochrane Database Syst Rev | Earlier version of the same review |
| [10796372](https://pubmed.ncbi.nlm.nih.gov/10796372/) | 2000 | Systematic review (Cochrane) | Cochrane Database Syst Rev | First version of the review; vitamin A for lung growth and epithelial integrity in preterm infants |
| [22742601](https://pubmed.ncbi.nlm.nih.gov/22742601/) | 2012 | Systematic review / meta-analysis | Paediatr Perinat Epidemiol | Vitamin A and carotenoids in pregnancy and maternal, neonatal, and infant outcomes |
| [25222155](https://pubmed.ncbi.nlm.nih.gov/25222155/) | 2014 | Review | JAMA Pediatrics | Vitamin A shortage and risk of bronchopulmonary dysplasia |
| [34181622](https://pubmed.ncbi.nlm.nih.gov/34181622/) | 2021 | Review | Plast Reconstr Surg | Systematic summary of vitamin and mineral interventions in wound care; little evidence for official recommendations |
| [34105132](https://pubmed.ncbi.nlm.nih.gov/34105132/) | 2021 | Meta-analysis | J Spec Oper Med | Vitamin A intake and fracture risk (safety signal at high intake) |
| [40901583](https://pubmed.ncbi.nlm.nih.gov/40901583/) | 2025 | Review | World J Hepatol | Vitamin A toxicity and liver pathology |

---

<!-- review:begin in-lt-20261225-vitamin_a-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Vitamin A is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00222547](https://clinicaltrials.gov/study/NCT00222547) | Deworming and Enhanced Vitamin A Every 6 Month in Rural Indian Children Aged 1-6 | Phase 4 | Completed | 720000 | Shally Awasthi | 1999-01 – 2005-02 |
| [NCT00114868](https://clinicaltrials.gov/study/NCT00114868) | Vitamin A Supplementation in Newborns Study | Phase 3 | Completed | 14035 | Aravind Center for Women and Children | 1998-06 – 2001-04 |
| [NCT00396500](https://clinicaltrials.gov/study/NCT00396500) | Deworming and Vitamin A (DEVTA) Prepilot Study | Phase 3 | Completed | 4000 | Lucknow Commission | 1994-04 – 1996-12 |
| [NCT01138449](https://clinicaltrials.gov/study/NCT01138449) | Efficacy of Newborn Vitamin A Supplementation Versus Placebo in Improving Child Survival (NeoVitA Trial) | N/A | Completed | 44984 | Society for Applied Studies | 2010-06 – 2013-06 |
| [NCT00272116](https://clinicaltrials.gov/study/NCT00272116) | Effect of Zinc and Vitamin A Supplementation on Diarrhea, Physical Growth and Immune Response in Malnourished Children | N/A | Completed | 2482 | All India Institute of Medical Sciences | 1998-02 – 2000-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-vitamin_a-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 73 | Aquasol A Capsule | Bottle of 30 capsules | Valid |
| 122794 | Lycobold Capsule | Strip of 10 capsules | Valid |
| 133468 | M.V.I. Injection | Ampoule of 10 ml Injection | Valid |
| 136508 | Multizac Injection | Vial of 10 ml Injection | Valid |
| 144556 | Multiband Injection | Vial of 10 ml Injection | Valid |
| 218506 | Tilvit Injection | Vial of 10 ml Injection | Valid |
| 233242 | Vitamin A Chewable Tablet | Strip of 10 Chewable Tablets | Valid |
| 233452 | Vitamin A 100000IU Syrup | Bottle of 50 ml Syrup | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, vitamin A is recorded as injection, capsule, syrup and chewable tablet forms. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261106-vitamin_a-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight valid single-ingredient registrations exist in total (injection, capsule, syrup, and chewable tablet forms)." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-vitamin_a-1 -->

---

<!-- review:begin in-lf-20261225-vitamin_a-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Vitamin A the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 10 ml Injection | 3 |
| Pack and dosage form | ampoule of 10 ml Injection | 1 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Pack and dosage form | bottle of 50 ml Syrup | 1 |
| Pack and dosage form | strip of 10 Chewable Tablets | 1 |
| Pack and dosage form | bottle of 30 capsules | 1 |
| Strength (first ingredient only, as recorded) | Vitamin A (1000IU) | 2 |
| Strength (first ingredient only, as recorded) | Vitamin A (2500IU) | 1 |
| Strength (first ingredient only, as recorded) | Vitamin A (1100IU) | 1 |
| Strength (first ingredient only, as recorded) | Vitamin A (100000IU) | 1 |
| Strength (first ingredient only, as recorded) | Vitamin A (1000mg) | 1 |
| Strength (first ingredient only, as recorded) | Vitamin A (50000IU) | 1 |
| Strength (first ingredient only, as recorded) | Other items: 1 | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-vitamin_a-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (not label text): kidney disease, liver disease, gallbladder disease, peptic ulcer disease, sarcoidosis, hypercalcemia, nephrocalcinosis, nephrolithiasis, hypervitaminosis, inflammatory bowel disease (including ulcerative colitis), gastroenteritis, sickle cell anemia, hemolytic anemia, hereditary hemochromatosis, hemosiderosis, Wilson disease, primary hyperoxaluria, and several other metabolic conditions.
- **Drug Interactions** (68 recorded in total; main ones listed):
  - **Major**: isotretinoin, acitretin, tretinoin (additive retinoid toxicity), and tetracycline-class antibiotics (doxycycline, tetracycline, minocycline, omadacycline, demeclocycline, eravacycline, oxytetracycline, sarecycline).
  - **Moderate**: bexarotene, bile-acid sequestrants (cholestyramine, colesevelam, colestipol), sevelamer, selpercatinib.
  - **Minor**: orlistat.
- **Dose-related concerns from the literature**: excess vitamin A is associated with liver toxicity and increased fracture risk, so dosing limits are essential, particularly in neonates and pregnancy.

---

## Conclusion and Next Steps

**Decision: Hold** for the top-ranked prediction (congenital prothrombin deficiency).
**Decision: Proceed with Guardrails** for perinatal disease, limited to BPD prevention in very-low-birth-weight infants.

**Rationale:**
- Congenital prothrombin deficiency has no trials or literature and no plausible mechanism, so its score from the TxGNN model (deep learning) likely reflects similarities the model learned between related diseases, not biological evidence. Perinatal disease is supported by repeated Cochrane reviews and large neonatal trials (L1), though the benefit is modest and the evidence applies to a subset of the category.
- Injury (L2) is only indirectly supported, and the remaining predictions are L4–L5 and not actionable.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the marketed products (currently unavailable and a blocking gap for safety screening)
- Detailed mechanism of action data
- For perinatal disease: a precisely defined indication (BPD prevention in very-low-birth-weight infants), dose, route, and toxicity limits, and an assessment of how the injection burden fits the available Indian formulations
- Route compatibility assessment against the marketed forms (oral, injectable, syrup)
- Safety monitoring plan covering hepatic toxicity, bone effects, and interactions with retinoids and tetracyclines

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

