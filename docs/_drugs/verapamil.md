---
layout: default
title: Verapamil
parent: Model Prediction Only (L5)
nav_order: 886
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Verapamil"
predicted_indications: ["obsolete bundle branch block", "malignant hypertensive renal disease", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "Braddock syndrome", "periodic paralysis with transient compartment-like syndrome"]
description: "Verapamil: predicted new indication Obsolete bundle branch block (evidence level L5). In India: 17 listed products (17 not discontinued)"
---

# Verapamil
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **6** 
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

## Verapamil: Obsolete bundle branch block
{: .text-alpha }

## One-Sentence Summary

Verapamil is a calcium channel blocker, originally used for hypertension, atrial fibrillation, acute coronary syndrome, Prinzmetal angina and ventricular tachycardia.
The TxGNN model's top-ranked prediction is **obsolete bundle branch block**, but there are **0 clinical trials** and **0 publications** supporting it. The prediction rests on the model alone and is probably a TxGNN model (deep learning) artifact.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Obsolete bundle branch block |
| TxGNN Prediction Score | 0.9962 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (17 of 17) – CDSCO approval status is not included in this data |
| Number of Listed Products | 17 (valid: 17) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for verapamil: "Angina: The precise mechanism of action of verapamil hydrochloride as an antianginal agent remains to be fully determined, but includes the following two mechanisms: 1. Relaxation and prevention of coronary artery spasm: Verapamil hydrochloride dilates the main coronary arteries and coronary arterioles, both in normal and ischemic regions, and is a potent inhibitor of coronary artery spasm, whether spontaneous or ergonovine-induced." ([DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c), label version 2026-10-30; accessed 2026-11-19.) Verapamil is a well-known L-type calcium channel blocker. It slows conduction through the atrioventricular (AV) node and relaxes vascular smooth muscle, which explains its use in hypertension, angina and supraventricular arrhythmias.

For the top prediction (obsolete bundle branch block, 0.9962), this mechanism does **not** offer a therapeutic rationale. Slowing AV conduction is not a treatment for bundle branch block and may worsen conduction disease. The disease term is also marked as obsolete. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions are somewhat more plausible mechanistically but equally unsupported by direct evidence:

| Rank | Predicted Indication | Score | Evidence Level | Comment |
|------|------|------|------|------|
| 3 | Malignant hypertensive renal disease | 0.9927 | L5 | Plausible blood pressure effect; no specific data |
| 4 | Pulmonary hypertension owing to lung disease and/or hypoxia | 0.9926 | L5 | Only indirect preclinical data; calcium channel blockers may impair hypoxic pulmonary vasoconstriction and gas exchange |
| 5 | Pulmonary hypertension with unclear multifactorial mechanism | 0.9926 | L5 | Calcium channel blockers are used only in the small vasoreactive subset, and verapamil is generally avoided because of negative inotropy |
| 6 | Braddock syndrome | 0.9915 | L5 | No identifiable mechanistic rationale |
| 7 | Periodic paralysis with transient compartment-like syndrome | 0.9908 | L5 | Speculative channelopathy link only |

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

For the top-ranked prediction (obsolete bundle branch block), currently no related literature is available.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22147655](https://pubmed.ncbi.nlm.nih.gov/22147655/) | 2012 | Review | Hormone and Metabolic Research | Factors affecting the aldosterone/renin ratio; malignant or renovascular hypertension and some antihypertensives can cause false-negative screening for primary aldosteronism |
| [10224210](https://pubmed.ncbi.nlm.nih.gov/10224210/) | 1999 | Case report | Pediatrics | Solitary renal myofibromatosis described as a previously unreported cause of renovascular hypertension in infants |

For the fourth-ranked prediction (pulmonary hypertension due to lung disease/hypoxia), the retrieved papers are mostly preclinical or off-topic. The most relevant are:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9440591](https://pubmed.ncbi.nlm.nih.gov/9440591/) | 1998 | Review | Chest | Multifocal atrial tachycardia in patients with severe illness, mostly COPD; tangential to the predicted indication |
| [1353873](https://pubmed.ncbi.nlm.nih.gov/1353873/) | 1992 | Review | Pathologie-biologie | Calcium channel blockers (including verapamil) for migraine prevention; efficacy not firmly demonstrated; off-topic |
| [24977753](https://pubmed.ncbi.nlm.nih.gov/24977753/) | 2014 | Preclinical | J Trauma Acute Care Surg | Verapamil helped preserve cytoskeletal function in an in vitro intestinal model of hypoxia-reoxygenation |
| [21962069](https://pubmed.ncbi.nlm.nih.gov/21962069/) | 2011 | Preclinical | High Alt Med Biol | Long-term hypoxia and L-type calcium channels in sheep pulmonary artery contractility |
| [9768801](https://pubmed.ncbi.nlm.nih.gov/9768801/) | 1998 | Preclinical | Anesth Analg | Ketamine-induced pulmonary vasodilation in isolated rat lung is partly mediated by L-type calcium channels (verapamil used as a tool) |
| [2429105](https://pubmed.ncbi.nlm.nih.gov/2429105/) | 1986 | Review | J Cardiovasc Pharmacol | Physiological mechanisms of ventricular hypertrophy |

## India Market Information

In the Indian Medicine Dataset, verapamil is recorded as oral tablets (including sustained-release tablets) and injections. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved-indication text is not recorded for any of them.

<!-- review:begin in-lic-20261201s-verapamil-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Verapamil has 17 valid single-ingredient registrations and no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-verapamil-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 34075 | Calaptin 40 Tablet | Strip of 30 tablets | Valid |
| 34265 | Calaptin 120 SR Tablet | Strip of 15 Tablet pr | Valid |
| 35103 | Calaptin 80 Tablet | Strip of 10 tablets | Valid |
| 36222 | Calaptin 80 Tablet | Strip of 30 tablets | Valid |
| 37262 | Calaptin 240 SR Tablet | Strip of 15 Tablet pr | Valid |
| 42390 | Celovera 2.5mg/ml Injection | Vial of 2 ml Injection | Valid |
| 233892 | Vpl 5mg Injection | Vial of 2 ml Injection | Valid |
| 235786 | Veramil 40mg Tablet | Strip of 10 tablets | Valid |
| 235803 | Vasopten 40mg Tablet | Strip of 10 tablets | Valid |
| 235880 | Veramil 80mg Tablet | Strip of 10 tablets | Valid |
| 236086 | Vpl 2.5mg Injection | Vial of 2 ml Injection | Valid |
| 236648 | Vasopten 80mg Tablet | Strip of 10 tablets | Valid |
| 237423 | Verpitos 40mg Tablet | Strip of 10 tablets | Valid |
| 237647 | Verap 40mg Tablet | Strip of 10 tablets | Valid |
| 239131 | Vasopten 120mg Tablet | Strip of 10 tablets | Valid |
| 239678 | Verpitos 80mg Tablet | Strip of 10 tablets | Valid |
| 239705 | Verap 80mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

Both oral and injectable forms are marketed.

<!-- review:begin in-lf-20261225-verapamil-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Verapamil the data hold 17 product entries; entries not marked as discontinued: 17; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 10 |
| Pack and dosage form | vial of 2 ml Injection | 3 |
| Pack and dosage form | strip of 30 tablets | 2 |
| Pack and dosage form | strip of 15 Tablet pr | 2 |
| Strength (first ingredient only, as recorded) | Verapamil (80mg) | 6 |
| Strength (first ingredient only, as recorded) | Verapamil (40mg) | 5 |
| Strength (first ingredient only, as recorded) | Verapamil (120mg) | 2 |
| Strength (first ingredient only, as recorded) | Verapamil (5mg) | 1 |
| Strength (first ingredient only, as recorded) | Verapamil (2.5mg) | 1 |
| Strength (first ingredient only, as recorded) | Verapamil (240mg) | 1 |
| Strength (first ingredient only, as recorded) | Other items: 1 | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 17 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-verapamil-1 -->

## Safety Considerations

**Contraindications flagged by the knowledge graph** (drug-disease links, not label text):
- Cardiac: heart failure, atrioventricular block, aortic stenosis and other aortic valve disease, hypertrophic cardiomyopathy, hypotensive disorder, ventricular tachycardia (including catecholaminergic and infantile forms)
- Neuromuscular: myasthenia gravis and other neuromuscular junction disease
- Hepatic, renal and other: liver disease, kidney disease, renal artery obstruction, gallbladder disease, pyoureter
- Haematological: neutropenia, agranulocytosis
- Immune and tissue: angioedema (several forms, including hereditary), connective tissue, bone and cartilage disease

Atrioventricular block and heart failure are especially relevant to the top prediction, because verapamil could worsen conduction disease.

**Drug Interactions:** 328 interactions were identified. Examples from the retrieved list:
- **Major:** Loperamide
- **Moderate:** Clarithromycin, Cimetidine, Bupropion, Aprepitant, Metformin, Canagliflozin, Acetylsalicylic acid, several corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), and several calcium salts
- **Minor:** Morphine

Package insert warnings and contraindications could not be retrieved. Please refer to the package insert for label safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
All seven predictions are supported by model scores only, with no clinical trials and no direct literature. The top prediction (obsolete bundle branch block) is mechanistically implausible and carries a safety concern. Verapamil is also contraindicated in atrioventricular block and heart failure. The pulmonary hypertension predictions carry safety concerns of their own.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian regulator (a blocking gap for safety screening)
- Mechanism-of-action data from DrugBank
- Review of the hypertension-related predictions (ranks 2 and 3) against existing hypertension use. They overlap with the approved indication and may add little new value.
- Targeted literature and trial searches for any prediction that moves forward
- A safety assessment for conduction disease and pulmonary hypertension before further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: verapamil hydrochloride prescribing information, Preferred Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c7a54ee0-80c0-4c7e-a6a3-cb60142f860c) |
| 2026-12-01 | "Verapamil has 17 valid single-ingredient registrations and no cancelled ones." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 17 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

