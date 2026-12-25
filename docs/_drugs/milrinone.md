---
layout: default
title: Milrinone
parent: Model Prediction Only (L5)
nav_order: 554
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Milrinone"
predicted_indications: ["alopecia", "hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "diffuse alopecia areata", "headache disorder", "migraine disorder", "migraine with brainstem aura", "trigeminal autonomic cephalalgia", "acute pulmonary heart disease"]
description: "Milrinone: predicted new indication Alopecia (evidence level L5). In India: 8 listed products (8 not discontinued)"
---

# Milrinone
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

## Milrinone: Alopecia
{: .text-alpha }

**Note on indication choice:** The top-ranked TxGNN prediction is alopecia (rank 1), but it has no supporting trials or literature. The data compiled for this report contain much stronger evidence for two lower-ranked predictions (congestive heart failure and acute pulmonary heart disease). Both are discussed in the sections below.

## One-Sentence Summary

Milrinone is a PDE3 inhibitor and inodilator, used in India as an injection for cardiac conditions such as heart failure. The TxGNN model's top prediction is **alopecia**, but it has **0 clinical trials** and **0 publications** behind it, so it is a model prediction only. Of the lower-ranked predictions, **acute pulmonary heart disease** has **1 Phase 4 trial** and **20 publications**, and **headache disorder** has **4 case reports and case series** (all on reversible cerebral vasoconstriction syndrome).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Alopecia |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 for alopecia (model prediction only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

Other predictions in brief:

| Predicted Indication | TxGNN Score | Evidence Level | Decision |
|------|------|------|------|
| Hypotrichosis simplex of the scalp | 0.9990 | L5 | Hold |
| Congenital hypotrichosis milia | 0.9989 | L5 | Hold |
| Diffuse alopecia areata | 0.9988 | L5 | Hold |
| Headache disorder | 0.9946 | L5 | Research question |
| Migraine disorder | 0.9945 | L5 | Hold |
| Migraine with brainstem aura | 0.9938 | L5 | Hold |
| Trigeminal autonomic cephalalgia | 0.9925 | L5 | Hold |
| Acute pulmonary heart disease | 0.9919 | L1 | Proceed with Guardrails |

## Why is This Prediction Reasonable?

Milrinone inhibits phosphodiesterase 3 (PDE3). This raises cAMP in cardiac muscle and vascular smooth muscle, giving a positive inotropic effect and vasodilation. Pharmacology records in the compiled data also list activity at PDE2A, PDE3A, PDE3B and PDE5A. According to the Clinical Pharmacology section of the US FDA-approved prescribing information for milrinone: "Milrinone is a positive inotrope and vasodilator, with little chronotropic activity different in structure and mode of action from either the digitalis glycosides or catecholamines." ([DailyMed: Milrinone Lactate In Dextrose (milrinone lactate) prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=838da14b-c070-4c09-b088-99e7c64d9964), label version 2021-08-25; accessed 2026-11-19.)

For **alopecia** and the other hair disorders, there is no documented mechanistic link. A speculative connection through scalp perfusion or cAMP signalling in the hair follicle exists, but nothing supports it. For diffuse alopecia areata, PDE4 inhibition has some immunomodulatory relevance, but PDE3 inhibition by milrinone has no demonstrated role. The high scores probably reflect network proximity to other hair-related disease nodes, not biology.

The two better-supported directions are more plausible:
- **Acute pulmonary heart disease:** PDE3 inhibition lowers pulmonary vascular resistance and improves right ventricular contractility. Inhaled milrinone gives pulmonary vasodilation with less systemic hypotension. The evidence is partly indirect, because the trial population was heterogeneous.
- **Headache disorder:** The literature concerns reversible cerebral vasoconstriction syndrome (RCVS), where milrinone is given intravenously or intra-arterially to relieve vasoconstriction. This supports RCVS specifically, not headache disorders in general. For migraine and cluster-type headache, vasodilators can trigger attacks, so the direction of effect is uncertain.

## Clinical Trial Evidence

**Alopecia and the other hair disorders, migraine disorders and trigeminal autonomic cephalalgia:** Currently no related clinical trials registered.

**Acute pulmonary heart disease:**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03207165](https://clinicaltrials.gov/study/NCT03207165) | Phase 4 | Completed | 192 | Randomised comparison of milrinone vs dobutamine in critically ill coronary care patients. The population is heterogeneous and not specific to acute pulmonary heart disease. |

**Congestive heart failure (established use, shown for context):**

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT07186062](https://clinicaltrials.gov/study/NCT07186062) | Phase 4 | Completed | 60 | Levosimendan vs dobutamine vs milrinone in acute decompensated heart failure with impaired renal function |
| [NCT01956006](https://clinicaltrials.gov/study/NCT01956006) | Phase 1/2 | Completed | 26 | Pilot of slow-release oral milrinone in advanced heart failure, with haemodynamic and safety data |
| [NCT01849094](https://clinicaltrials.gov/study/NCT01849094) | Phase 1/2 | Completed | 9 | Safety, pharmacokinetics and haemodynamic effect of a slow-release oral milrinone formulation |
| [NCT04718350](https://clinicaltrials.gov/study/NCT04718350) | N/A | Completed | 40 | IV levosimendan vs inhaled milrinone in cardiac surgery patients with pulmonary hypertension |
| [NCT02077010](https://clinicaltrials.gov/study/NCT02077010) | Phase 1 | Completed | 10 | Nebulised inhaled milrinone in hospitalised advanced heart failure |
| [NCT05450328](https://clinicaltrials.gov/study/NCT05450328) | Phase 2 | Recruiting | 141 | Inhaled milrinone and epoprostenol to prevent difficult cardiac bypass separation |
| [NCT00338455](https://clinicaltrials.gov/study/NCT00338455) | Phase 2 | Terminated | 16 | Nesiritide in transplant-eligible heart failure patients on dobutamine or milrinone. Milrinone is only peripheral. |
| [NCT02644057](https://clinicaltrials.gov/study/NCT02644057) | Phase 2 | Withdrawn | 0 | Dobutamine vs milrinone for renal recovery in cardiorenal syndrome. No patients enrolled. |

## Literature Evidence

**Headache disorder (RCVS only):**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18647181](https://pubmed.ncbi.nlm.nih.gov/18647181/) | 2009 | Case report | Headache | Intra-arterial milrinone used in a patient with RCVS who deteriorated despite calcium channel blockers |
| [34784343](https://pubmed.ncbi.nlm.nih.gov/34784343/) | 2021 | Case report | Am J Case Rep | RCVS on a background of eclampsia that responded to milrinone infusion |
| [25440342](https://pubmed.ncbi.nlm.nih.gov/25440342/) | 2015 | Case series | J Stroke Cerebrovasc Dis | Diagnostic approach for RCVS |
| [42733499](https://pubmed.ncbi.nlm.nih.gov/42733499/) | 2026 | Case report | AJOG Glob Rep | Peripartum RCVS requiring a multimodal approach |

**Acute pulmonary heart disease (selected):**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8903534](https://pubmed.ncbi.nlm.nih.gov/8903534/) | 1996 | Randomised open-label trial | Clin Cardiol | 24-hour milrinone vs dobutamine infusion in 33 patients with heart failure after acute myocardial infarction |
| [2035427](https://pubmed.ncbi.nlm.nih.gov/2035427/) | 1991 | Phase III multicentre study | Am Heart J | Extended IV milrinone in 189 patients with severe chronic heart failure improved haemodynamics |
| [7728786](https://pubmed.ncbi.nlm.nih.gov/7728786/) | 1995 | PK/haemodynamic study | Cardiology | Single oral milrinone doses raised cardiac index and lowered wedge pressure in 31 patients with acute heart failure |
| [20056439](https://pubmed.ncbi.nlm.nih.gov/20056439/) | 2010 | Clinical study | J Cardiothorac Vasc Anesth | Inhaled nitroglycerin vs inhaled milrinone in children with congenital heart disease and pulmonary hypertension |
| [11792300](https://pubmed.ncbi.nlm.nih.gov/11792300/) | 2001 | Clinical study | Rev Esp Anestesiol Reanim | Inhaled prostacyclin with inhaled milrinone for pulmonary hypertension |
| [8659556](https://pubmed.ncbi.nlm.nih.gov/8659556/) | 1996 | Review | Am J Med Sci | Basic and clinical pharmacology of milrinone |

**Congestive heart failure (selected):**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25625413](https://pubmed.ncbi.nlm.nih.gov/25625413/) | 2015 | Systematic review / meta-analysis | Basic Clin Pharmacol Toxicol | Safety and efficacy of milrinone in acute heart failure after acute myocardial infarction |
| [3591689](https://pubmed.ncbi.nlm.nih.gov/3591689/) | 1987 | Randomised comparison | Am J Cardiol | IV milrinone vs dobutamine in 79 patients with class III–IV heart failure |
| [4019930](https://pubmed.ncbi.nlm.nih.gov/4019930/) | 1985 | Clinical study | J Am Coll Cardiol | Acute and chronic haemodynamic response to oral milrinone in 37 patients with severe heart failure |
| [31865433](https://pubmed.ncbi.nlm.nih.gov/31865433/) | 2020 | Retrospective comparative study | Heart Vessels | Milrinone vs olprinone in 288 hospitalised heart failure patients |
| [37322827](https://pubmed.ncbi.nlm.nih.gov/37322827/) | 2023 | Cohort | ESC Heart Fail | Milrinone vs dobutamine in cardiogenic shock from acute decompensated heart failure |
| [41296998](https://pubmed.ncbi.nlm.nih.gov/41296998/) | 2025 | Review | Cardiol Rev | Current evidence and future directions for milrinone in advanced heart failure |

**Alopecia and other hair disorders, migraine disorders, trigeminal autonomic cephalalgia:** Currently no related literature available.

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 135241 | Milicor 10mg Injection | Vial of 10 ml Injection | Valid |
| 135428 | Milrineon 10mg Injection | Vial of 10 ml Injection | Valid |
| 140092 | Milron 10mg Injection | Vial of 10 ml Injection | Valid |
| 140289 | Myolong 10mg Injection | Vial of 10 ml Injection | Valid |
| 140586 | Milnone 10mg Injection | Ampoule of 1 Injection | Valid |
| 143098 | Milrilact 10mg Injection | Vial of 10 ml Injection | Valid |
| 145052 | Milyrataj-IV 1mg Injection | Vial of 10 ml Injection | Valid |
| 193347 | Renota 10mg Injection | Vial of 10 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. All are injectable forms, which is relevant to any topical use such as hair disorders, since no topical formulation is available.

<!-- review:begin in-lic-20261124b-milrinone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eight single-ingredient licences are valid in total (the table lists the first five), with no cancelled licences." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-milrinone-1 -->

<!-- review:begin in-lf-20261225-milrinone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Milrinone the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 10 ml Injection | 7 |
| Pack and dosage form | ampoule of 1 Injection | 1 |
| Strength (first ingredient only, as recorded) | Milrinone (10mg) | 7 |
| Strength (first ingredient only, as recorded) | Milrinone (1mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-milrinone-1 -->

## Safety Considerations

- **Contraindications flagged by the knowledge graph** (drug-disease edges, not label text): kidney disease, hypotensive disorder, myocardial infarction, coronary thrombosis, sudden cardiac arrest, heart conduction disease, hypertrophic cardiomyopathy (including familial), pulmonary valve stenosis, hemoglobinopathy, and pyoureter.
- **Drug interactions (moderate, from DDInter):** amifostine, diatrizoate, anagrelide, ozanimod, procarbazine.
- **Clinical guardrails:** The long-term oral formulation has been associated with increased mortality (PROMISE), so use is limited to short-term IV support or palliative use. Watch for arrhythmia and hypotension, and adjust the dose for renal impairment. For acute pulmonary heart disease, vasopressor support is often needed.
- **Headache-type indications:** Vasodilators can trigger migraine and cluster headache attacks, which is a safety concern for those predictions.

Package insert warnings were not available for this report. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold** (for the top-ranked alopecia prediction and the other hair, migraine and cephalalgia predictions)

**Rationale:**
- Alopecia and the related hair disorders have no clinical trials, no literature and no plausible mechanism. The high scores appear to be model artefacts.
- Acute pulmonary heart disease (**Proceed with Guardrails**) has the strongest supported direction, though the evidence is partly indirect. Congestive heart failure is an established use rather than repurposing.
- Headache disorder remains a research question limited to RCVS case reports.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator (a blocking gap for safety screening)
- Approved indication text for the Indian licences
- Detailed mechanism-of-action data from DrugBank
- For acute pulmonary heart disease: trials in right heart failure or pulmonary hypertension specifically, rather than heterogeneous critically ill populations
- For RCVS: controlled data beyond case reports before any broader headache claim

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data from DrugBank are not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Milrinone Lactate In Dextrose (milrinone lactate) prescribing information, Gland Pharma Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=838da14b-c070-4c09-b088-99e7c64d9964) |
| 2026-12-01 | Revised: wording about the earlier partial table and hard-coded counts | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

