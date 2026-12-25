---
layout: default
title: Chlorambucil
parent: Model Prediction Only (L5)
nav_order: 169
evidence_level: L5
indication_count: 5
monitor_inn: "Chlorambucil"
predicted_indications: ["ALK-positive large B-cell lymphoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "small cell lung carcinoma"]
last_modified_at: 2026-11-24
description: "Chlorambucil: predicted new indication ALK-positive large B-cell lymphoma (evidence level L5). In India: 7 listed products (7 not discontinued)"
---

# Chlorambucil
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

## Chlorambucil: ALK-positive large B-cell lymphoma
{: .text-alpha }

## One-Sentence Summary

Chlorambucil is an oral alkylating agent.
No clinical trials are registered for this disease, and the only literature is **1 indirect review** (2003), so the evidence is prediction-level only.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | ALK-positive large B-cell lymphoma |
| TxGNN Prediction Score | 0.9961 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for chlorambucil: "Chlorambucil, an aromatic nitrogen mustard derivative, is an alkylating agent. Chlorambucil interferes with DNA replication and induces cellular apoptosis via the accumulation of cytosolic p53 and subsequent activation of Bax, an apoptosis promoter." ([DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213), label version 2025-01-08; accessed 2026-11-19.) Based on known information, chlorambucil is a nitrogen mustard-type alkylating agent, and its use in lymphoid malignancies is recorded in the knowledge graph. Mechanistically, DNA alkylation could plausibly act on the malignant B-cell clones of CLL/SLL.

The predicted disease is a molecular subtype of CLL/SLL (unmutated immunoglobulin heavy chain variable region genes). The high score probably reflects the association with the parent disease, CLL/SLL, rather than any evidence specific to this subtype. The one retrieved publication is a 2003 review arguing for a risk-adapted approach to CLL. It discusses the disease's biology and prognosis, and it does not test chlorambucil in this subtype. Modern practice has also moved toward targeted agents (BTK and BCL2 inhibitors) for high-risk or unmutated disease.

The other top-ranked predictions have no supporting data in the compiled material. They are the mutated-IGHV CLL/SLL subtype, ALK-positive large B-cell lymphoma, well-differentiated fetal adenocarcinoma of the lung and pulmonary blastoma (all L5). Primary pulmonary lymphoma (L3) and small cell lung carcinoma (L4 as rated in the data, but see the note below) are covered only briefly in the Conclusion.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12577769](https://pubmed.ncbi.nlm.nih.gov/12577769/) | 2003 | Review | Nederlands tijdschrift voor geneeskunde | CLL is not truly indolent. About 50% of Binet stage A patients need treatment, and two biological subtypes (pre-germinal center, unmutated, versus mutated) support a risk-adapted approach. Chlorambucil is not tested in this paper. |

<!-- review:begin in-lt-20261225-chlorambucil-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Chlorambucil is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00748189](https://clinicaltrials.gov/study/NCT00748189) | Ofatumumab + Chlorambucil vs Chlorambucil Monotherapy in Previously Untreated Patients With Chronic Lymphocytic Leukemia | Phase 3 | Terminated | 447 | Novartis Investigative Site | 2008-12-22 – 2018-05-17 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-chlorambucil-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 38241 | Celkeran 5mg Tablet | Strip of 30 tablets | Valid |
| 38855 | Clokeran 5mg Tablet | Strip of 30 tablets | Valid |
| 40477 | Chloramax 2mg Tablet | Bottle of 30 tablets | Valid |
| 40553 | Celkeran 2 Tablet | Strip of 30 tablets | Valid |
| 40820 | Clokeran 2 Tablet | Strip of 30 tablets | Valid |
| 42889 | Chloramax 5 Tablet | Bottle of 30 tablets | Valid |
| 185873 | Radix AQ 5mg Tablet | Strip of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, chlorambucil is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-chlorambucil-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Seven valid single-ingredient licences are on record in total. No combination products are included." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-chlorambucil-1 -->

<!-- review:begin in-lf-20261225-chlorambucil-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Chlorambucil the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 30 tablets | 5 |
| Pack and dosage form | bottle of 30 tablets | 2 |
| Strength (first ingredient only, as recorded) | Chlorambucil (5mg) | 4 |
| Strength (first ingredient only, as recorded) | Chlorambucil (2mg) | 3 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-chlorambucil-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent, nitrogen mustard class) |
| Myelosuppression Risk | High. The knowledge graph lists neutropenia, thrombocytopenia, leukopenia, anemia and lymphopenia as contraindicated conditions. |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver function, renal function |
| Handling Protection | Follow cytotoxic drug handling regulations |

## Safety Considerations

- **Contraindicated conditions recorded in the knowledge graph** (not label text): epilepsy, thrombocytopenia, neutropenia, agranulocytosis, anemia, leukopenia, lymphopenia, nephrotic syndrome, interstitial lung disease, pulmonary fibrosis, drug-induced liver injury, and acute leukemias (including mixed phenotype acute leukemia).
- **Drug interactions**: 167 interactions were identified in total. Major-level examples are deferiprone and samarium (153Sm) lexidronam, both of which add to myelosuppression risk. Moderate-level examples include amphotericin B (all formulations), mercaptopurine, chloramphenicol, roflumilast, palifermin and strontium-89 chloride. Others, such as warfarin, prednisone and omeprazole, are of unknown severity.

Package insert warnings and contraindications were not available. Please refer to the package insert for the full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No trial or study in the compiled material tests chlorambucil in this CLL/SLL subtype, so the evidence is limited to the model prediction (L5). The score likely reflects the parent-disease association, and current practice favours targeted agents for unmutated, high-risk disease.

Among the other predictions, primary pulmonary lymphoma has the most support (case reports, retrospective series and a small 1987 phase II study in mixed malignancies), but this is indirect and retrospective, so it is a research question rather than a candidate for action. For small cell lung carcinoma the retrieved material is mostly preclinical or old, and it includes negative results in other lung cancers. This is also weak, and chlorambucil is not part of current standard treatment.

**To proceed, the following is needed:**
- Subtype-specific clinical data (unmutated-IGHV CLL/SLL) comparing chlorambucil with current targeted therapies
- Confirmed approved-indication text from the Indian package inserts
- Mechanism of action data and package insert warnings and contraindications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Leukeran (chlorambucil) prescribing information, Waylis Therapeutics LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=58a3c995-5ad6-465d-8437-5970c9088213) |
| 2026-12-01 | "Seven valid single-ingredient licences are on record in total. No combination products are" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

