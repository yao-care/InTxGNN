---
layout: default
title: Misoprostol
parent: Model Prediction Only (L5)
nav_order: 560
evidence_level: L5
indication_count: 2
last_modified_at: 2026-11-24
description: "Misoprostol: predicted new indication Amenorrhea (disease) (evidence level L5). Approved use: Not stated in the available India registration records"
monitor_inn: "Misoprostol"
predicted_indications: ["amenorrhea (disease)", "atypical coarctation of aorta"]
---

# Misoprostol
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

## Misoprostol: From Obstetric/Gastric Use to Amenorrhea (Predicted)
{: .text-alpha }

## One-Sentence Summary

Misoprostol is a prostaglandin E1 analog listed in the Indian Medicine Dataset as tablets. The TxGNN model predicts it may be relevant to **amenorrhea**, but there are **0 registered clinical trials** and only **7 publications**, which mostly describe pregnancy termination rather than treatment of amenorrhea. The prediction is a computational hypothesis with weak direct support.

<!-- review:begin in-lic-20261201p-misoprostol-2 -->

> **Review correction (2026-12-01)**: Originally stated: "Misoprostol is a prostaglandin E1 analog marketed in India as 20 single-ingredient tablet registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-misoprostol-2 -->

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the available India registration records |
| Predicted New Indication | Amenorrhea (disease) |
| TxGNN Prediction Score | 0.9964 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for diclofenac sodium and misoprostol (a combination product containing misoprostol): "Misoprostol Misoprostol is a synthetic PGE1 analog with gastric antisecretory and mucosal protective properties. Misoprostol can increase bicarbonate and mucus production, but it has been shown at doses 200 mcg and above that are also antisecretory." ([DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3), label version 2026-08-31; accessed 2026-11-19.) Based on known information, misoprostol is a prostaglandin E1 analog that induces uterine contraction and cervical ripening. Its established uses are in pregnancy termination, missed abortion and uterine evacuation.

The retrieved literature concerns misoprostol, usually combined with mifepristone, for early medical abortion and prevention of unintended pregnancy. In those studies "amenorrhea" is only an inclusion criterion (gestation of ≤35 days of amenorrhea), and the outcome is restored menses or termination of pregnancy. None of it shows that misoprostol treats amenorrhea as a disease.

The high TxGNN score most likely reflects network proximity to reproductive and menstrual disorders, not direct therapeutic evidence. A plausible link exists only in narrow contexts, such as retained products of conception or intrauterine pathology. No evidence supports a general amenorrhea indication.

A second prediction, atypical coarctation of aorta (score 0.9930), has no trials or literature at all. Prostaglandin E1 analogs such as alprostadil keep the ductus arteriosus open, which is a conceptual link. However, misoprostol is an oral, uterine-acting drug with no established role there, and it carries teratogenic risk. This is a hypothesis only.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [27678099](https://pubmed.ncbi.nlm.nih.gov/27678099/) | 2017 | RCT | Reprod Sci | 744 women with amenorrhea ≤35 days compared hospital vs self-administered misoprostol after low-dose mifepristone for ultra-early medical abortion |
| [25394644](https://pubmed.ncbi.nlm.nih.gov/25394644/) | 2015 | RCT (dose-ranging) | Reprod Sci | 2,500 women with ultra-early pregnancy received mifepristone 50–150 mg plus misoprostol 200 µg; the endpoint was complete abortion |
| [26405260](https://pubmed.ncbi.nlm.nih.gov/26405260/) | 2015 | Cohort | Hum Reprod | Low-dose mifepristone plus misoprostol before expected menstruation to prevent unintended pregnancy |
| [29974571](https://pubmed.ncbi.nlm.nih.gov/29974571/) | 2018 | Study on self-administered regimen | J Obstet Gynaecol Res | Safety and efficacy of self-administered misoprostol with low-dose mifepristone for early pregnancy termination |
| [1486304](https://pubmed.ncbi.nlm.nih.gov/1486304/) | 1992 | Review | BMJ | Medical management of missed abortion and anembryonic pregnancy |
| [26001691](https://pubmed.ncbi.nlm.nih.gov/26001691/) | 2015 | Review | J Obstet Gynaecol Can | Endometrial ablation for abnormal uterine bleeding (not specific to misoprostol) |
| [37113350](https://pubmed.ncbi.nlm.nih.gov/37113350/) | 2023 | Case report | Cureus | Acute fatty liver of pregnancy; amenorrhea appeared only as a presenting symptom |

<!-- review:begin in-lt-20261225-misoprostol-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Misoprostol is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00997347](https://clinicaltrials.gov/study/NCT00997347) | The Extended Gestational Age Medical Abortion Study | Phase 4 | Completed | 1400 | Government Medical College (GMC) · Naval Nursing Home | 2009-07 – 2012-02 |
| [NCT00355303](https://clinicaltrials.gov/study/NCT00355303) | Comparison of Misoprostol and Prostaglandin E2 (PGE2) Gel for Induction of Labour in Premature Rupture of Membranes at Term | Phase 4 | Completed | 932 | Nilratan Sircar Medical College, 138,AJC Bose Road, | 2006-08 – 2013-05 |
| [NCT03749902](https://clinicaltrials.gov/study/NCT03749902) | A Randomized Trial of Oral Misoprostol Alone Versus Oral Misoprostol Followed by Oxytocin for Labour Induction | Phase 4 | Completed | 520 | Daga Memorial Women's Hospital · Mahatma Gandhi Institute of Medical Sciences · Government Medical College (GMC) | 2020-01-06 – 2022-07-30 |
| [NCT00355966](https://clinicaltrials.gov/study/NCT00355966) | Comparison of Misoprostol and PGE2 Gel for Induction of Labour in Women With Premature Rupture of Membranes at Term | Phase 4 | Completed | 212 | NRS Medicl College,138 AJC Bose Road | 2006-08 – 2008-09 |
| [NCT00401440](https://clinicaltrials.gov/study/NCT00401440) | Comparison of Two Regimens of Misoprostol for Second Trimester Medical Termination of Pregnancy | Phase 4 | Completed | 185 | Department of Gynae & Obstetrics, Nilratan Sircar Medical College , Kolkata | 2007-01 – 2008-09 |
| [NCT01373359](https://clinicaltrials.gov/study/NCT01373359) | Prevention of Postpartum Haemorrhage With Sublingual Misoprostol or Oxytocin | Phase 3 | Completed | 652 | Jawaharlal Nehru Medical College | 2007-03 – 2008-01 |
| [NCT01801410](https://clinicaltrials.gov/study/NCT01801410) | Induction With Foley OR Misoprostol (INFORM) Study | Phase 3 | Completed | 602 | Daga Memorial Women's Hospital · Government Medical College (GMC) | 2013-12 – 2015-06 |
| [NCT01462422](https://clinicaltrials.gov/study/NCT01462422) | Misoprostol for Secondary Prevention of Postpartum Hemorrhage at the Community Level in India | N/A | Completed | 3032 | Deliveries at health sub-centers and homes | 2011-12 – 2014-03 |
| [NCT00097123](https://clinicaltrials.gov/study/NCT00097123) | RCT of Misoprostol for Postpartum Hemorrhage in India | N/A | Completed | 1600 | KLE Society's Jawaharlal Nehru Medical College | 2002-09 – 2005-12 |
| [NCT04891679](https://clinicaltrials.gov/study/NCT04891679) | Induction of Labor by Oral Misoprostol Solution | N/A | Completed | 264 | Christian Medical College and Hospital | 2017-12-01 – 2018-11-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-misoprostol-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. All are oral tablets. The available records do not include approved indication text.

<!-- review:begin in-lic-20261201p-misoprostol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid single-ingredient registrations, with no cancelled ones." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-misoprostol-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 35475 | Cytolog 600 Tablet | Strip of 1 Tablet | Valid |
| 45601 | Contrapill Duo Tablet | Strip of 10 tablets | Valid |
| 116713 | Kontrac 200mcg Tablet | Strip of 2 tablets | Valid |
| 122640 | L Pill 200mcg Tablet | Strip of 4 tablets | Valid |
| 133961 | Misoprost 25 Tablet | Strip of 4 tablets | Valid |
| 134439 | Mistol 200mcg Tablet | Strip of 4 tablets | Valid |
| 134673 | Miso-Gyn 200 Tablet | Strip of 4 tablets | Valid |
| 134794 | Misoclear 200mcg Tablet | Strip of 4 tablets | Valid |
| 135470 | M Prost 200mcg Tablet | Strip of 4 tablets | Valid |
| 139394 | Misogen 200mcg Tablet | Strip of 4 tablets | Valid |
| 139440 | Miso-Gyn 25mcg Tablet | Strip of 4 tablets | Valid |
| 140131 | Miso-Gyn 50mcg Tablet | Strip of 4 tablets | Valid |
| 140918 | Misogest 200mcg Tablet | Strip of 4 tablets | Valid |
| 141398 | Misopost 200mcg Tablet | Strip of 4 tablets | Valid |
| 143003 | Mizolast Tablet | Strip of 10 tablets | Valid |
| 148601 | Misobort 100mcg Tablet | Strip of 4 tablets | Valid |
| 179523 | Pregclear 200mcg Tablet | Strip of 4 tablets | Valid |
| 186575 | Rpitant 200mcg Tablet | Strip of 4 tablets | Valid |
| 216775 | Trust Miso Tablet | Strip of 4 tablets | Valid |
| 230560 | Uniprest Tablet | Strip of 4 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-misoprostol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Misoprostol the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 4 tablets | 16 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | strip of 2 tablets | 1 |
| Pack and dosage form | strip of 1 Tablet | 1 |
| Strength (first ingredient only, as recorded) | Misoprostol (200mcg) | 14 |
| Strength (first ingredient only, as recorded) | Misoprostol (25mcg) | 2 |
| Strength (first ingredient only, as recorded) | Misoprostol (NA) | 1 |
| Strength (first ingredient only, as recorded) | Misoprostol (50mcg) | 1 |
| Strength (first ingredient only, as recorded) | Misoprostol (100mcg) | 1 |
| Strength (first ingredient only, as recorded) | Misoprostol (600mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-misoprostol-1 -->

## Safety Considerations

- **Drug Interactions:** 196 interactions were recorded. The main ones are:
  - **Major:** dinoprostone (topical).
  - **Moderate:** magnesium-containing antacids (magnesium oxide, magnesium carbonate, magnesium hydroxide, magaldrate) and quinapril.
  - **Minor:** sodium citrate, aluminum hydroxide, calcium carbonate, sodium bicarbonate and naproxen.
- **Knowledge-graph contraindication signals** (from a computational knowledge graph, not label text):
  - cardiovascular and cerebrovascular disease, including hypertension, heart failure, myocardial infarction and stroke
  - liver disease and liver failure
  - inflammatory bowel disease
  - asthma
  - blood coagulation disorders
  - anemia
  - active peptic ulcer disease
- **Pregnancy:** misoprostol is contraindicated in pregnancy because of teratogenic risk, including vascular disruption defects. This matters for any reproductive-age indication such as amenorrhea.

Please also refer to the package insert for authoritative warnings and contraindications, as label text was not available.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trials exist, and the literature describes pregnancy termination, not treatment of amenorrhea. The TxGNN score is high, but evidence remains at the model-prediction and mechanism level (L4). Pregnancy-related risks make a speculative indication in women with amenorrhea unsafe to pursue without stronger data.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India registrations (currently missing, and blocking for safety screening)
- Approved indication text for the registered products
- Detailed mechanism of action data
- Targeted literature on misoprostol for a specific amenorrhea setting (for example, intrauterine adhesions or retained tissue), with controlled clinical data
- A pregnancy-exclusion and safety plan before any clinical use in women of reproductive age

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: diclofenac sodium and misoprostol prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a7701e8c-4e16-4165-8b83-de2c08d5ded3) |
| 2026-12-01 | "There are 20 valid single-ingredient registrations, with no cancelled ones." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Misoprostol is a prostaglandin E1 analog marketed in India as 20 single-ingredient tablet " → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

