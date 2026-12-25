---
layout: default
title: Methylergometrine
parent: Model Prediction Only (L5)
nav_order: 539
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-01
description: "Methylergometrine: predicted new indication Hypertrichosis (disease) (evidence level L5). Approved use: Not stated in the licence data compiled for this report"
monitor_inn: "Methylergometrine"
drugbank_id: DB00353
predicted_indications: ["hypertrichosis (disease)", "pulmonary hypertension", "migraine disorder", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "isolated genetic hair shaft abnormality", "kyphoscoliotic heart disease", "migraine with brainstem aura", "nephrogenic syndrome of inappropriate antidiuresis"]
---

# Methylergometrine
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

## Methylergometrine: From Uterotonic Use to hypertrichosis (disease) (Top Prediction)
{: .text-alpha }

## One-Sentence Summary

Methylergometrine is an ergot-derived drug marketed in India as tablets and injections, with no approved-indication text recorded in the licence data compiled for this report. The TxGNN model's top prediction is **hypertrichosis**, but there are **0 clinical trials** and **0 publications** behind it. Of the ten predictions, only **migraine disorder** has any related literature (2 reviews), and these offer indirect and safety-oriented context rather than efficacy evidence.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the licence data compiled for this report |
| Predicted New Indication | Hypertrichosis (disease) |
| TxGNN Prediction Score | 0.9987 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

The ten predictions all score between 0.9957 and 0.9987. The table below shows how the evidence differs between them.

| Rank | Predicted Indication | Score | Evidence Level | Recommendation |
|---|---|---|---|---|
| 1 | Hypertrichosis | 0.9987 | L5 | Hold |
| 2 | Pulmonary hypertension | 0.9986 | L5 | Hold |
| 3 | Migraine disorder | 0.9984 | L4 | Research Question |
| 4 | Ambras type hypertrichosis universalis congenita | 0.9982 | L5 | Hold |
| 5 | Malformation syndrome with odontal/periodontal component | 0.9981 | L5 | Hold |
| 6 | Syndrome with Dandy-Walker malformation as major feature | 0.9981 | L5 | Hold |
| 7 | Isolated genetic hair shaft abnormality | 0.9979 | L5 | Hold |
| 8 | Kyphoscoliotic heart disease | 0.9977 | L5 | Hold |
| 9 | Migraine with brainstem aura | 0.9977 | L5 | Hold |
| 10 | Nephrogenic syndrome of inappropriate antidiuresis | 0.9957 | L5 | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methylergometrine: "Methylergonovine maleate acts directly on the smooth muscle of the uterus and increases the tone, rate, and amplitude of rhythmic contractions. Thus, it induces a rapid and sustained tetanic uterotonic effect which shortens the third stage of labor and reduces blood loss." ([DailyMed: methylergonovine maleate prescribing information, Breckenridge Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bccff44-2a39-400a-b8a4-2eb5249fdbc8), label version 2026-10-23; accessed 2026-12-01.) Based on known pharmacology, methylergometrine is an ergot-derived uterotonic acting on serotonin, dopamine and alpha-adrenergic receptors.

**Hypertrichosis (rank 1):** No plausible mechanistic link was identified. Hypertrichosis is a hair growth disorder, and it is a known adverse effect of some other drugs (for example minoxidil). The high score may therefore reflect artifacts of the knowledge network rather than therapeutic potential.

**Pulmonary hypertension (rank 2):** The mechanistic direction argues against benefit. Ergot derivatives acting on 5-HT2B receptors are associated with pulmonary hypertension and valvulopathy, and methylergometrine has vasoconstrictive activity. This is a potential harm signal.

**Migraine disorder (rank 3):** This is the only prediction with a plausible, though indirect, link. Methylergometrine is the active metabolite of methysergide, a historical migraine preventive acting on 5-HT receptors. Ergot alkaloids such as ergotamine and dihydroergotamine are established migraine therapies. However, vasoconstriction and coronary risk, along with the fibrotic complications that led to methysergide's restriction, are major concerns.

**Other predictions (ranks 4–8, 10):** These are rare congenital or genetic conditions, structural malformations, or disorders with unrelated pathways (for example, a vasopressin V2 receptor gain-of-function disorder). None has a known mechanistic link, and the scores come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

**Migraine with brainstem aura (rank 9):** A serotonergic rationale exists by extension from migraine, but vasoconstrictive agents such as ergots and triptans are generally cautioned or contraindicated in this subtype because of ischemic concerns.

---

## Clinical Trial Evidence

Currently no related clinical trials are registered for any of the ten predicted indications.

---

## Literature Evidence

Only the migraine disorder prediction has related literature.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18644039](https://pubmed.ncbi.nlm.nih.gov/18644039/) | 2008 | Review | Cephalalgia | History of methysergide in migraine, from Wolff's vasodilation theory and the discovery of serotonin to the synthesis of methysergide from lysergic acid |
| [9665056](https://pubmed.ncbi.nlm.nih.gov/9665056/) | 1998 | Review | Circulation | Compared the coronary vasoconstrictor potential of antimigraine drugs, including methylergometrine (the metabolite of methysergide); a safety-oriented study |

Neither paper provides direct efficacy evidence for methylergometrine in migraine. No literature is available for the other nine predictions.

---

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence data contain no approved-indication text.

<!-- review:begin in-lic-20261201p-methylergometrine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations and no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-methylergometrine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 77085 | Ematrin 0.125mg Tablet | Strip of 10 tablets | Valid |
| 77862 | Ergo Meg 0.125mg Tablet | Strip of 10 tablets | Valid |
| 79505 | Ergogem 0.125mg Tablet | Strip of 10 tablets | Valid |
| 83756 | Emergin 0.2mg Injection | Vial of 1 ml Injection | Valid |
| 129554 | Limitex 0.2mg Injection | Vial of 1 ml Injection | Valid |
| 133630 | Methergin Injection | Vial of 1 ml Injection | Valid |
| 134492 | Methygene 0.125mg Tablet | Strip of 10 tablets | Valid |
| 135150 | Methargo Tablet | Strip of 10 tablets | Valid |
| 142093 | Metherlin 0.2mg Injection | Vial of 1 ml Injection | Valid |
| 143190 | Mergin 0.125mg Injection | Vial of 1 ml Injection | Valid |
| 145497 | Metermin 0.2mg Injection | Vial of 1 ml Injection | Valid |
| 145684 | Mergox 0.125mg Tablet | Strip of 10 tablets | Valid |
| 146142 | Methoday 0.125mg Tablet | Strip of 10 tablets | Valid |
| 146579 | Meurogine 0.125mg Tablet | Strip of 10 tablets | Valid |
| 146583 | Matrin 0.2mg Injection | Vial of 1 Injection | Valid |
| 147122 | Meurogine 0.2mg Injection | Vial of 1 ml Injection | Valid |
| 148484 | Metherbin 0.2mg Injection | Ampoule of 1 ml Injection | Valid |
| 149205 | Meti 0.2mg Injection | Vial of 1 ml Injection | Valid |
| 149337 | Mergox 0.2mg Injection | Vial of 1 ml Injection | Valid |
| 225389 | Trin 0.125mg Tablet | Strip of 15 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Products are available as oral tablets (0.125 mg) and injections (0.125 mg and 0.2 mg per ml).

---

<!-- review:begin in-lf-20261225-methylergometrine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Methylergometrine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 9 |
| Pack and dosage form | strip of 10 tablets | 8 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | ampoule of 1 ml Injection | 1 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Strength (first ingredient only, as recorded) | Methylergometrine (0.125mg) | 10 |
| Strength (first ingredient only, as recorded) | Methylergometrine (0.2mg) | 10 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-methylergometrine-1 -->

## Safety Considerations

- **Disease contraindications flagged in the knowledge graph** (not taken from label text): hypertensive disorder, hypertension, epilepsy, kidney disease, pyoureter, liver disease, gallbladder disease, stroke disorder, cerebrovascular disorder, susceptibility to ischemic stroke, cerebral infarction, arteriosclerosis obliterans, HELLP syndrome.
- **Drug interactions:** 92 known interactions were identified. Examples rated **Major**: isometheptene, epinephrine (including ophthalmic and topical forms), ephedrine (including nasal), lorcaserin, and clarithromycin. Examples rated **Moderate**: doxycycline, tetracycline, minocycline, aprepitant, dexamethasone, cimetidine, and the azoles clotrimazole and miconazole. CYP3A4 inhibitors raise the risk of ergotism.
- **Class concerns:** vasoconstriction, coronary risk, and pulmonary hypertension or valvulopathy (5-HT2B) are particular concerns for the predicted indications.

Package insert warnings and contraindications were not available for this report; please refer to the package insert.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
- Nine of the ten predictions rest on model scores alone, with no trials or literature, and several have a mechanistic direction that suggests harm (pulmonary hypertension, kidney disease, stroke risk). Migraine is the only candidate worth further study, and only as a research question, since its literature is indirect and focuses on safety.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulatory sources (a blocking gap for safety screening)
- Mechanism of action data, for example from DrugBank
- For migraine: a focused literature review of direct efficacy data, and a cardiovascular and fibrosis risk assessment given the vasoconstrictive profile and the 92 interactions
- Approved indication text for the Indian licences, to confirm the original indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | "There are 20 valid single-ingredient registrations and no cancelled ones." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: methylergonovine maleate prescribing information, Breckenridge Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8bccff44-2a39-400a-b8a4-2eb5249fdbc8) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

