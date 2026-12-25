---
layout: default
title: Pseudoephedrine
parent: Model Prediction Only (L5)
nav_order: 712
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Pseudoephedrine: predicted new indication Nasal cavity disease (evidence level L5). Approved use: Allergic rhinitis, vasomotor rhinitis, pharyngitis…"
monitor_inn: "Pseudoephedrine"
predicted_indications: ["nasal cavity disease", "allergic urticaria"]
---

# Pseudoephedrine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **2** 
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

## Pseudoephedrine: From Allergic Rhinitis and Common Cold to Nasal Cavity Disease
{: .text-alpha }

## One-Sentence Summary

Pseudoephedrine is a decongestant originally used for allergic rhinitis, vasomotor rhinitis, the common cold, pharyngitis and related upper-airway conditions.
The TxGNN model predicts it may be effective for **nasal cavity disease**, but there are **no registered clinical trials** and only **7 publications** (one review, one clinical pharmacology study and five animal-model studies).
This prediction largely overlaps with the drug's existing uses, so it is better seen as an extension of current use than as true repurposing.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Allergic rhinitis, vasomotor rhinitis, pharyngitis, common cold and related conditions (the licence records contain no approved indication text) |
| Predicted New Indication | Nasal cavity disease |
| TxGNN Prediction Score | 0.9975 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of pseudoephedrine as: Norepinephrine transporter releasing agent ([ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483), CC BY-SA 3.0; accessed 2026-12-01.) Based on known pharmacology, pseudoephedrine is an indirect sympathomimetic with alpha-adrenergic agonist activity. It constricts blood vessels in the nasal mucosa, which reduces swelling and congestion.

Nasal cavity disease is a broad category that includes the rhinitis conditions already among pseudoephedrine's original indications. The mechanism (reducing mucosal swelling) therefore applies directly. The high TxGNN score is likely driven by this close similarity to approved rhinitis uses.

Two other predictions were also generated but are not supported. Acute laryngopharyngitis has no trials or literature, and pseudoephedrine has no known effect on laryngeal inflammation or infection. Allergic urticaria has no mechanistic rationale: pseudoephedrine has no antihistamine activity, and all retrieved papers concern antihistamines, not pseudoephedrine.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22794679](https://pubmed.ncbi.nlm.nih.gov/22794679/) | 2012 | Review | Allergy Asthma Proc | Overview of nonallergic rhinitis: inflammatory and noninflammatory causes presenting with congestion, rhinorrhea, sneezing and postnasal discharge |
| [11345158](https://pubmed.ncbi.nlm.nih.gov/11345158/) | 2001 | Clinical pharmacology study | Am J Rhinol | Compared oral and topical decongestant effects of phenylpropanolamine and d-pseudoephedrine on nasal cavity dimensions using acoustic rhinometry |
| [19769798](https://pubmed.ncbi.nlm.nih.gov/19769798/) | 2009 | Animal model (cat) | Am J Rhinol Allergy | Loratadine and montelukast combination produced decongestion; d-pseudoephedrine was also studied with and without desloratadine |
| [12962193](https://pubmed.ncbi.nlm.nih.gov/12962193/) | 2003 | Animal model (dog) | Am J Rhinol | Model of allergic nasal congestion in ragweed-sensitized dogs |
| [12387934](https://pubmed.ncbi.nlm.nih.gov/12387934/) | 2002 | Animal model (dog) | J Pharmacol Toxicol Methods | Pharmacological characterization of a chronic dog model of nasal congestion |
| [11895194](https://pubmed.ncbi.nlm.nih.gov/11895194/) | 2002 | Animal model (dog) | Am J Rhinol | Acoustic rhinometry as a large-animal model for nasal congestion studies |
| [24492651](https://pubmed.ncbi.nlm.nih.gov/24492651/) | 2014 | Animal model | J Pharmacol Exp Ther | Selective α2c-adrenergic agonists evaluated in animal models of nasal congestion |

<!-- review:begin in-lt-20261225-pseudoephedrine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pseudoephedrine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05720455](https://clinicaltrials.gov/study/NCT05720455) | Study to Assess Safety and Efficacy of Fexofenadine Hydrochloride (HCL) + Pseudoephedrine HCL Fixed Dose Combination in Indian Male and Female Partici… | Phase 4 | Completed | 203 | Misha ENT Hospital · Silver Touch Multispecialty Hospital · Pt B.D. Sharma, PGIMS and 8 more | 2025-06-15 – 2025-12-05 |
| [NCT03706300](https://clinicaltrials.gov/study/NCT03706300) | Bioequivalence Study of Guaifenesin and Pseudoephedrine Hydrochloride Extended Release Tablets 1200/120 mg Under Fasting Conditions | Phase 1 | Completed | 80 | QPS Bioserve India Pvt. Limited | 2014-12 – 2015-01 |
| [NCT01133470](https://clinicaltrials.gov/study/NCT01133470) | Bioequivalence Study of Fexofenadine HCl 180 mg + Pseudoephedrine HCl 240 mg ER Tablets of Dr. Reddy's and Allegra D 24 Hour ER Tablets Under Fasting… | Phase 1 | Completed | 54 | Veeda Clinical Research Pvt. Ltd., | 2007-02 – 2007-04 |
| [NCT00779805](https://clinicaltrials.gov/study/NCT00779805) | Bioequivalence Study of Pseudoephedrine HCl 120 mg ER Tablets Under Fed Conditions | N/A | Completed | 40 | Ranbaxy CPU | 2004-06 – 2004-10 |
| [NCT01133483](https://clinicaltrials.gov/study/NCT01133483) | Bioequivalence Study of Fexofenadine HCl 180 mg + Pseudoephedrine HCl 240 mg ER Tablets of Dr.Reddy's Under Fed Conditions | Phase 1 | Completed | 38 | Veeda Clinical Research Pvt. Ltd., | 2007-04 – 2007-05 |
| [NCT01132222](https://clinicaltrials.gov/study/NCT01132222) | Bioequivalence Study of Ibuprofen 200 mg + Pseudoephedrine HCL 30 mg Tablets Under Fed Conditions | Phase 1 | Completed | 34 | Lotus Labs Pvt. Ltd. | 2004-09 – 2004-10 |
| [NCT01131780](https://clinicaltrials.gov/study/NCT01131780) | Bioequivalency Study of Ibuprofen 200 mg and Pseudoephedrine HCL 30 mg Tablets of Dr. Reddy's Under Fasting Conditions | Phase 1 | Completed | 32 | Lotus Labs Pvt. Ltd. | 2004-10 – 2004-11 |
| [NCT01131728](https://clinicaltrials.gov/study/NCT01131728) | Bioequivalence Study of Naproxen Sodium 220 mg & Pseudoephedrine HCl 120 mg ER Tablets of Dr. Reddy's Under Fasting Conditions | Phase 1 | Completed | 26 | Lotus Labs Private Limited | 2004-07 – 2004-09 |
| [NCT01131767](https://clinicaltrials.gov/study/NCT01131767) | Bioequivalence Study of Naproxen Sodium 220 mg & Pseudoephedrine HCl 120 mg ER Tablets of Dr. Reddy's Under Fed Conditions | Phase 1 | Completed | 26 | Lotus Labs Private Limited | 2004-07 – 2004-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 9 trials found, 9 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-pseudoephedrine-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The main ones are listed below; the licence records contain no approved indication text.

<!-- review:begin in-lic-20261124c-pseudoephedrine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty single-ingredient licences are valid and none are cancelled." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-pseudoephedrine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 1563 | Ambrolite D Syrup | Bottle of 100 ml Syrup | Valid |
| 9632 | Afdicold Drop | Packet of 15 ml Drop | Valid |
| 10517 | Afdicold Tablet | Strip of 10 tablets | Valid |
| 27113 | Broncho D Syrup | Bottle of 100 ml Syrup | Valid |
| 31595 | Brotee-D Syrup | Bottle of 100 ml Syrup | Valid |
| 33395 | Brex Expectorant | Bottle of 450 ml Expectorant | Valid |
| 39068 | Coform Syrup | Bottle of 100 ml Syrup | Valid |
| 43073 | Coldgesic Suspension | Bottle of 60 ml Suspension | Valid |
| 51888 | Cofsyryl Syrup | Bottle of 60 ml Syrup | Valid |
| 61261 | D Cof Syrup | Bottle of 100 ml Syrup | Valid |
| 63352 | Denituss D Syrup | Bottle of 100 ml Syrup | Valid |
| 70055 | Drykof 15 mg/5 mg/2.5 mg Syrup | Bottle of 100 ml Syrup | Valid |
| 80568 | Eltuss 10 mg/2.5 mg/10 mg Syrup | Bottle of 50 ml Syrup | Valid |
| 137963 | Megatuss D Syrup | Bottle of 100 ml Syrup | Valid |
| 140712 | Martus DTP Syrup | Bottle of 100 ml Syrup | Valid |
| 189886 | Ricold Tablet | Strip of 10 tablets | Valid |
| 192026 | Rekof Tablet | Strip of 10 tablets | Valid |
| 193191 | Ratifed 500 mg/2.5 mg Tablet | Strip of 10 tablets | Valid |
| 212405 | Soodohist 30mg/4mg Syrup | Bottle of 60 ml Syrup | Valid |
| 241783 | Wytuss Syrup | Bottle of 100 ml Syrup | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-pseudoephedrine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pseudoephedrine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 100 ml Syrup | 10 |
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | bottle of 60 ml Syrup | 2 |
| Pack and dosage form | packet of 15 ml Drop | 1 |
| Pack and dosage form | bottle of 60 ml Suspension | 1 |
| Pack and dosage form | bottle of 50 ml Syrup | 1 |
| Pack and dosage form | bottle of 450 ml Expectorant | 1 |
| Strength (first ingredient only, as recorded) | Pseudoephedrine (30mg) | 7 |
| Strength (first ingredient only, as recorded) | Pseudoephedrine (NA) | 7 |
| Strength (first ingredient only, as recorded) | Pseudoephedrine (15mg) | 2 |
| Strength (first ingredient only, as recorded) | Pseudoephedrine (10mg) | 2 |
| Strength (first ingredient only, as recorded) | Pseudoephedrine (120mg) | 1 |
| Strength (first ingredient only, as recorded) | Pseudoephedrine (500mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pseudoephedrine-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text):** hypertension and other hypertensive disorders, coronary artery disease, congestive heart failure, stroke and cerebrovascular disorders, diabetes mellitus and diabetic ketoacidosis, hypothyroidism, liver and kidney disease or failure, epilepsy, COPD, peptic ulcer disease, benign prostatic hyperplasia, and others.
- **Drug Interactions:** 150 interactions were identified. Those listed are mostly Moderate-level, with antidiabetic agents prominent: acarbose, glimepiride, glipizide, glyburide, chlorpropamide, canagliflozin, dapagliflozin, empagliflozin, exenatide, dulaglutide and several insulins. Diethylpropion is also listed as Moderate, and ascorbic acid as Minor.

Package insert warnings and contraindications were not available in the compiled data. Please refer to the package insert for label safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Nasal cavity disease overlaps substantially with pseudoephedrine's existing rhinitis and nasal congestion uses, and the drug is widely marketed in India, so the prediction is plausible. However, there are no registered trials and the supporting literature is mostly animal-model or non-pseudoephedrine work, so this is an extension of current use rather than a newly validated indication. The other two predictions (acute laryngopharyngitis, allergic urticaria) should stay on Hold.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India Pharma sources (this is a blocking gap for safety screening)
- Detailed mechanism of action data from DrugBank
- A clearer definition of which nasal cavity conditions are targeted beyond current labeled rhinitis uses
- Clinical studies in the specific conditions of interest
- A cardiovascular, metabolic and interaction risk-management plan, given the many knowledge-graph contraindications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201483 (pseudoephedrine polistirex): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201483) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 9 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

