---
layout: default
title: Dienogest
parent: Model Prediction Only (L5)
nav_order: 265
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Dienogest: predicted new indication Amenorrhea (evidence level L5). Approved use: Not stated in the licence data (literature points to endometriosis)"
monitor_inn: "Dienogest"
predicted_indications: ["amenorrhea (disease)", "primary ovarian failure", "breast fibrocystic disease", "isolated growth hormone deficiency", "symptomatic form of fragile X syndrome in female carrier", "blepharophimosis-epicanthus inversus-ptosis", "hypogonadotropic hypogonadism with or without anosmia", "partial trisomy/tetrasomy of the short arm of chromosome 5", "blepharophimosis-epicanthus inversus-ptosis due to 3q23 rearrangement syndrome", "partial trisomy/tetrasomy of the short arm of chromosome 18"]
---

# Dienogest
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

## Dienogest: From Endometriosis to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Dienogest is a selective progestin marketed in India as a 2 mg oral product; its approved indication text is not available in the data compiled for this report, although the literature points to endometriosis-related use.
The TxGNN model predicts it may be effective for **amenorrhea**, but **no clinical trials** and only **7 loosely related publications** are available. These publications describe amenorrhea mainly as a treatment effect rather than a therapeutic target.
This is a model-driven research question, not an established repurposing opportunity.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data (literature points to endometriosis) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9971 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of dienogest as: Unknown ([ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, dienogest is a fourth-generation progestin with selective progesterone activity, antiproliferative and endometrium-decidualizing effects, and mild antigonadotropic action. It partially suppresses ovulation.

The link to amenorrhea is largely a pharmacological *effect*. Endometriosis treatment often aims to induce amenorrhea and a hypoestrogenic environment. The high TxGNN score probably reflects this association with menstrual-pattern changes rather than a therapeutic indication. Using dienogest in secondary amenorrhea, for example as a progestin challenge or for endometrial protection in hypoestrogenic states, is plausible. However, none of the supplied evidence directly supports it.

Other top-ranked predictions are weaker. These include primary ovarian failure, isolated growth hormone deficiency, hypogonadotropic hypogonadism, fragile X carrier symptoms, BPES variants and chromosomal disorders. They have no trials or literature and are likely network-proximity artifacts. Breast fibrocystic disease (score 0.9960) has one indirect publication on breast effects and is a more plausible secondary research question.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39090694](https://pubmed.ncbi.nlm.nih.gov/39090694/) | 2024 | Systematic review / Bayesian meta-analysis | BMC Pharmacol Toxicol | Summarizes adverse events of dienogest in endometriosis and adenomyosis, including bleeding-pattern changes |
| [29161960](https://pubmed.ncbi.nlm.nih.gov/29161960/) | 2018 | Retrospective cohort (514 women) | Reprod Sci | Long-term (>12 months) dienogest 2 mg was effective and safe in ovarian endometrioma |
| [34405378](https://pubmed.ncbi.nlm.nih.gov/34405378/) | 2022 | Review | Rev Endocr Metab Disord | Endocrine background of hormonal treatments for endometriosis |
| [41329046](https://pubmed.ncbi.nlm.nih.gov/41329046/) | 2026 | Clinical/pharmacodynamic study | Eur J Contracept Reprod Health Care | Further evidence for 2 mg dienogest in endometriosis (inhibition ratio, transformation index) |
| [40543564](https://pubmed.ncbi.nlm.nih.gov/40543564/) | 2025 | Review / imaging | J Pediatr Adolesc Gynecol | Advanced visualization for Müllerian anomalies; only indirectly relevant |
| [34918698](https://pubmed.ncbi.nlm.nih.gov/34918698/) | 2021 | Case report | Medicine | Ovarian granulosa cell tumor in a patient with PCOS; unrelated context |
| [42438810](https://pubmed.ncbi.nlm.nih.gov/42438810/) | 2026 | Case report | JCEM Case Rep | Primary hyperparathyroidism unmasked after dienogest-altered estrogen dynamics (adverse effect) |

For the secondary candidate, breast fibrocystic disease, one publication is available: [19499407](https://pubmed.ncbi.nlm.nih.gov/19499407/) (2009, Gynecol Endocrinol). In a pilot study of 21 women with endometriosis given high-dose dienogest, breast ultrasound showed a significant reduction in mammary gland size and regression of mastopathic changes.

---

<!-- review:begin in-lt-20261225-dienogest-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dienogest is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05332106](https://clinicaltrials.gov/study/NCT05332106) | Bioavailability of Estradiol Valerate and Dienogest 2 mg/2 mg With Regards to Reference Product | Phase 1 | Completed | 10 | Azidus Laboratories Ltd. | 2022-03-12 – 2022-03-22 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-dienogest-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not provided for any of them.

<!-- review:begin in-lic-20261201p-dienogest-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient licences are registered." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-dienogest-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 34961 | Cipgest 2mg Tablet | Strip of 10 tablets | Valid |
| 49017 | Cystease 2mg Tablet | Strip of 14 tablets | Valid |
| 58753 | Dinofirst Tablet | Strip of 14 tablets | Valid |
| 60612 | Dinovas Tablet | Strip of 10 tablets | Valid |
| 60671 | Dinosafe Tablet | Strip of 10 tablets | Valid |
| 61055 | DNG 2mg Tablet | Strip of 15 tablets | Valid |
| 61246 | Dinopil 2mg Tablet | Strip of 10 tablets | Valid |
| 64741 | Dinokem Tablet | Strip of 10 tablets | Valid |
| 65448 | Dinowise 2mg Tablet | Strip of 10 tablets | Valid |
| 68916 | Dienoziv 2 Tablet | Strip of 10 tablets | Valid |
| 71904 | D Num 2mg Tablet | Strip of 10 tablets | Valid |
| 72431 | Endoreg Tablet | Strip of 14 tablets | Valid |
| 73346 | Endofit Tablet | Strip of 10 tablets | Valid |
| 73437 | Endobye Tablet | Strip of 10 tablets | Valid |
| 74382 | Endofree Tablet | Strip of 10 tablets | Valid |
| 112503 | Ibinest Soft Gelatin Capsule | Strip of 10 soft gelatin capsules | Valid |
| 178959 | Primogest 2mg Tablet | Strip of 10 tablets | Valid |
| 215772 | Terozesta 2mg Tablet | Strip of 10 tablets | Valid |
| 230497 | Uvazest 2mg Tablet | Strip of 10 tablets | Valid |
| 244874 | Xenodieno 2mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral.

---

<!-- review:begin in-lf-20261225-dienogest-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dienogest the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 15 |
| Pack and dosage form | strip of 14 tablets | 3 |
| Pack and dosage form | strip of 10 soft gelatin capsules | 1 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Strength (first ingredient only, as recorded) | Dienogest (2mg) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dienogest-1 -->

## Safety Considerations

**Contraindication signals from the knowledge graph** (these are model-derived associations, not label text): hypertension, epilepsy, anxiety and neurotic disorders, porphyria, kidney disease, liver disease, gallbladder disease, hypothyroidism, systemic lupus erythematosus, asthma, diabetes mellitus and diabetic ketoacidosis, hypertriglyceridemia, hypercalcemia and related calcium or phosphorus disorders, female breast carcinoma, and thrombophlebitis.

**Drug Interactions:** 37 interactions were identified. Major-level interactions in the listed subset include:
- Sugammadex
- Griseofulvin
- Bexarotene
- Brigatinib
- Dabrafenib
- Encorafenib

Moderate-level examples include linaclotide, metreleptin, prucalopride, miltefosine, adalimumab, anakinra, cladribine and enasidenib. Ethanol is a minor interaction.

**Case-report signal:** One report describes primary hyperparathyroidism unmasked after dienogest-altered estrogen dynamics, which is relevant to calcium homeostasis.

Please refer to the package insert for label warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The amenorrhea prediction has a high model score, but no clinical trials support it. The literature treats amenorrhea as an expected effect of dienogest rather than a condition it treats, so the evidence is only L4. The other top predictions have no evidence at all.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator (a blocking gap for safety screening)
- Approved indication text for the registered products, to confirm the original indication
- Detailed mechanism-of-action data from DrugBank
- A clear definition of the intended use (for example secondary amenorrhea or progestin challenge), followed by a targeted literature search and trial design
- Further assessment of breast fibrocystic disease as a secondary research question, supported by controlled data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201864 (dienogest): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201864) |
| 2026-12-01 | "Twenty valid single-ingredient licences are registered." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

