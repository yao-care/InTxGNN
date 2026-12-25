---
layout: default
title: Itopride
parent: Model Prediction Only (L5)
nav_order: 456
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Itopride"
predicted_indications: ["small bowel Crohn disease", "venous insufficiency (disease)", "achlorhydria", "hiatus hernia (disease)"]
description: "Itopride: predicted new indication Small bowel Crohn disease (evidence level L5). In India: at least 20 listed products"
---

# Itopride
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Itopride: Small bowel Crohn disease
{: .text-alpha }

## One-Sentence Summary

Itopride is a gastrointestinal prokinetic originally used to treat gastritis and related upper-GI motility symptoms.
The TxGNN model predicts it may be effective for **small bowel Crohn disease**, but this is a computational prediction only, with **no clinical trials** and **no publications** currently supporting it.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Small bowel Crohn disease |
| TxGNN Prediction Score | 0.9990 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

Itopride is a dopamine D2 antagonist and acetylcholinesterase inhibitor. Together these actions enhance upper GI motility and gastric emptying. The data compiled for this report did not include a detailed, curated mechanism-of-action record, so this description rests on the mechanistic assessment prepared for the prediction.

The link between the original indication and the predicted one is weak. Gastritis and functional dyspepsia are treated with a motility-enhancing drug, whereas Crohn disease is a chronic inflammatory condition driven by immune pathways. Itopride has no known anti-inflammatory action, so no clear mechanistic bridge exists.

There is also a practical concern. Prokinetics may be unsuitable where strictures or obstruction are present, which is a recognised complication of small bowel Crohn disease.

Other predictions in the top 10 were also reviewed. A few are more plausible given itopride's prokinetic action, though still unproven:
- The one retrieved paper studies a different drug (mosapride) in rats.
- **Pylorospasm, hiatus hernia, achlorhydria**: plausible symptom-level rationales, but no evidence (L5).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

No literature is available for small bowel Crohn disease. The only publications retrieved relate to lower-ranked predictions and provide indirect evidence only:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [16821670](https://pubmed.ncbi.nlm.nih.gov/16821670/) | 2005 | Clinical study (design not confirmed) | Journal of the Indian Medical Association | ENGIP-II: itopride in non-ulcer dyspepsia; significant reductions in upper abdominal pain, heartburn frequency and related symptoms (relevant to esophageal ulcer prediction, indirect) |
| [21180236](https://pubmed.ncbi.nlm.nih.gov/21180236/) | 2010 | Review | Romanian Journal of Internal Medicine | Pragmatic approach to functional dyspepsia (relevant to esophageal ulcer prediction, indirect) |
| [21521930](https://pubmed.ncbi.nlm.nih.gov/21521930/) | 2011 | Preclinical (animal; different drug) | Journal of Pharmacological Sciences | Mosapride, a 5-HT4 agonist, on gastric distension-induced visceromotor response in rats (relevant to gastric dilatation prediction, class-level only) |

<!-- review:begin in-lt-20261225-itopride-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Itopride is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT04697641](https://clinicaltrials.gov/study/NCT04697641) | Helicobacter Pylori Eradication in Functional Dyspepsia | N/A | Completed | 202 | Department of Gastroenterology & Hepatology, Sir Ganga Ram Hospital | 2017-09-01 – 2019-05-31 |
| [NCT07731542](https://clinicaltrials.gov/study/NCT07731542) | Vonoprazan Alone vs With Itopride for Functional Dyspepsia: The VIVA Trial | N/A | Recruiting | 192 | Asian Institute of Gastroenterology/AIG Hospitals | 2026-01-10 – 2027-02-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-itopride-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for these products.

<!-- review:begin in-lic-20261124c-itopride-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Itopride has 20 valid single-ingredient registrations in India." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-itopride-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 60573 | Discom 50mg Tablet | Strip of 10 tablets | Valid |
| 94181 | Ganaton Tablet | Strip of 10 tablets | Valid |
| 95350 | Git 50mg Tablet | Strip of 10 tablets | Valid |
| 96099 | Gitune 50mg Tablet | Strip of 10 tablets | Valid |
| 100960 | Gitune Mps 50mg/125mg Tablet | Strip of 10 tablets | Valid |
| 108369 | Itokine 50mg Tablet | Strip of 10 tablets | Valid |
| 108382 | Itonol 50mg Tablet | Strip of 10 tablets | Valid |
| 108640 | Itoz 50mg Tablet | Strip of 10 tablets | Valid |
| 108727 | Itcan 150mg Capsule SR | Strip of 10 capsule sr | Valid |
| 109190 | Itoguard 50mg Tablet | Strip of 10 tablets | Valid |
| 109423 | Itopee 50 Tablet | Strip of 10 tablets | Valid |
| 109759 | Itonorm 50mg Tablet | Strip of 10 tablets | Valid |
| 110245 | Itza OD 150mg Tablet | Strip of 10 tablets | Valid |
| 136925 | Motiza 50mg Tablet | Strip of 10 tablets | Valid |
| 139839 | Mtone 50mg Tablet | Strip of 10 tablets | Valid |
| 141563 | Motiza 150mg Tablet SR | Strip of 10 tablet sr | Valid |
| 144832 | Megpride 50mg Tablet | Strip of 10 tablets | Valid |
| 179179 | Prid 50mg Tablet | Strip of 10 tablets | Valid |
| 185618 | RE Tride 50mg Tablet | Strip of 10 tablets | Valid |
| 235011 | Volvito 50 Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-itopride-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Itopride the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | strip of 10 capsule sr | 1 |
| Pack and dosage form | strip of 10 tablet sr | 1 |
| Strength (first ingredient only, as recorded) | Itopride (50mg) | 17 |
| Strength (first ingredient only, as recorded) | Itopride (150mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-itopride-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

No drug-interaction records were found in the data compiled for this report, and no knowledge-graph contraindications were identified.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The Crohn disease prediction has no clinical or literature support and no plausible mechanistic link, and the high score appears to be a computational artifact. Itopride is widely marketed in India for its existing prokinetic use, but that offers no support for this new indication.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory source (a blocking gap for safety screening)
- Detailed mechanism-of-action data from DrugBank
- Any preclinical or clinical evidence linking itopride to intestinal inflammation (none currently exists)

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

