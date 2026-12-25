---
layout: default
title: Fluvoxamine
parent: Model Prediction Only (L5)
nav_order: 376
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Fluvoxamine"
predicted_indications: ["schizotypal personality disorder", "paranoid personality disorder", "schizoid personality disorder", "histrionic personality disorder (disease)", "anxiety disorder", "agoraphobia", "benign paroxysmal torticollis of infancy", "dependent personality disorder", "narcissistic personality disorder"]
description: "Fluvoxamine: predicted new indication Schizotypal personality disorder (evidence level L5). In India: at least 20 listed products"
---

# Fluvoxamine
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

## Fluvoxamine: Schizotypal personality disorder
{: .text-alpha }

## One-Sentence Summary

Fluvoxamine is a selective serotonin reuptake inhibitor (SSRI) that is marketed in India in single-ingredient tablet products.
The TxGNN model predicts it may be useful for **Schizotypal Personality Disorder**, but **no clinical trials** and only **5 indirect publications** (case reports, an open-label augmentation study and comorbidity observations) are available, so this is a computational hypothesis rather than an evidence-backed direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Schizotypal personality disorder |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for fluvoxamine: "The mechanism of action of fluvoxamine maleate in obsessive compulsive disorder is presumed to be linked to its specific serotonin reuptake inhibition in brain neurons. Fluvoxamine has been shown to be a potent inhibitor of the serotonin reuptake transporter in preclinical studies, both in vitro and in vivo." ([DailyMed: fluvoxamine maleate prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9972efbb-46cd-45b7-b71c-35032311b70c), label version 2026-10-26; accessed 2026-11-19.) Fluvoxamine is known as a potent SSRI that blocks the serotonin transporter (SERT). The link to schizotypal personality disorder is indirect. Schizotypal traits often co-occur with obsessive-compulsive symptoms, which respond to serotonergic drugs, so a serotonin-based effect on obsessive and anxious features is plausible.

The literature found does not test fluvoxamine as a treatment for schizotypal personality disorder. In one report, patients with a comorbid schizotypal personality disorder were more likely to respond when an antipsychotic was added to fluvoxamine. This suggests that fluvoxamine alone may not be enough for these patients. The very high TxGNN score is shared with several other personality-disorder predictions, so it more likely reflects similarity between diseases in the model than disease-specific evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11063782](https://pubmed.ncbi.nlm.nih.gov/11063782/) | 2000 | Open-label trial | Psychiatry Res | 12-week olanzapine augmentation in fluvoxamine-refractory OCD (n=23); examined whether comorbid schizotypal personality disorder was linked to response |
| [1970224](https://pubmed.ncbi.nlm.nih.gov/1970224/) | 1990 | Case series | Am J Psychiatry | 9 of 17 fluvoxamine-refractory OCD patients responded to added neuroleptic; schizotypal personality disorder or tic disorders were associated with response |
| [14999178](https://pubmed.ncbi.nlm.nih.gov/14999178/) | 2004 | Case report | CNS Spectr | Compulsive hoarding with ADHD and schizotypal personality disorder; fluvoxamine, amphetamine salts, risperidone and behavioural therapy together improved hoarding and motivation |
| [16146185](https://pubmed.ncbi.nlm.nih.gov/16146185/) | 2005 | Case report | Seishin Shinkeigaku Zasshi | OCD with neuroleptic-induced deficit syndrome in a man with schizotypal-type personality; improved after stopping neuroleptics and starting fluvoxamine |
| [8473723](https://pubmed.ncbi.nlm.nih.gov/8473723/) | 1993 | Case report | Int Clin Psychopharmacol | Seizures after combined levomepromazine and fluvoxamine; safety signal for combination with phenothiazines |

---

## India Market Information

Fluvoxamine is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved-indication text is not recorded in the local data.

<!-- review:begin in-lic-20261201p-fluvoxamine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Fluvoxamine is marketed in India, with 20 valid single-ingredient licences." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-fluvoxamine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 84182 | Fluvoxin 50 Tablet | Strip of 10 tablets | Valid |
| 84290 | Fluvoxin CR 100 Tablet | Strip of 10 tablet er | Valid |
| 84452 | Fluvoxin CR 50 Tablet | Strip of 10 tablet er | Valid |
| 84492 | Frext 50 Tablet | Strip of 10 tablets | Valid |
| 85075 | Flumin 100mg Tablet | Strip of 10 tablets | Valid |
| 85803 | Fluvoxine 200mg Tablet CR | Strip of 10 tablet cr | Valid |
| 86508 | Fluvo OD 150mg Tablet | Strip of 10 tablets | Valid |
| 87125 | Fluvaris 100 Tablet | Strip of 10 tablets | Valid |
| 87343 | Fluoxa 100mg Tablet | Strip of 10 tablets | Valid |
| 87449 | Fluvox 100mg Tablet | Strip of 10 tablets | Valid |
| 88678 | Fluvomin 100mg Tablet CR | Strip of 10 tablet cr | Valid |
| 89119 | Fxn 200mg Tablet | Strip of 10 tablets | Valid |
| 169193 | Oloxyfrin 100mg Tablet | Strip of 10 tablets | Valid |
| 201416 | Sorest 50mg Tablet | Strip of 10 tablets | Valid |
| 205030 | Serovoxin-ER 150 Tablet | Strip of 10 tablet er | Valid |
| 206743 | Serovoxin 50 Tablet | Strip of 10 tablets | Valid |
| 233761 | Voxidep 50 Tablet | Strip of 10 tablets | Valid |
| 233810 | Voxamin 100 Tablet | Strip of 10 tablets | Valid |
| 234246 | Voxinix 100 Tablet | Strip of 10 tablets | Valid |
| 236866 | Voxaking 100mg Tablet ER | Strip of 10 tablet er | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-fluvoxamine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Fluvoxamine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 14 |
| Pack and dosage form | strip of 10 tablet er | 4 |
| Pack and dosage form | strip of 10 tablet cr | 2 |
| Strength (first ingredient only, as recorded) | Fluvoxamine (100mg) | 10 |
| Strength (first ingredient only, as recorded) | Fluvoxamine (50mg) | 6 |
| Strength (first ingredient only, as recorded) | Fluvoxamine (150mg) | 2 |
| Strength (first ingredient only, as recorded) | Fluvoxamine (200mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-fluvoxamine-1 -->

## Safety Considerations

- **Conditions of concern** (not taken from package-insert text): epilepsy, bipolar disorder and other major affective disorders, liver disease, gallbladder disease, blood coagulation disorders, neuroleptic malignant syndrome, inappropriate ADH secretion (SIADH), and serotonin syndrome.
- **Drug Interactions**: 283 interactions are recorded. Major-level ones include alosetron, diethylpropion, dolasetron and bupropion. Moderate-level ones include rabeprazole, clarithromycin, aspirin, morphine, pioglitazone, aprepitant and several corticosteroids (hydrocortisone, dexamethasone, budesonide).
- **Combination with antipsychotics**: one published case describes seizures when fluvoxamine was combined with the phenothiazine levomepromazine. This matters because antipsychotic augmentation is the context of the schizotypal-related literature.

Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone. There are no registered trials and no study testing fluvoxamine in schizotypal personality disorder. The available papers are case reports and comorbidity observations in OCD, so the evidence level is L5.

**To proceed, the following is needed:**
- Controlled studies, or at least systematic case data, of fluvoxamine in people diagnosed with schizotypal personality disorder
- Detailed mechanism-of-action data and a rationale specific to this disorder
- Package-insert warnings and contraindications for the marketed Indian products
- A safety plan for combinations with antipsychotics (seizure risk) and for the major drug interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data for fluvoxamine are not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: fluvoxamine maleate prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9972efbb-46cd-45b7-b71c-35032311b70c) |
| 2026-12-01 | "Fluvoxamine is marketed in India, with 20 valid single-ingredient licences." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

