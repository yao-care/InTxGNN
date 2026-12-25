---
layout: default
title: Ambrisentan
parent: Model Prediction Only (L5)
nav_order: 45
evidence_level: L5
indication_count: 5
monitor_inn: "Ambrisentan"
predicted_indications: ["pulmonary arteriovenous malformation (disease)", "malformation syndrome with odontal and/or periodontal component", "hypotrichosis simplex of the scalp", "hypertrichosis (disease)", "syndrome with a Dandy-Walker malformation as major feature"]
last_modified_at: 2026-11-24
description: "Ambrisentan: predicted new indication pulmonary arteriovenous malformation (disease) (evidence level L5). In India: 10 listed products (10 not discontinued)"
---

# Ambrisentan
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **5** 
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

## Ambrisentan: Endothelin receptor antagonist → pulmonary arteriovenous malformation (disease)
{: .text-alpha }

## One-Sentence Summary

Ambrisentan is an endothelin receptor antagonist, a drug class that relaxes and widens blood vessels.
The TxGNN model predicts it may be effective for **pulmonary arteriovenous malformation (disease)**,
but the support is thin: **0 clinical trials** and **1 publication**, a case report that does not directly study treatment of this disease.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | pulmonary arteriovenous malformation (disease) |
| TxGNN Prediction Score | 0.9941 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (10 of 10) – CDSCO approval status is not included in this data |
| Number of Listed Products | 10 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ambrisentan: "Endothelin-1 (ET-1) is a potent autocrine and paracrine peptide. Two receptor subtypes, ET A and ET B, mediate the effects of ET-1 in the vascular smooth muscle and endothelium. […] Ambrisentan is a high-affinity (K i =0.011 nM) ET A receptor antagonist with a high selectivity for the ET A versus ET B receptor (>4000-fold)." ([DailyMed: Letairis (ambrisentan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=725d4e73-6c83-477a-adc6-0ae4a133a844), label version 2026-06-22; accessed 2026-11-19.) Ambrisentan is generally understood to block the endothelin A receptor, which reduces constriction of blood vessels.

The only linked publication describes pulmonary arterial hypertension in a patient with hereditary hemorrhagic telangiectasia (HHT), a vascular malformation disorder. It is a single case-level report of two conditions occurring together. It does not show that ambrisentan treats pulmonary arteriovenous malformations. Endothelin receptor antagonism is not an established way to close or prevent such malformations.

The high TxGNN score likely reflects the model's proximity to pulmonary vascular disease rather than a demonstrated therapeutic effect. There is also a theoretical concern: dilating the pulmonary vessels could change shunt physiology in patients with these malformations.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33969094](https://pubmed.ncbi.nlm.nih.gov/33969094/) | 2021 | Case report | World Journal of Clinical Cases | Pulmonary arterial hypertension in a patient with hereditary hemorrhagic telangiectasia, with genetic analysis of family members; raises awareness of this combination of conditions |

<!-- review:begin in-lt-20261225-ambrisentan-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ambrisentan is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT06256432](https://clinicaltrials.gov/study/NCT06256432) | Endothelin Receptor Antagonism With Ambrisentan to Treat Hepatorenal Syndrome | Phase 2 | Terminated | 24 | Aster CMI Hospital · Sir HN Reliance Hospital Foundation · All India Institute of Medical Sciences and 3 more | 2024-04-17 – 2026-08-27 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ambrisentan-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 611 | Ambrican 5 Tablet | Strip of 10 tablets | Valid |
| 72527 | Endobloc T Combipack | Packet of 20 tablets | Valid |
| 72576 | Endobloc 5 Tablet | Strip of 10 tablets | Valid |
| 72906 | Endobloc 10 Tablet | Strip of 10 tablets | Valid |
| 109448 | Ibitan 5mg Tablet | Strip of 10 tablets | Valid |
| 173868 | Pulmonext Kit | Strip of 20 tablets | Valid |
| 173968 | Pulmonext 5 Tablet | Strip of 10 tablets | Valid |
| 174524 | Pulmonext 10 Tablet | Strip of 10 tablets | Valid |
| 247591 | Zambri 5mg Tablet | Strip of 10 tablets | Valid |
| 249050 | Zambri 10mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-ambrisentan-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ambrisentan the data hold 10 product entries; entries not marked as discontinued: 10; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | packet of 20 tablets | 1 |
| Pack and dosage form | strip of 20 tablets | 1 |
| Strength (first ingredient only, as recorded) | Ambrisentan (5mg) | 7 |
| Strength (first ingredient only, as recorded) | Ambrisentan (10mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 10 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ambrisentan-1 -->

## Safety Considerations

- **Disease-related cautions**: The data compiled for this report flag congestive heart failure, anemia, macrocytic anemia and pulmonary veno-occlusive disease as conditions of concern with this drug. These come from relationship data, not from label text.
- **Embryo-fetal toxicity**: Ambrisentan is teratogenic and carries a boxed warning for embryo-fetal toxicity.
- **Drug Interactions**: 112 interactions were recorded. Moderate-level ones include canagliflozin, dapagliflozin, empagliflozin, ertugliflozin, eliglustat and naltrexone. Minor-level ones include clarithromycin, miconazole and omeprazole.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial studies ambrisentan in pulmonary arteriovenous malformation, and the only publication is a case report of a coexisting condition. There is no established mechanism, so the prediction is best treated as a model signal that needs verification.

**To proceed, the following is needed:**
- Mechanistic evidence on whether endothelin A receptor blockade affects pulmonary arteriovenous malformations
- Studies or case series that directly assess ambrisentan in patients with these malformations, including effects on shunt physiology
- Package insert warnings and contraindications from the Indian licences
- Detailed mechanism of action data

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not currently available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Letairis (ambrisentan) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=725d4e73-6c83-477a-adc6-0ae4a133a844) |
| 2026-12-25 | Registration facts for India (counted over 10 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

