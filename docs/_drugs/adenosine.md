---
layout: default
title: Adenosine
parent: Model Prediction Only (L5)
nav_order: 28
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
description: "Adenosine: predicted new indication Obsolete bundle branch block (evidence level L5). Approved use: Ventricular tachycardia"
monitor_inn: "Adenosine"
predicted_indications: ["obsolete bundle branch block"]
---

# Adenosine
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

## Adenosine: From Ventricular Tachycardia to Obsolete Bundle Branch Block
{: .text-alpha }

## One-Sentence Summary

Adenosine is an injectable antiarrhythmic originally used for ventricular tachycardia.
The TxGNN model predicts it may be effective for **obsolete bundle branch block** (an outdated ontology term), with **no registered clinical trials** and **no related publications** supporting this prediction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Ventricular tachycardia (the India licence records contain no approved indication text) |
| Predicted New Indication | Obsolete bundle branch block |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (11 of 11) – CDSCO approval status is not included in this data |
| Number of Listed Products | 11 (valid: 11) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for adenosine: "Adenosine Injection slows conduction time through the A-V node, can interrupt the reentry pathways through the A-V node, and can restore normal sinus rhythm in patients with paroxysmal supraventricular tachycardia (PSVT), including PSVT associated with Wolff-Parkinson-White Syndrome. Adenosine Injection is antagonized competitively by methylxanthines such as caffeine and theophylline, and potentiated by blockers of nucleoside transport such as dipyridamole." ([DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30), label version 2026-08-31; accessed 2026-11-19.) From general pharmacology, adenosine acts on A1 receptors at the AV node and slows conduction. That makes a link to conduction disorders plausible. However, the same action means adenosine may worsen bundle branch or AV conduction block rather than treat it. It is also used diagnostically to unmask conduction abnormalities.

The disease name is flagged as obsolete, which suggests an outdated ontology term that maps to a poorly defined or merged concept. Despite the very high score, the prediction is not clinically interpretable. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

## Clinical Trial Evidence

Currently no related clinical trials registered, for either the top prediction or the CPVT prediction.

## Literature Evidence

No literature was found for the top prediction (obsolete bundle branch block). The table below covers the second prediction, CPVT. Most papers address CPVT pathophysiology, diagnostics or general arrhythmia management, and none test adenosine as a CPVT treatment.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18313614](https://pubmed.ncbi.nlm.nih.gov/18313614/) | 2008 | Case report | Heart Rhythm | ATP terminated bidirectional VT in a CPVT patient (indirect support only) |
| [40165484](https://pubmed.ncbi.nlm.nih.gov/40165484/) | 2025 | Review (consensus statement) | Europace | Expert consensus on pharmacological provocation testing in cardiac electrophysiology |
| [18368865](https://pubmed.ncbi.nlm.nih.gov/18368865/) | 2007 | Review | J Assoc Physicians India | Recognition and management of idiopathic VT in structurally normal hearts |
| [39148245](https://pubmed.ncbi.nlm.nih.gov/39148245/) | 2024 | Review | Paediatr Anaesth | Pediatric arrhythmias for anesthesiologists |
| [15324613](https://pubmed.ncbi.nlm.nih.gov/15324613/) | 2004 | Review | Curr Treat Options Cardiovasc Med | Treatment alternatives for syncope |
| [21699856](https://pubmed.ncbi.nlm.nih.gov/21699856/) | 2011 | Case report | Heart Rhythm | Abnormal post-pacing repolarization in CPVT with an RyR2 mutation |
| [38776406](https://pubmed.ncbi.nlm.nih.gov/38776406/) | 2024 | Preclinical (animal) | Cardiovasc Res | PDE2A/PDE4B gene therapy improved heart failure and arrhythmias via cAMP compartmentation |
| [30209242](https://pubmed.ncbi.nlm.nih.gov/30209242/) | 2018 | Preclinical (animal) | Sci Transl Med | SR calcium leak contributes to arrhythmia but not to heart failure progression |
| [35577932](https://pubmed.ncbi.nlm.nih.gov/35577932/) | 2022 | Preclinical (in vitro) | Commun Biol | TECRL deficiency impairs mitochondrial function in cardiomyocytes |
| [41691612](https://pubmed.ncbi.nlm.nih.gov/41691612/) | 2026 | Preclinical (in vitro) | J Physiol | Cardiac-neural microtissues suggest CPVT also involves sympathetic neurons |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 476 | Adenosine 3mg Injection | Vial of 2 ml Injection | Valid |
| 1413 | Adneon 6mg Injection | Vial of 2 ml Injection | Valid |
| 2071 | Adenocor 6mg Injection | Vial of 2 ml Injection | Valid |
| 3304 | Adenoz 6mg Injection | Vial of 2 ml Injection | Valid |
| 4212 | Adenoject 3mg Injection | Vial of 2 ml Injection | Valid |
| 4305 | Adenoject 6mg Injection | Vial of 2 ml Injection | Valid |
| 8333 | Adenocor 3mg Injection | Vial of 2 ml Injection | Valid |
| 9204 | Adenoject 30mg Injection | Vial of 10 ml Injection | Valid |
| 10712 | Adnet 3mg Injection | Vial of 2 ml Injection | Valid |
| 35813 | Carnosin Injection | Ampoule of 2 ml Injection | Valid |
| 179740 | Psvt 6mg Injection | Vial of 2 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, adenosine is recorded as injectable products (2 ml vials, a 10 ml vial and a 2 ml ampoule). The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-adenosine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Eleven valid single-ingredient licences are registered in total. All are injectable products (2 ml vials, a 10 ml vial and a 2 ml ampoule)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-adenosine-1 -->

<!-- review:begin in-lf-20261225-adenosine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Adenosine the data hold 11 product entries; entries not marked as discontinued: 11; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 2 ml Injection | 9 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Pack and dosage form | ampoule of 2 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Adenosine (6mg) | 5 |
| Strength (first ingredient only, as recorded) | Adenosine (3mg) | 4 |
| Strength (first ingredient only, as recorded) | Adenosine (30mg) | 1 |
| Strength (first ingredient only, as recorded) | Adenosine (3mg/ml) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 11 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-adenosine-1 -->

## Safety Considerations

- **Conditions flagged as contraindications in the knowledge graph** (not label text): chronic obstructive pulmonary disease, asthma (including intrinsic and allergic), aortic stenosis and other aortic valve disease, hypotensive disorder, acute coronary syndrome, coronary artery disease, atrioventricular block, sick sinus syndrome, respiratory failure, pulmonary emphysema, pericarditis, mitral valve stenosis, pulmonary valve insufficiency, autonomic nervous system disease and Horner syndrome.
  - The AV block and sick sinus syndrome entries are directly relevant to the predicted conduction-disorder indication.
- **Drug Interactions**: 138 interactions were identified. Major interactions include:
  - Cisapride
  - Dolasetron
  - Papaverine

  Moderate interactions include:
  - Famotidine
  - Clarithromycin
  - Granisetron
  - Levofloxacin
  - Ondansetron
  - Palonosetron

  Many of these involve QT-prolonging drugs.

Please refer to the package insert for warnings and label contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction (obsolete bundle branch block) has a very high model score but no trials or literature. Its disease term is outdated, and adenosine's pharmacology suggests it could worsen conduction block. The CPVT prediction is biologically plausible but rests on a single indirect ATP case report. It is better treated as a research question than a development candidate.

**To proceed, the following is needed:**
- Clarification of which current disease concept the obsolete bundle branch block term maps to
- Mechanism of action data for adenosine
- Package insert warnings and contraindications from the India licence holders
- Direct evidence for adenosine (not ATP) in CPVT, such as controlled or prospective studies
- Safety assessment of conduction-block risk and the QT-related interactions

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: adenosine prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=9508caf5-0e3a-4d32-909d-bff7ea40ec30) |
| 2026-12-01 | "Eleven valid single-ingredient licences are registered in total. All are injectable produc" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 11 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

