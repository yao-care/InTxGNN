---
layout: default
title: Mexiletine
parent: Model Prediction Only (L5)
nav_order: 546
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Mexiletine"
predicted_indications: ["hypertrichosis (disease)", "nephrogenic syndrome of inappropriate antidiuresis", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "migraine disorder", "isolated genetic hair shaft abnormality", "pulmonary hypertension", "migraine with brainstem aura", "headache disorder"]
description: "Mexiletine: predicted new indication Hypertrichosis (disease) (evidence level L5). In India: 6 listed products (6 not discontinued)"
---

# Mexiletine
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

## Mexiletine: Hypertrichosis (disease)
{: .text-alpha }

## One-Sentence Summary

Mexiletine is a class IB sodium channel blocker (antiarrhythmic) marketed in India. The approved indication text is not available in the data compiled for this report.
The TxGNN model's top-ranked prediction is **hypertrichosis**, which has no clinical or literature support. Among the top 10 predictions, **headache disorder** and **migraine disorder** have the most supporting evidence, consisting of small, uncontrolled studies and case series (no registered clinical trials).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 for hypertrichosis; L3 for headache disorder and migraine disorder |
| India Market Status | Listed in a compiled Indian medicine price dataset (6 of 6) – CDSCO approval status is not included in this data |
| Number of Listed Products | 6 (valid: 6) |
| Recommended Decision | Hold (hypertrichosis); headache disorder may proceed as a research question only |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mexiletine: "Mexiletine hydrochloride is a local anesthetic, antiarrhythmic agent, structurally similar to lidocaine, but orally active. In animal studies, mexiletine has been shown to be effective in the suppression of induced ventricular arrhythmias, including those induced by glycoside toxicity and coronary artery ligation." ([DailyMed: mexiletine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c09f68fa-759e-4772-9f6b-11005d8f83d5), label version 2026-03-31; accessed 2026-11-19.) Mexiletine is known as a class IB antiarrhythmic that blocks voltage-gated sodium channels, which is the basis for the mechanistic reasoning below.

**Hypertrichosis (top prediction):** No clinical trials or literature were found, and no plausible mechanistic link from sodium channel blockade to hypertrichosis is evident. The high score is a model output only and should be treated with caution. The same applies to the other top-ranked predictions with no evidence (nephrogenic syndrome of inappropriate antidiuresis, Ambras-type hypertrichosis, Dandy-Walker-related syndromes, hair shaft abnormality, and migraine with brainstem aura).

**Headache disorders (best supported):** Sodium channel blockade may dampen abnormal neuronal firing and trigeminal-autonomic pathway activity. This is plausible for refractory headaches, and similar drugs (lidocaine, mexiletine) are already used for neuropathic pain and myotonia. The supporting data are limited to small, mostly uncontrolled studies.

**Pulmonary hypertension:** The only relevant item is a 2026 preclinical study on lidocaine, a related drug, acting on the TMEM16A chloride channel. This is indirect, class-analog support and does not involve mexiletine.

## Clinical Trial Evidence

Currently no related clinical trials registered for any of the top 10 predicted indications.

## Literature Evidence

Evidence below is for headache-related and pulmonary hypertension predictions; the other predictions have no literature.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [33361408](https://pubmed.ncbi.nlm.nih.gov/33361408/) | 2021 | Prospective open-label study with single-arm meta-analysis | J Neurol Neurosurg Psychiatry | Medical treatment of SUNCT and SUNA, related headache disorders where treatment evidence is scarce |
| [20425204](https://pubmed.ncbi.nlm.nih.gov/20425204/) | 2010 | Clinical report / case series | Curr Pain Headache Rep | IV lidocaine and mexiletine (class IB sodium channel blockers) in trigeminal autonomic cephalalgias |
| [18793209](https://pubmed.ncbi.nlm.nih.gov/18793209/) | 2008 | Case series (9 patients) | Headache | Mexiletine used in refractory chronic daily headache |
| [6938859](https://pubmed.ncbi.nlm.nih.gov/6938859/) | 1981 | Early clinical report | N Z Med J | Mexiletine in vascular headaches |
| [40197813](https://pubmed.ncbi.nlm.nih.gov/40197813/) | 2025 | Review (Cochrane) | Cochrane Database Syst Rev | Drug treatment for myotonia; not headache-specific |
| [41518899](https://pubmed.ncbi.nlm.nih.gov/41518899/) | 2026 | Preclinical | J Pharmacol Exp Ther | Lidocaine as a TMEM16A chloride channel blocker for pulmonary arterial hypertension (indirect, does not involve mexiletine) |
| [1724233](https://pubmed.ncbi.nlm.nih.gov/1724233/) | 1991 | Clinical study | Int J Cardiol | Disopyramide and mexiletine in ventricular arrhythmias; not relevant to pulmonary hypertension |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 114117 | Jollimex 150 Capsule | Strip of 10 capsules | Valid |
| 114260 | Jollimex 50 Capsule | Strip of 10 capsules | Valid |
| 133843 | Mexohar 150mg Capsule | Strip of 30 capsules | Valid |
| 134396 | Mexohar 50mg Capsule | Strip of 30 capsules | Valid |
| 241508 | Welhart 150mg Capsule | Strip of 10 capsules | Valid |
| 241652 | Welhart 50mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All registrations are single-ingredient oral capsules.

<!-- review:begin in-lic-20261124b-mexiletine-1 -->

> **Review correction (2026-11-24)**: Originally stated: "A sixth registration (241652, Welhart 50mg Capsule, strip of 10 capsules) is also valid. All six registrations are single-ingredient oral capsules." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-mexiletine-1 -->

<!-- review:begin in-lf-20261225-mexiletine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mexiletine the data hold 6 product entries; entries not marked as discontinued: 6; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 4 |
| Pack and dosage form | strip of 30 capsules | 2 |
| Strength (first ingredient only, as recorded) | Mexiletine (150mg) | 3 |
| Strength (first ingredient only, as recorded) | Mexiletine (50mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 6 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mexiletine-1 -->

## Safety Considerations

- **Contraindications (from a knowledge graph of drug-disease relationships, not label text):** epilepsy, liver disease, gallbladder disease, hypotensive disorder, myocardial infarction, coronary thrombosis, hemoglobinopathy, atrioventricular block, sick sinus syndrome, familial sick sinus syndrome.
- **Drug Interactions:** 106 interactions are recorded. Notable examples include **Bupropion (Major)**, and Moderate interactions with alosetron, morphine, lorcaserin, potassium citrate, eliglustat, obeticholic acid, rolapitant, and several bowel-preparation agents (picosulfuric acid, sodium sulfate, polyethylene glycol with electrolytes).
- **Other considerations:** As a class IB antiarrhythmic, proarrhythmic risk needs evaluation before any new use. Package insert warnings are not available in the data compiled for this report; please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold** (for the top-ranked prediction, hypertrichosis, and all other predictions without evidence). Headache disorder and migraine disorder may be pursued as **research questions** only.

**Rationale:**
The top predictions rest on model scores alone, with no trials, literature, or plausible mechanism. Headache-related indications have limited L3 evidence (case series and an open-label study) with no RCTs, which is not enough for a Go decision. Safety data gaps (missing package insert warnings) also block safety screening.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India registrations, including approved indications
- Mechanism of action data
- For headache indications: a controlled study design (RCT) or a more systematic evidence review, focused on trigeminal autonomic cephalalgias and refractory chronic daily headache
- Cardiac safety assessment (proarrhythmic risk, conduction disorders) and a plan for managing the 106 known drug interactions, especially with bupropion
- Route and dosage compatibility assessment for the new indications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: mexiletine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c09f68fa-759e-4772-9f6b-11005d8f83d5) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 6 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

