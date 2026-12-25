---
layout: default
title: Felodipine
parent: Model Prediction Only (L5)
nav_order: 342
evidence_level: L5
indication_count: 5
monitor_inn: "Felodipine"
predicted_indications: ["pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "Braddock syndrome", "chronic pulmonary heart disease"]
last_modified_at: 2026-11-24
description: "Felodipine: predicted new indication Pulmonary hypertension owing to lung disease and/or hypoxia (evidence level L5). Approved use: Hypertension"
---

# Felodipine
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

## Felodipine: From Hypertension to Pulmonary Hypertension Owing to Lung Disease and/or Hypoxia
{: .text-alpha }

## One-Sentence Summary

Felodipine is a dihydropyridine calcium channel blocker, and hypertension is its original use.
The TxGNN model predicts it may be effective for **pulmonary hypertension owing to lung disease and/or hypoxia**,
but there are **no clinical trials** and only **9 publications**, all of them indirect preclinical studies. This is essentially a model prediction with little direct support.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hypertension (relation recorded in the knowledge graph; no indication text appears in the local licence records) |
| Predicted New Indication | Pulmonary hypertension owing to lung disease and/or hypoxia |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for felodipine: "Felodipine is a member of the dihydropyridine class of calcium channel antagonists (calcium channel blockers). It reversibly competes with nitrendipine and/or other calcium channel blockers for dihydropyridine binding sites, blocks voltage-dependent Ca ++ currents in vascular smooth muscle and cultured rabbit atrial cells, and blocks potassium-induced contracture of the rat portal vein." ([DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115), label version 2024-08-07; accessed 2026-11-19.) Felodipine is, however, a known dihydropyridine L-type calcium channel blocker with vasodilatory activity. Its use in hypertension is recorded in the knowledge graph.

In theory, a vasodilator could counter hypoxic pulmonary vasoconstriction, the key mechanism in pulmonary hypertension due to lung disease. This is the basis of the TxGNN prediction.

The link is weak, though. None of the retrieved publications studied the pulmonary vasculature or pulmonary hypertension. They cover hypoxia or anoxia effects in rat kidney tubules, human atrial muscle, cerebral vessels, and neurons. Calcium channel blockers are also generally not recommended for this type of pulmonary hypertension, because they can inhibit hypoxic vasoconstriction and worsen ventilation-perfusion matching and gas exchange. The evidence level is therefore L5, because no cited study directly addresses this disease.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

All studies below are preclinical and concern hypoxia or anoxia in other tissues. None address pulmonary hypertension directly.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8584414](https://pubmed.ncbi.nlm.nih.gov/8584414/) | 1995 | Preclinical (rat proximal tubules) | Pflugers Arch | Felodipine protected rat kidney tubules from hypoxic injury through a calcium-independent mechanism |
| [9431863](https://pubmed.ncbi.nlm.nih.gov/9431863/) | 1997 | Preclinical (human atrial muscle, ex vivo) | Int J Cardiol | Felodipine pretreatment protected atrial muscle from hypoxia-reoxygenation dysfunction |
| [8394565](https://pubmed.ncbi.nlm.nih.gov/8394565/) | 1993 | Preclinical (cultured cells) | Pflugers Arch | L-type calcium channel blockers, including felodipine, affected anoxia-induced rises in intracellular calcium in kidney tubule cells |
| [3961832](https://pubmed.ncbi.nlm.nih.gov/3961832/) | 1986 | Preclinical (rat cerebral blood flow) | Stroke | Dihydropyridines, including felodipine, reduced the anoxia-induced increase in cerebral blood flow |
| [3343292](https://pubmed.ncbi.nlm.nih.gov/3343292/) | 1988 | Preclinical (rat cerebral cortex) | J Cereb Blood Flow Metab | Felodipine and nifedipine suppressed hypoxia-evoked adenosine and inosine release |
| [8110031](https://pubmed.ncbi.nlm.nih.gov/8110031/) | 1993 | Preclinical (animal behaviour) | Arch Int Pharmacodyn Ther | Effects of three calcium channel blockers on passive avoidance in normal and hypoxia-exposed rats |
| [8160846](https://pubmed.ncbi.nlm.nih.gov/8160846/) | 1994 | Preclinical (rat aortic rings) | Am J Physiol | A prior anoxia episode attenuated vasorelaxation on a subsequent anoxia episode |
| [3142891](https://pubmed.ncbi.nlm.nih.gov/3142891/) | 1988 | Preclinical (dog cerebral arteries) | J Cereb Blood Flow Metab | Reoxygenation and calcium-induced contractions were modified by vasodilator agents |
| [9864178](https://pubmed.ncbi.nlm.nih.gov/9864178/) | 1999 | Preclinical (rat polymorphonuclear cells) | Blood | Nitric oxide augmented free radical generation after hypoxia-reoxygenation |

---

<!-- review:begin in-lt-20261225-felodipine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Felodipine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01630655](https://clinicaltrials.gov/study/NCT01630655) | Bioequivalence Study of Torrent Pharmaceuticals Ltd's Felodipine Extended-Release Tablets Under Fasting Condition | Phase 1 | Completed | – | AXIS Clinicals Limited(formerly Trident Life Sciences Ltd.) | – |
| [NCT01630902](https://clinicaltrials.gov/study/NCT01630902) | Bioequivalence Study of Torrent Pharmaceuticals Ltd's Felodipine Extended-Release Tablets Under Fed Condition | Phase 1 | Completed | – | Bio Evaluation Centre, Torrent Pharmaceuticals Ltd. | – |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-felodipine-1 -->

## India Market Information

In the Indian Medicine Dataset, felodipine is recorded as oral tablets (including extended-release tablets). The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records contain no approved indication text.

<!-- review:begin in-lic-20261201s-felodipine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All five licences are valid single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-felodipine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 87278 | Felogard 5mg Tablet ER | Strip of 10 tablet er | Valid |
| 88740 | Felogard 10 Tablet ER | Strip of 10 tablet er | Valid |
| 90866 | Felogard 2.5 Tablet ER | Strip of 10 tablet er | Valid |
| 177359 | Plendil 10mg Tablet | Strip of 10 tablets | Valid |
| 177770 | Plendil 2.5mg Tablet ER | Strip of 10 tablet er | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-felodipine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Felodipine the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablet er | 4 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Strength (first ingredient only, as recorded) | Felodipine (10mg) | 2 |
| Strength (first ingredient only, as recorded) | Felodipine (2.5mg) | 2 |
| Strength (first ingredient only, as recorded) | Felodipine (5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-felodipine-1 -->

## Safety Considerations

- **Contraindications recorded in the knowledge graph (not label text):** kidney disease, liver disease, gallbladder disease, angioedema (including hereditary and acquired forms), neutropenia, agranulocytosis, aortic stenosis, hypotensive disorder, hypertrophic cardiomyopathy, renal artery obstruction, myocardial infarction, coronary artery disease, and atherosclerosis. These should be checked against the actual package insert.
- **Drug Interactions:** 246 interactions were recorded. Examples include one Major interaction (dolasetron) and Moderate interactions with several corticosteroids (hydrocortisone, dexamethasone, betamethasone, budesonide, triamcinolone), cimetidine, clarithromycin, aprepitant, bupropion, morphine, aspirin, and the SGLT2 inhibitors canagliflozin, dapagliflozin, and empagliflozin.

Package insert warnings and contraindications were not available. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on a high model score. There are no clinical trials and no study of felodipine in pulmonary hypertension. The literature is indirect preclinical work, and calcium channel blockers are generally not recommended for pulmonary hypertension due to lung disease because of the risk of worsened gas exchange.

Other predicted indications are no stronger:
- Pulmonary hypertension with unclear multifactorial mechanism, malignant hypertensive renal disease, and Braddock syndrome have no trials or literature (L5).
- Chronic pulmonary heart disease has three older, small, indirect hemodynamic studies, including one in severe COPD (PMID 2838319). None of them shows a clinical outcome benefit, so evidence for this disease also remains at L5 under the rule that requires direct study of the disease itself.

**To proceed, the following is needed:**
- Retrieve the package insert warnings and contraindications (currently a blocking data gap).
- Obtain mechanism of action data.
- Run preclinical studies in pulmonary vascular models of hypoxic pulmonary hypertension.
- Review the safety of worsened gas exchange and ventilation-perfusion mismatch before any clinical study.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Felopdipine (felodipine) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=129c48eb-29f2-462b-ad8a-b3bf1b193115) |
| 2026-12-01 | "All five licences are valid single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

