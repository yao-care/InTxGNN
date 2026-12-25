---
layout: default
title: Prochlorperazine
parent: Model Prediction Only (L5)
nav_order: 703
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Prochlorperazine: predicted new indication Retinal dystrophy with or without extraocular anomalies (evidence level L5). Approved use: Schizophrenia"
monitor_inn: "Prochlorperazine"
predicted_indications: ["retinal dystrophy with or without extraocular anomalies", "hydranencephaly (disease)", "congenital disorder of glycosylation with defective fucosylation", "myopia X-linked", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "syndromic myopia", "myopia 26, X-linked, female-limited", "atypical glycine encephalopathy", "manic bipolar affective disorder"]
---

# Prochlorperazine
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

## Prochlorperazine: From Schizophrenia to retinal dystrophy with or without extraocular anomalies (Top TxGNN Prediction, No Supporting Evidence)
{: .text-alpha }

## One-Sentence Summary

Prochlorperazine is a phenothiazine dopamine D2 antagonist, originally used for schizophrenia (and widely marketed in India as 5 mg tablets).
The TxGNN model's top-ranked prediction is **retinal dystrophy with or without extraocular anomalies**, but there are **0 clinical trials** and **0 publications** supporting it.
The only prediction with any literature is **manic bipolar affective disorder** (7 publications, mostly old case reports and general reviews, no trials), which is the more biologically plausible direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Schizophrenia (the India licence records contain no indication text) |
| Predicted New Indication | Retinal dystrophy with or without extraocular anomalies |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

For comparison, the only prediction with literature is manic bipolar affective disorder (score 0.9998, Evidence Level L4, flagged as a research question rather than a go decision).

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of prochlorperazine as: Dopamine D2 receptor antagonist ([ChEMBL CHEMBL728 (prochlorperazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL728), CC BY-SA 3.0; accessed 2026-11-19.) Prochlorperazine is known as a phenothiazine D2 dopamine receptor antagonist, and its efficacy in schizophrenia and in nausea, vomiting and agitation is established.

**Retinal dystrophy with or without extraocular anomalies (top-ranked prediction):** No mechanistic link has been identified. Inherited retinal degeneration is a genetic condition, and a D2 antagonist has no plausible disease-modifying pathway. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The same holds for the other top-ranked predictions: hydranencephaly, congenital disorder of glycosylation with defective fucosylation, X-linked myopia, Charcot-Marie-Tooth disease type 1G, perisylvian polymicrogyria, syndromic myopia, female-limited X-linked myopia 26, and atypical glycine encephalopathy. All have no trials, no literature and no plausible mechanism.

**Manic bipolar affective disorder:** This is biologically plausible. D2 antagonism underlies the antipsychotic efficacy seen in acute mania, and prochlorperazine is already used for psychosis and agitation. However, newer antipsychotics are the standard of care, so the incremental value of prochlorperazine is unclear.

## Clinical Trial Evidence

Currently no related clinical trials registered, for the top-ranked prediction or for manic bipolar affective disorder.

## Literature Evidence

No literature is available for the top-ranked prediction (retinal dystrophy). The publications below were retrieved for the manic bipolar affective disorder prediction. All are low-tier evidence.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [19461391](https://pubmed.ncbi.nlm.nih.gov/19461391/) | 2009 | Review | J Psychiatr Pract | Use and safety of antipsychotic drugs during pregnancy |
| [26819726](https://pubmed.ncbi.nlm.nih.gov/26819726/) | 2015 | Pharmacovigilance cohort | J Pharm Health Care Sci | Hyperglycaemic adverse events after antipsychotic use in FAERS reports |
| [13617778](https://pubmed.ncbi.nlm.nih.gov/13617778/) | 1959 | Case report | Ann Med Psychol | Confusional dream-like attack caused by prochlorperazine in a mild manic-depressive patient |
| [14233737](https://pubmed.ncbi.nlm.nih.gov/14233737/) | 1964 | Survey/case series | Am J Psychiatry | Electroshock therapy combined with phenothiazines and reserpine |
| [14222730](https://pubmed.ncbi.nlm.nih.gov/14222730/) | 1964 | Case series | L'Encephale | Psychodysleptic manifestations during treatment with psycholeptics |
| [14242542](https://pubmed.ncbi.nlm.nih.gov/14242542/) | 1965 | Review | Obstet Gynecol | Approach to severe puerperal psychological disorders |
| [14062306](https://pubmed.ncbi.nlm.nih.gov/14062306/) | 1963 | Review | Tunisie Med | Emergency management of agitation in general practice |

## India Market Information

The recorded products are oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved-indication text.

<!-- review:begin in-lic-20261201p-prochlorperazine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient licences, all oral tablets and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-prochlorperazine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 322 | Acuvert Tablet | Strip of 9 tablets | Valid |
| 28858 | Bemetil 5mg Tablet | Strip of 10 tablets | Valid |
| 67863 | DavaIndia Prochlorperazine 5mg Tablet | Strip of 10 tablets | Valid |
| 96806 | Geometil 5mg Tablet | Strip of 10 tablets | Valid |
| 134988 | Maxtil 5mg Tablet | Strip of 10 tablets | Valid |
| 138548 | Maxin 5mg Tablet | Strip of 10 tablets | Valid |
| 152709 | Nurotil 5mg Tablet | Strip of 10 tablets | Valid |
| 152846 | Navtil 5mg Tablet | Strip of 10 tablets | Valid |
| 176671 | Prochlor 5mg Tablet | Strip of 10 tablets | Valid |
| 177681 | Pharmazin 5mg Tablet | Strip of 10 tablets | Valid |
| 177865 | Prochlor 5mg Tablet MD | Strip of 10 tablet md | Valid |
| 182488 | Prolep 5mg Tablet | Strip of 10 tablets | Valid |
| 182685 | Prozine 5mg Tablet | Strip of 10 tablets | Valid |
| 185183 | Resvom-MD Tablet | Strip of 10 tablet md | Valid |
| 199519 | Stemetil MD Tablet | Strip of 15 tablet md | Valid |
| 201985 | Staz 5mg Tablet MD | Strip of 10 tablet md | Valid |
| 219337 | Tremiz 5mg Tablet MD | Strip of 10 tablet md | Valid |
| 233491 | Vometil 5mg Tablet MD | Strip of 10 tablet md | Valid |
| 235635 | Vertiscan 5mg Tablet MD | Strip of 10 tablet md | Valid |
| 241810 | Westel 5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-prochlorperazine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Prochlorperazine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 12 |
| Pack and dosage form | strip of 10 tablet md | 6 |
| Pack and dosage form | strip of 15 tablet md | 1 |
| Pack and dosage form | strip of 9 tablets | 1 |
| Strength (first ingredient only, as recorded) | Prochlorperazine (5mg) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-prochlorperazine-1 -->

## Safety Considerations

Package insert warnings and contraindications were not available. The following come from the model's knowledge graph and from interaction databases, not from label text.

- **Disease contraindications (knowledge graph):** cardiovascular (hypertension, orthostatic hypotension, long QT syndrome, torsades de pointes, coronary artery disease, myocardial infarction); neurological (epilepsy, basal ganglia disease, multiple system atrophy, focal dystonia, blepharospasm); haematological (neutropenia, agranulocytosis, thrombocytopenia); metabolic and organ (hyperglycaemia, obesity, kidney disease, liver disease, gallbladder disease, gastric ulcer); others (benign prostatic hyperplasia, substance abuse/dependence, female breast carcinoma).
- **Drug interactions:** 368 interactions were recorded. Major ones include **bupropion** and **potassium citrate**. Moderate ones include antidiabetic agents (metformin, pioglitazone, acarbose, alogliptin, canagliflozin, chlorpropamide, albiglutide), anticholinergics (atropine, hyoscyamine, glycopyrronium), morphine, epinephrine, clarithromycin, famotidine, loperamide, lorcaserin, and laxatives (bisacodyl, picosulfuric acid).
- Pharmacovigilance data (PMID 26819726) associate antipsychotics with hyperglycaemic events.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked predictions, including retinal dystrophy, have only a model score behind them, with no trials, no literature and no plausible mechanism. Manic bipolar affective disorder is plausible but supported only by old, low-quality reports, and better-established antipsychotics already exist. It could be kept as a research question, not a development candidate.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulator, a blocking gap for safety screening
- Detailed mechanism of action data from DrugBank
- For manic bipolar disorder: a systematic review or controlled data comparing prochlorperazine with current standard antipsychotics
- A cardiovascular, QT and metabolic safety review given the knowledge-graph contraindications
- No further work on the rare genetic disease predictions unless new biological evidence emerges

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL728 (prochlorperazine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL728) |
| 2026-12-01 | "There are 20 valid single-ingredient licences, all oral tablets and none cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

