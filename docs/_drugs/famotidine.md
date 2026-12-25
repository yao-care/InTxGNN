---
layout: default
title: Famotidine
parent: Model Prediction Only (L5)
nav_order: 338
evidence_level: L5
indication_count: 4
last_modified_at: 2026-11-24
monitor_inn: "Famotidine"
predicted_indications: ["duodenal obstruction", "abnormality of glucagon secretion", "multiple endocrine neoplasia", "acne (disease)"]
description: "Famotidine: predicted new indication Duodenal obstruction (evidence level L5). In India: at least 20 listed products"
---

# Famotidine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Famotidine: Duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Famotidine is an H2 receptor antagonist originally used to treat gastric ulcer, duodenal ulcer, gastroesophageal reflux disease, and Zollinger-Ellison syndrome.
Stronger support exists for related ulcer indications such as **peptic ulcer disease** (8 clinical trials, 20 publications), but this largely overlaps famotidine's approved uses and is not true repurposing.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Duodenal obstruction |
| TxGNN Prediction Score | 0.9999 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for famotidine: "Famotidine is a competitive inhibitor of histamine-2 (H2) receptors. The primary clinically important pharmacologic activity of famotidine is inhibition of gastric secretion. Both the acid concentration and volume of gastric secretion are suppressed by famotidine, while changes in pepsin secretion are proportional to volume output." ([DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def), label version 2024-06-01; accessed 2026-11-19.) Based on known pharmacology, famotidine is a selective histamine H2 receptor antagonist. It reduces basal and stimulated gastric acid secretion, which is the basis for its use in ulcer healing and reflux disease.

Duodenogastric reflux is driven mainly by bile and duodenal contents flowing back into the stomach. Acid suppression may lessen mucosal injury from refluxed material, but it does not address the cause, so any benefit would be indirect. The two available publications are a cohort study of famotidine's effect on gastroesophageal and duodeno-gastro-esophageal reflux in critically ill patients (2003) and a Russian-language report of famotidine 20 mg twice daily in early gastroduodenal reflux disease (2004). Both are small or old.

The other predictions fall into three groups:
- **Overlap with approved uses:** Peptic ulcer disease (L1, 8 trials) and active peptic ulcer disease (L1, includes randomized placebo-controlled and comparative trials) are on-label acid-related conditions.
- **Plausible but weakly supported:** Gastrojejunal ulcer, gastroduodenitis, and peptic ulcer perforation (all L3) rest on acid-dependence, but PPIs appear to be the preferred standard.
- **Unsupported:** Duodenal obstruction, abnormality of glucagon secretion, and acne have no plausible direct mechanism or no data. Multiple endocrine neoplasia has only one indirect 1986 review.

---

## Clinical Trial Evidence

Currently no related clinical trials registered for duodenogastric reflux.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT01180179](https://clinicaltrials.gov/study/NCT01180179) | Phase 4 | Completed | 228 | Lansoprazole vs famotidine for preventing recurrent idiopathic gastroduodenal ulcer bleeding |
| [NCT00843063](https://clinicaltrials.gov/study/NCT00843063) | Phase 4 | Completed | 161 | High-dose famotidine vs pantoprazole for preventing recurrent aspirin-induced ulcer/erosion; famotidine was inferior |
| [NCT02418312](https://clinicaltrials.gov/study/NCT02418312) | N/A | Completed | 228 | H2 receptor antagonist for preventing thienopyridine-related peptic ulcer |
| [NCT02551744](https://clinicaltrials.gov/study/NCT02551744) | N/A | Completed | 101 | Pantoprazole vs famotidine for preventing recurrent ulcers in thienopyridine users |
| [NCT00229424](https://clinicaltrials.gov/study/NCT00229424) | Phase 3 | Completed | 325 | Lafutidine vs placebo and famotidine in mild reflux oesophagitis |
| [NCT03667703](https://clinicaltrials.gov/study/NCT03667703) | Phase 4 | Completed | 70 | Stress ulcer prophylaxis vs placebo in critically ill infants with congenital heart disease |
| [NCT00557349](https://clinicaltrials.gov/study/NCT00557349) | Phase 4 | Completed | 40 | Zegerid vs famotidine for preventing anastomotic ulcers after gastric bypass |
| [NCT00839488](https://clinicaltrials.gov/study/NCT00839488) | Phase 4 | Terminated | 6 | IV pantoprazole vs famotidine for stress ulcer prophylaxis after major abdominal surgery; underpowered |

---

## Literature Evidence

Publications directly related to duodenogastric reflux:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [12532466](https://pubmed.ncbi.nlm.nih.gov/12532466/) | 2003 | Cohort/Clinical study | World J Gastroenterol | Effect of famotidine on gastroesophageal and duodeno-gastro-esophageal reflux in critically ill patients |
| [16259441](https://pubmed.ncbi.nlm.nih.gov/16259441/) | 2004 | Clinical study (non-English) | Eksp Klin Gastroenterol | Famotidine 20 mg twice daily in early-stage gastroduodenal reflux disease |

Selected supporting literature from the related peptic ulcer predictions:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2877912](https://pubmed.ncbi.nlm.nih.gov/2877912/) | 1987 | RCT | Gastroenterology | Placebo-controlled; nocturnal vs twice-daily famotidine in active duodenal ulcer (n=384) |
| [2570005](https://pubmed.ncbi.nlm.nih.gov/2570005/) | 1989 | RCT | Digestion | Famotidine vs cimetidine in active duodenal ulcer (n=119) |
| [2877570](https://pubmed.ncbi.nlm.nih.gov/2877570/) | 1986 | Multicenter randomized study | Am J Med | Famotidine vs ranitidine in active duodenal ulcer (n=1,031) |
| [19837071](https://pubmed.ncbi.nlm.nih.gov/19837071/) | 2010 | RCT | Gastroenterology | Famotidine inferior to pantoprazole in preventing recurrence of aspirin-related ulcers or erosions |
| [31229990](https://pubmed.ncbi.nlm.nih.gov/31229990/) | 2020 | RCT | Gut | Lansoprazole vs famotidine for preventing recurrent idiopathic ulcer bleeding |
| [22186979](https://pubmed.ncbi.nlm.nih.gov/22186979/) | 2012 | RCT | Am J Gastroenterol | Ibuprofen/high-dose famotidine single tablet reduced gastric and duodenal ulcers vs ibuprofen alone |
| [41405382](https://pubmed.ncbi.nlm.nih.gov/41405382/) | 2026 | Systematic review/Meta-analysis | Crit Care Med | H2RAs vs PPIs for stress ulcer prophylaxis in septic shock |
| [2573505](https://pubmed.ncbi.nlm.nih.gov/2573505/) | 1989 | Review | Drugs | Updated review of famotidine pharmacology and therapeutic use in peptic ulcer disease |

---

<!-- review:begin in-lt-20261225-famotidine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Famotidine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01079065](https://clinicaltrials.gov/study/NCT01079065) | A Relative Bioavailability Study of 20 mg Famotidine Tablets Under Fasting Condition | N/A | Completed | 32 | Ranbaxy Clinical Pharmacology Unit, Ranbaxy Laboratories Limited | 2007-11 – 2007-12 |
| [NCT01079052](https://clinicaltrials.gov/study/NCT01079052) | A Relative Bioavailability Study of 20 mg Famotidine Tablets Under Fed Condition | N/A | Completed | 24 | Ranbaxy Clinical Pharmacology Unit, Ranbaxy Laboratories Limited | 2007-11 – 2007-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-famotidine-1 -->

## India Market Information

The recorded famotidine products are oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records contain no approved-indication text.

<!-- review:begin in-lic-20261124c-famotidine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Famotidine has 20 valid single-ingredient registrations, all oral tablets." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-famotidine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 2412 | Acicon 40mg Tablet | Strip of 14 tablets | Valid |
| 82111 | Emetec Spas 20mg/10mg Tablet | Strip of 10 tablets | Valid |
| 84369 | Famonext 40mg Tablet | Strip of 14 tablets | Valid |
| 84376 | Famonext 20 Tablet | Strip of 14 tablets | Valid |
| 84383 | Famogreat 40mg Tablet | Strip of 14 tablets | Valid |
| 84449 | FM 40mg Tablet | Strip of 14 tablets | Valid |
| 85604 | Fam 20mg Tablet | Strip of 14 tablets | Valid |
| 85784 | Famodil 20mg Tablet | Strip of 14 tablets | Valid |
| 86066 | Fadine 20mg Tablet | Strip of 14 tablets | Valid |
| 87435 | Famonit 20mg Tablet | Strip of 14 tablets | Valid |
| 87846 | Famot 40mg Tablet | Strip of 10 tablets | Valid |
| 87849 | Famodil 40mg Tablet | Strip of 14 tablets | Valid |
| 89471 | Famofast 20mg Tablet | Strip of 14 tablets | Valid |
| 90455 | Famopril 20mg Tablet | Strip of 10 tablets | Valid |
| 90555 | Famdo 40mg Tablet | Strip of 14 tablets | Valid |
| 93748 | Fagene 20mg Tablet | Strip of 10 tablets | Valid |
| 94049 | Famomeg 40mg Tablet | Strip of 14 tablets | Valid |
| 127423 | Litz 40mg Tablet | Strip of 10 tablets | Valid |
| 153492 | Nocid 20mg Tablet | Strip of 10 tablets | Valid |
| 177154 | Peptac 40mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-famotidine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Famotidine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 14 tablets | 13 |
| Pack and dosage form | strip of 10 tablets | 7 |
| Strength (first ingredient only, as recorded) | Famotidine (40mg) | 10 |
| Strength (first ingredient only, as recorded) | Famotidine (20mg) | 10 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-famotidine-1 -->

## Safety Considerations

- These need verification against the package insert.
- **Drug Interactions:** 639 interactions were found. Most listed are Moderate, for example abiraterone, acalabrutinib, tramadol, amiodarone, amitriptyline, aripiprazole, and aminophylline. Alendronic acid and aluminum hydroxide are Minor.
- **Literature-noted cautions:** Renal dose adjustment is needed, and CNS adverse effects such as delirium have been reported (case report, [11573854](https://pubmed.ncbi.nlm.nih.gov/11573854/)), especially in the elderly.

Please also refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Famotidine acts on acid, whereas this condition is bile-driven, so benefit would be indirect. The L1 evidence applies to peptic ulcer disease, which overlaps famotidine's approved uses and is not true repurposing. In that setting famotidine was inferior to PPIs for preventing aspirin-related ulcer recurrence.

**To proceed, the following is needed:**
- A prospective, controlled study of famotidine in duodenogastric reflux, with bile-reflux endpoints
- Detailed mechanism-of-action data
- Package insert warnings and contraindications from the India regulator
- A comparison against PPIs, and a dosing plan covering renal impairment and elderly patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Pepcid (famotidine) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a06502d9-7903-4f37-833e-e5763d502def) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

