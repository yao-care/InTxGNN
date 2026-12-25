---
layout: default
title: Pantoprazole
parent: Model Prediction Only (L5)
nav_order: 642
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-24
monitor_inn: "Pantoprazole"
predicted_indications: ["duodenal obstruction"]
description: "Pantoprazole: predicted new indication Duodenal obstruction (evidence level L5). In India: at least 20 listed products"
---

# Pantoprazole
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

## Pantoprazole: Duodenal obstruction
{: .text-alpha }

## One-Sentence Summary

Pantoprazole is a proton pump inhibitor originally used for acid-related conditions such as peptic ulcer disease, gastroesophageal reflux disease, esophagitis and Zollinger-Ellison syndrome.
Evidence for this prediction includes **1 completed Phase 3 trial** directly linked to the indication, **18 publications**, and additional Phase 3 and 4 trials in related ulcer settings.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Duodenal obstruction |
| TxGNN Prediction Score | 0.9921 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

Pantoprazole irreversibly inhibits the gastric H+/K+ ATPase (the proton pump) in parietal cells. This suppresses acid secretion and allows ulcers to heal. This description therefore draws on general pharmacology and the cited reviews. According to the Mechanism of Action section of the US FDA-approved prescribing information for pantoprazole: "Pantoprazole is a PPI that suppresses the final step in gastric acid production by covalently binding to the (H +, K + )-ATPase enzyme system at the secretory surface of the gastric parietal cell. This effect leads to inhibition of both basal and stimulated gastric acid secretion irrespective of the stimulus." ([DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b), label version 2026-11-06; accessed 2026-11-19.)

Peptic ulcers are acid-mediated, and peptic ulcer disease is already among pantoprazole's original indications. Because the use is already established, this evaluation is mostly a confirmation of existing evidence. It does not identify a new therapeutic opportunity.

Other predicted indications are less well supported:

- **Gastrojejunal ulcer:** mechanistically plausible, but no trials are registered and the literature is general PPI material (evidence level L4).
- **Peptic ulcer perforation:** limited to a small clinical study of pantoprazole plus perforation repair and non-operative management series (L3).
- **Duodenogastric reflux:** only partial mechanistic fit, because pantoprazole does not directly prevent bile reflux (L3).
- **Duodenal obstruction:** no clear rationale; this is a mechanical condition and the score likely reflects network proximity to duodenal ulcer (L5, Hold).
- **Duodenal ulcer:** an established on-label use with strong evidence (L1).

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02084420](https://clinicaltrials.gov/study/NCT02084420) | Phase 3 | Completed | 323 | Ilaprazole vs pantoprazole triple therapy for 7 days for H. pylori eradication in gastric and/or duodenal ulcer patients (multicentre, randomized, double-blind) |

Further trials in related ulcer settings were found under the duodenal ulcer prediction:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00374101](https://clinicaltrials.gov/study/NCT00374101) | Phase 3 | Completed | 450 | High vs standard dose PPI after endoscopic therapy for bleeding peptic ulcers; high dose was not better |
| [NCT00843063](https://clinicaltrials.gov/study/NCT00843063) | Phase 4 | Completed | 161 | Famotidine vs pantoprazole to prevent recurrent aspirin-induced ulcer or erosion |
| [NCT02551744](https://clinicaltrials.gov/study/NCT02551744) | Not applicable | Completed | 101 | Pantoprazole vs famotidine to prevent recurrent ulcers in thienopyridine users |
| [NCT02467621](https://clinicaltrials.gov/study/NCT02467621) | Phase 4 | Completed | 3350 | Stress ulcer prophylaxis with a PPI in the ICU (SUP-ICU) |
| [NCT00261300](https://clinicaltrials.gov/study/NCT00261300) | Phase 3 | Completed | 100 | Long-term pantoprazole in chronic acid-peptic complaints |
| [NCT00001191](https://clinicaltrials.gov/study/NCT00001191) | Phase 2 | Completed | Not reported | Oral omeprazole and IV pantoprazole in gastric acid hypersecretion (Zollinger-Ellison syndrome) |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38384180](https://pubmed.ncbi.nlm.nih.gov/38384180/) | 2024 | RCT | Gut and Liver | Tegoprazan (a potassium-competitive acid blocker) vs active control for endoscopic resection-induced artificial ulcers |
| [38345252](https://pubmed.ncbi.nlm.nih.gov/38345252/) | 2024 | Systematic review / network meta-analysis | Am J Gastroenterol | P-CAB vs PPI for healing grade C/D esophagitis |
| [19938880](https://pubmed.ncbi.nlm.nih.gov/19938880/) | 2009 | Review | Clin Drug Investig | Pantoprazole irreversibly binds the proton pump, with a long duration of action and few identified drug interactions |
| [21534455](https://pubmed.ncbi.nlm.nih.gov/21534455/) | 2011 | Review | Med Arh | PPIs in GERD management; healing correlates with intragastric pH above 3.5 |
| [10450061](https://pubmed.ncbi.nlm.nih.gov/10450061/) | 1999 | Review | Pharmacology | Different PPIs show similar dose-response relationships at the same milligram dose |
| [16961157](https://pubmed.ncbi.nlm.nih.gov/16961157/) | 2006 | Review | Int J Clin Pharmacol Ther | Impact of CYP2C19 polymorphism on PPI action |
| [10638560](https://pubmed.ncbi.nlm.nih.gov/10638560/) | 2000 | Comparative study | Am J Gastroenterol | Pantoprazole vs ranitidine in duodenal ulcer, multicentre study in Brazil |
| [15244210](https://pubmed.ncbi.nlm.nih.gov/15244210/) | 2003 | Comparative study | Hepatogastroenterology | Lansoprazole vs pantoprazole in active duodenal ulcer and H. pylori eradication |
| [38652367](https://pubmed.ncbi.nlm.nih.gov/38652367/) | 2024 | Preclinical (rat) | Inflammopharmacology | Pantoprazole combined with mesenchymal stem cells in experimental gastric ulcer |
| [26439477](https://pubmed.ncbi.nlm.nih.gov/26439477/) | 2016 | Preclinical (rat) | J Nat Med | Crocin against indomethacin-induced gastric lesions, with pantoprazole as a comparator |

Duodenal ulcer literature also includes several older comparative trials, including [7569755](https://pubmed.ncbi.nlm.nih.gov/7569755/) (pantoprazole vs ranitidine, RCT, 1995) and [8180294](https://pubmed.ncbi.nlm.nih.gov/8180294/) (pooled analysis showing significantly better duodenal ulcer healing with pantoprazole 40 mg than ranitidine 300 mg at 2 and 4 weeks).

<!-- review:begin in-lt-20261225-pantoprazole-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Pantoprazole is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01214408](https://clinicaltrials.gov/study/NCT01214408) | Effect of Digene Total (Buffered Pantoprazole) on 24 Hour Gastric Potential Hydrogen (pH) in Patients From Acid Peptic Disorder After Single and Repea… | Phase 4 | Completed | 47 | Site Reference ID/Investigator# 42043 | 2011-03 – 2011-07 |
| [NCT00312806](https://clinicaltrials.gov/study/NCT00312806) | Effect of Pantoprazole on the Symptoms of Acid Reflux Disease in Adult Patients (BY1023/M3-341) | Phase 3 | Completed | 2000 | Altana Pharma/Nycomed | 2006-05 – 2007-07 |
| [NCT04821310](https://clinicaltrials.gov/study/NCT04821310) | Protonix Treatment of Maintenance of Healing in Pediatric Participants Aged 1-11 Years and 12-17 Years | Phase 2 | Terminated | 43 | SR Kalla Memorial Gastro & General Hospital · Medical college and Hospital | 2022-01-13 – 2025-12-16 |
| [NCT04697641](https://clinicaltrials.gov/study/NCT04697641) | Helicobacter Pylori Eradication in Functional Dyspepsia | N/A | Completed | 202 | Department of Gastroenterology & Hepatology, Sir Ganga Ram Hospital | 2017-09-01 – 2019-05-31 |
| [NCT01654705](https://clinicaltrials.gov/study/NCT01654705) | Bioequivalence Study of Pantoprazole Sodium 40 mg Delayed Release Tablets Fasting Study | N/A | Completed | 80 | Clinical Pharmacology Unit, Ranbaxy Laboratories Limited | 2009-09 – 2009-12 |
| [NCT01283932](https://clinicaltrials.gov/study/NCT01283932) | Bioequivalence Study of Pantoprazole Sodium DR Tablets 40 mg of Dr. Reddy's Laboratories Limited Under Fed Condition | Phase 1 | Completed | 52 | VimtaLabsLtd. | 2004-10 – 2004-12 |
| [NCT01283919](https://clinicaltrials.gov/study/NCT01283919) | Bioequivalence Study of Pantoprazole Sodium DR Tablets 40 mg of Dr. Reddy's Laboratories Limited Under Fasting Condition | Phase 1 | Completed | 42 | VimtaLabsLtd. | 2004-10 – 2004-12 |
| [NCT01654718](https://clinicaltrials.gov/study/NCT01654718) | Bioequivalence Study of Pantoprazole Sodium 40 mg Delayed Release Tablets Fed Study | N/A | Completed | 40 | Clinical Pharmacology Unit, Ranbaxy Laboratories Limited | 2008-10 – 2009-11 |
| [NCT01847404](https://clinicaltrials.gov/study/NCT01847404) | Comparative Bioavailability Study of Two Test Products of Fixed Dose Combination Capsule of ASA (Acetylsalicylic Acid) and Pantoprazole (Each Capsule… | Phase 1 | Completed | 24 | GSK Investigational Site | 2013-05-14 – 2013-06-28 |
| [NCT01847417](https://clinicaltrials.gov/study/NCT01847417) | Comparative Bioavailability Study of Two Test Products of Fixed Dose Combination Capsule of Acetylsalicylic Acid (ASA) and Pantoprazole (Each Capsule… | Phase 1 | Completed | 24 | GSK Investigational Site | 2013-05-16 – 2013-07-01 |
| [NCT01418417](https://clinicaltrials.gov/study/NCT01418417) | Bioequivalence Study of Torrent Pharmaceutical Limited's Pantoprazole Sodium 40 mg Delayed Release Tablets Under Fasting Conditions | Phase 1 | Completed | – | Lotus Labs Pvt. Ltd. | – |
| [NCT01418443](https://clinicaltrials.gov/study/NCT01418443) | Bioequivalence Study of Torrent Pharmaceutical Limited's Pantoprazole Sodium 40 mg Delayed Release Tablets Under Fed Conditions | Phase 1 | Completed | – | Lotus Labs Pvt. Ltd. | – |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 12 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-pantoprazole-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 19608 | Adicid 40mg Injection | Vial of 1 Injection | Valid |
| 24982 | Adlepan-IV Injection | Vial of 1 Injection | Valid |
| 82931 | Ezpan 40mg Injection | Vial of 1 Injection | Valid |
| 87587 | Fenpan 40 Tablet | Strip of 10 tablets | Valid |
| 96957 | Gempan 40mg Tablet | Strip of 10 tablets | Valid |
| 99566 | Gastronov 40mg Tablet | Strip of 10 tablets | Valid |
| 105521 | Hipan 40 Tablet | Strip of 10 tablets | Valid |
| 119013 | Kanzole 40 Injection | Vial of 1 Injection | Valid |
| 133151 | Liteprazole 40mg Injection | Vial of 1 Injection | Valid |
| 158923 | Nikzole 40 Tablet | Strip of 10 tablets | Valid |
| 172556 | Onyacid-IV Injection | Vial of 1 Injection | Valid |
| 173922 | Pantocid IV Injection | Vial of 1 Injection | Valid |
| 174002 | Pantocid 80 Dual-Release Tablet | Strip of 15 tablets | Valid |
| 174408 | PD Pan 40mg Injection | Vial of 1 Injection | Valid |
| 174800 | Pantogen 40mg Tablet | Strip of 10 tablets | Valid |
| 175021 | Proton 40mg Tablet | Strip of 10 tablets | Valid |
| 178752 | Panwatch 40mg Tablet | Strip of 10 tablets | Valid |
| 181825 | Pantox 40mg Injection | Vial of 1 Injection | Valid |
| 192620 | Rosa-Pan Tablet | Strip of 10 tablets | Valid |
| 242754 | Weltop Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Both injectable and oral tablet forms are marketed.

<!-- review:begin in-lic-20261201p-pantoprazole-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 licences are valid single-ingredient products, and none are cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-pantoprazole-1 -->

<!-- review:begin in-lf-20261225-pantoprazole-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Pantoprazole the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 10 |
| Pack and dosage form | strip of 10 tablets | 9 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Strength (first ingredient only, as recorded) | Pantoprazole (40mg) | 19 |
| Strength (first ingredient only, as recorded) | Pantoprazole (80mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-pantoprazole-1 -->

## Safety Considerations

- **Drug interactions:** 597 interactions were identified. Examples:
  - Major: acalabrutinib, atazanavir.
  - Moderate: hydrochlorothiazide, atorvastatin, bosutinib, fenofibrate, alpelisib, apalutamide, amphotericin B, amikacin, bumetanide.
  - Minor: acetylsalicylic acid, cyanocobalamin, axitinib, bortezomib.

Please refer to the package insert for warnings and other safety information.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Active peptic ulcer disease is an established use of pantoprazole. It is supported by a completed Phase 3 randomized trial, other ulcer-related trials, and comparative studies showing faster healing than ranitidine. Because this is on-label use, the decision is about confirming and documenting existing evidence, not pursuing a new indication.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian licences, as the approved-indication text is currently blank
- Detailed mechanism-of-action data
- Verification of the comparator and population for NCT02084420, since its title is truncated
- A review of the major drug interactions (e.g., atazanavir, acalabrutinib), and of the bone-health and vitamin B12 / pernicious anemia associations for long-term use
- Other predicted indications (gastrojejunal ulcer, peptic ulcer perforation, duodenogastric reflux) are research questions needing dedicated clinical evidence; duodenal obstruction should be held

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data was not available in the data compiled for this report. This description therefore draws on general pharmacology and the cited reviews" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Protonix I.V. (pantoprazole sodium) prescribing information, Cardinal Health 107, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3cde88e6-28f2-4cbe-8c3f-770b05cc0e1b) |
| 2026-12-01 | "All 20 licences are valid single-ingredient products, and none are cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

