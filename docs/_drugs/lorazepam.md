---
layout: default
title: Lorazepam
parent: Model Prediction Only (L5)
nav_order: 500
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Lorazepam"
predicted_indications: ["trigeminal nerve neoplasm"]
description: "Lorazepam: predicted new indication Trigeminal nerve neoplasm (evidence level L5). In India: at least 20 listed products"
---

# Lorazepam
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Lorazepam: Trigeminal nerve neoplasm
{: .text-alpha }

## One-Sentence Summary

Lorazepam is a benzodiazepine originally used for anxiety disorders and seizure conditions such as status epilepticus, absence epilepsy and Lennox-Gastaut syndrome.
The TxGNN model's top-ranked prediction is **trigeminal nerve neoplasm**, but **no clinical trials and no publications** support it, so it rests on computational prediction alone.
The better-supported directions among the top 10 predictions are **insomnia** (16 publications, including small lorazepam studies from 1988 and 1999) and **micturition-induced seizures** (19 indirect publications on benzodiazepines in seizures).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Trigeminal nerve neoplasm |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for lorazepam: "Lorazepam exerts its effect for the treatment of anxiety disorders through binding to the benzodiazepine site of the gamma-aminobutyric acid-A (GABA A ) receptors in the brain and enhances GABA-mediated synaptic inhibition." ([DailyMed: Loreev Xr (lorazepam) prescribing information, Almatica Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=227734c1-bf01-9607-73ea-5a1f38a89bd9), label version 2025-10-08; accessed 2026-11-19.) Lorazepam is a benzodiazepine, and this class acts as a positive allosteric modulator of GABA-A receptors, enhancing inhibitory neurotransmission. This explains its established use in anxiety and seizures.

For **trigeminal nerve neoplasm**, no plausible mechanistic link to a disease-modifying effect has been established. Lorazepam could at most serve as supportive care (for example anxiety or seizure control), which is not a treatment of the tumour itself. The very high score (0.9987) should be read as a model output, not as evidence of efficacy.

Other top-10 predictions are more coherent with the drug's pharmacology:

- **Insomnia:** The sedative-hypnotic effect of GABA-A enhancement is a plausible mechanism, and benzodiazepines are used for insomnia in practice. Dependence, tolerance and next-day sedation limit long-term use, and guidelines generally favour short-term use only.
- **Reflex seizure types** (reading, thinking, eating, startle, micturition-induced, orgasm-induced and audiogenic seizures): These are plausible given lorazepam's existing anticonvulsant use, but disease-specific evidence is almost entirely absent.
- **Acute encephalopathy with biphasic seizures and late reduced diffusion:** Lorazepam might control the seizures symptomatically, but there is no evidence it alters the underlying encephalopathy.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for trigeminal nerve neoplasm, or for any of the other nine top-ranked predicted indications.

---

## Literature Evidence

**Trigeminal nerve neoplasm (rank 1):** Currently no related literature available.

For reference, the best-supported alternative predictions are shown below. Many of the retrieved papers are indirect.

**Insomnia (rank 2, evidence level L3)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10220122](https://pubmed.ncbi.nlm.nih.gov/10220122/) | 1999 | Clinical study | Int Clin Psychopharmacol | Compared lorazepam 0.5 mg three times daily with 1.5 mg at bedtime in primary chronic insomnia |
| [3280615](https://pubmed.ncbi.nlm.nih.gov/3280615/) | 1988 | Double-blind crossover (8 patients) | J Clin Pharmacol | Lorazepam 2 mg performed better than flurazepam 30 mg on most sleep parameters over 3 weeks |
| [30625122](https://pubmed.ncbi.nlm.nih.gov/30625122/) | 2018 | Review | Med Lett Drugs Ther | Overview of drugs for chronic insomnia |
| [36692463](https://pubmed.ncbi.nlm.nih.gov/36692463/) | 2023 | Meta-analysis | Acta Pharm | Tranquilizer use, doses and adverse effects in elderly patients with chronic diseases |

**Micturition-induced seizures (rank 7, evidence level L3, indirect)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22335736](https://pubmed.ncbi.nlm.nih.gov/22335736/) | 2012 | RCT | N Engl J Med | Intramuscular vs intravenous benzodiazepine therapy in prehospital status epilepticus (indirect) |
| [35194860](https://pubmed.ncbi.nlm.nih.gov/35194860/) | 2022 | Meta-analysis | Addiction | Comparative pharmacotherapies for alcohol withdrawal (indirect) |
| [35971024](https://pubmed.ncbi.nlm.nih.gov/35971024/) | 2022 | Review | CNS Drugs | Routes of delivery, pharmacokinetics, efficacy and tolerability of benzodiazepines in seizures |
| [38358613](https://pubmed.ncbi.nlm.nih.gov/38358613/) | 2024 | Review | CNS Drugs | Benzodiazepines as the mainstay for acute treatment of seizure clusters |

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [11593256](https://pubmed.ncbi.nlm.nih.gov/11593256/) | 2001 | Case series (5 cases) | Neurol India | Lorazepam as adjuvant therapy in photosensitive epilepsy |
| [21951369](https://pubmed.ncbi.nlm.nih.gov/21951369/) | 2011 | Review | CNS Neurosci Ther | Acute drug administration in epilepsy |

---

<!-- review:begin in-lt-20261225-lorazepam-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Lorazepam is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00624780](https://clinicaltrials.gov/study/NCT00624780) | Safety and Efficacy Evaluation Of Pregabalin (Lyrica) With Patients With Generalized Anxiety Disorder | Phase 4 | Completed | 615 | Pfizer Investigational Site | 2009-05 – 2012-04 |
| [NCT00735527](https://clinicaltrials.gov/study/NCT00735527) | Nasal Versus Venous Lorazepam for Control of Acute Seizures in Children | Phase 3 | Completed | 140 | All India Institute of Medical Sciences | 2008-05 – 2009-04 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-lorazepam-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available for these licenses.

<!-- review:begin in-lic-20261201p-lorazepam-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-lorazepam-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 5151 | Anxilor 1mg Tablet | Strip of 10 tablets | Valid |
| 11188 | Axitan 2mg Injection | Ampoule of 2 ml Injection | Valid |
| 42314 | Calmese 2mg Tablet | Strip of 10 tablets | Valid |
| 47712 | C-VAN 1mg Tablet | Strip of 10 tablets | Valid |
| 87084 | Flylor 2.5mg Tablet | Strip of 10 tablets | Valid |
| 121617 | Lorax 2mg Tablet | Strip of 10 tablets | Valid |
| 122519 | Lorazam 2mg Tablet | Strip of 10 tablets | Valid |
| 123014 | Lzepam 1mg Tablet | Strip of 10 tablets | Valid |
| 123779 | Loricalm 2mg Tablet | Strip of 10 tablets | Valid |
| 124323 | Lorcin 2mg Tablet | Strip of 10 tablets | Valid |
| 126329 | Lorax 3 Tablet | Strip of 10 tablets | Valid |
| 127299 | Lorzep 1mg Tablet | Strip of 10 tablets | Valid |
| 127576 | Loracalm 2mg Tablet | Strip of 10 tablets | Valid |
| 127632 | Lornate 0.5mg Tablet | Strip of 10 tablets | Valid |
| 128837 | Lpam 2mg Tablet | Strip of 10 tablets | Valid |
| 131301 | Lorapsy 2mg Tablet | Strip of 10 tablets | Valid |
| 131851 | Larosh 2mg Tablet | Strip of 10 tablets | Valid |
| 142946 | Matbenz 2 MD Tablet | Strip of 10 tablet md | Valid |
| 181605 | Pezlor 2mg Tablet | Strip of 10 tablets | Valid |
| 215769 | Trapex 1mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available forms are oral tablets (including a mouth-dissolving form) and one injectable.

---

<!-- review:begin in-lf-20261225-lorazepam-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Lorazepam the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 18 |
| Pack and dosage form | ampoule of 2 ml Injection | 1 |
| Pack and dosage form | strip of 10 tablet md | 1 |
| Strength (first ingredient only, as recorded) | Lorazepam (2mg) | 12 |
| Strength (first ingredient only, as recorded) | Lorazepam (1mg) | 5 |
| Strength (first ingredient only, as recorded) | Lorazepam (2.5mg) | 1 |
| Strength (first ingredient only, as recorded) | Lorazepam (0.5mg) | 1 |
| Strength (first ingredient only, as recorded) | Lorazepam (3mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-lorazepam-1 -->

## Safety Considerations

- **Contraindications suggested by the knowledge graph** (these are graph associations, not label text): liver failure, liver disease, hepatic encephalopathy and hepatic coma; kidney disease; respiratory failure, sleep apnoea syndromes and congenital central hypoventilation syndrome; open-angle and angle-closure glaucoma; porphyria; and substance-related disorders or substance abuse/dependence.
- **Drug Interactions:** 265 interactions were identified. Major ones include **morphine** (including liposomal morphine), consistent with additive central nervous system and respiratory depression. Moderate interactions include bupropion, dronabinol, nabilone, metoclopramide, opium, sibutramine and teduglutide. Antacids such as magnesium oxide, aluminium hydroxide and calcium carbonate are minor.
- **Other safety points from the literature:** Dependence and withdrawal are described in preclinical studies, and propylene glycol toxicity has been reported with intravenous lorazepam infusion. Guidelines caution against benzodiazepines as initial treatment for insomnia, agitation or delirium in older adults.

Package insert warnings and contraindications for the Indian products were not available, so please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, trigeminal nerve neoplasm, has no trials, no literature and no plausible mechanism for treating the tumour, so it is supported only by the model score. Among the other top predictions, insomnia and the reflex seizure types are pharmacologically plausible but remain research questions. Insomnia is also a use already common in practice and limited by dependence risk.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian products (currently a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- Approved indication text for the Indian licenses, to confirm the baseline indications
- For insomnia: a structured review of controlled evidence on short-term lorazepam use, including dependence and next-day sedation risks
- For the seizure predictions: disease-specific case series or registry data, and a judgement on whether they add anything beyond lorazepam's existing seizure indications
- For trigeminal nerve neoplasm: a clinical rationale, if any, before further work, since only supportive-care use appears plausible

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Loreev Xr (lorazepam) prescribing information, Almatica Pharma LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=227734c1-bf01-9607-73ea-5a1f38a89bd9) |
| 2026-12-01 | "There are 20 valid single-ingredient registrations." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

