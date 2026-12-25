---
layout: default
title: Danazol
parent: Model Prediction Only (L5)
nav_order: 230
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
description: "Danazol: predicted new indication Amenorrhea (disease) (evidence level L5). Approved use: Endometriosis"
monitor_inn: "Danazol"
predicted_indications: ["amenorrhea (disease)", "blunt duct adenosis of breast", "apocrine adenosis of breast", "fat necrosis of breast", "breast abscess", "lactation disease", "breast adenosis", "vulvovaginitis", "vulvitis"]
---

# Danazol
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

## Danazol: From Endometriosis to amenorrhea (disease)
{: .text-alpha }

## One-Sentence Summary

Danazol is a synthetic androgen with antigonadotropin activity, originally used to treat endometriosis and fibrocystic breast disease.
The TxGNN model predicts it may be effective for **amenorrhea (therapeutic induction of amenorrhea)**,
with **no registered clinical trials** and **20 publications** (mostly dated reviews and small clinical studies) currently supporting this direction.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Endometriosis; endometriosis of uterus; breast fibrocystic disease |
| Predicted New Indication | Amenorrhea (disease) |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

*Note: The approved-indication text was not available in the India licence records, so the original indications above are not taken from licence records. Predictions and scores on this page come from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.*

---

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for danazol: "Danazol suppresses the pituitary-ovarian axis." ([DailyMed: danazol prescribing information, Chartwell RX, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=55ad6325-16f6-4f0c-a1dc-734847052d0b), label version 2024-10-10; accessed 2026-11-19.) Based on the published literature, danazol is an antigonadotropin synthetic steroid derived from 17α-ethinyltestosterone. It suppresses the pituitary-ovarian axis (reduced LH/FSH), suppresses gonadal and adrenal steroidogenesis, and binds steroid receptors in target tissues. These effects lead to endometrial atrophy and amenorrhea.

Amenorrhea is already the mechanism through which danazol treats endometriosis: lesions become inactive and regress when the ovaries are down-regulated. Inducing amenorrhea is therefore a direct pharmacological effect rather than a distant extrapolation. A 2024 retrospective multi-site cohort study also reports danazol being used for menstrual suppression in transgender and nonbinary individuals.

Caution is needed in how the indication is read. The model's label "amenorrhea" most plausibly represents a therapeutic effect (menstrual suppression), which differs from a disease to be corrected. Androgenic side effects also limit how widely this use can be adopted.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39051650](https://pubmed.ncbi.nlm.nih.gov/39051650/) | 2024 | Retrospective multi-site cohort | Women's Health (London) | Danazol used for menstrual suppression in transgender and nonbinary individuals; induces amenorrhea with reversible androgenic effects |
| [2523321](https://pubmed.ncbi.nlm.nih.gov/2523321/) | 1989 | Randomized comparative study | Fertil Steril | Gestrinone vs danazol 600 mg/day for 6 months in 39 infertile women with endometriosis |
| [2140996](https://pubmed.ncbi.nlm.nih.gov/2140996/) | 1990 | Double-blind randomized | Fertil Steril | Nafarelin vs danazol in 82 women with endometriosis; both produced significant disease regression |
| [6210867](https://pubmed.ncbi.nlm.nih.gov/6210867/) | 1982 | Double-blind dose study | Obstet Gynecol | Danazol 100–600 mg/day for 6 months in 27 women; clinical improvement varied with dose |
| [2404115](https://pubmed.ncbi.nlm.nih.gov/2404115/) | 1990 | Review | J Reprod Med | Danazol inhibits gonadotropins and suppresses gametogenesis and steroidogenesis |
| [16280355](https://pubmed.ncbi.nlm.nih.gov/16280355/) | 2006 | Review | Hum Reprod Update | Endometriosis lesions regress during amenorrhea or menopause; update on management |
| [21701432](https://pubmed.ncbi.nlm.nih.gov/21701432/) | 2011 | Review | Menopause | Evidence-based review of drug therapy for abnormal uterine bleeding |
| [1533675](https://pubmed.ncbi.nlm.nih.gov/1533675/) | 1992 | Review | J R Army Med Corps | Methods for induced amenorrhoea in female personnel (continuous pill, GnRH analogue) |
| [36434439](https://pubmed.ncbi.nlm.nih.gov/36434439/) | 2023 | Systematic review and meta-analysis (gestrinone; indirect) | Arch Gynecol Obstet | Gestrinone induces endometrial atrophy and/or amenorrhea in endometriosis |
| [6819580](https://pubmed.ncbi.nlm.nih.gov/6819580/) | 1982 | Review/clinical | Prog Clin Biol Res | Danazol suppresses ovarian function in endometriosis and infertility |

---

## India Market Information

The approved-indication text was not recorded for any licence. The recorded products are listed in the table below; the Quick Overview and that table show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-danazol-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Twenty valid single-ingredient registrations exist; the main ones are:" Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-danazol-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 58574 | Danogen 200 Capsule | Strip of 10 capsules | Valid |
| 60578 | Danozec 100mg Capsule | Strip of 10 capsules | Valid |
| 62965 | Danarin 100mg Tablet | Strip of 10 tablets | Valid |
| 64491 | Donogen 50mg Capsule | Strip of 10 capsules | Valid |
| 64918 | Dano 50mg Tablet | Strip of 10 tablets | Valid |
| 65693 | DNZ 200 Capsule | Strip of 10 capsules | Valid |
| 65907 | Danzox 200mg Capsule | Strip of 10 capsules | Valid |
| 66142 | DNZ 100 Capsule | Strip of 10 capsules | Valid |
| 68439 | Danozip 200mg Capsule | Strip of 10 capsules | Valid |
| 70415 | Danameg 50mg Tablet | Strip of 10 tablets | Valid |
| 70658 | Danameg 200mg Tablet | Strip of 10 tablets | Valid |
| 74147 | Endometryl 200mg Capsule | Strip of 10 capsules | Valid |
| 94655 | Gynazol 200mg Capsule | Strip of 10 capsules | Valid |
| 95325 | Gynodan 50mg Capsule | Strip of 10 capsules | Valid |
| 99708 | Gynadom 200mg Tablet | Strip of 10 tablets | Valid |
| 101243 | Gynadom 100mg Tablet | Strip of 10 tablets | Valid |
| 101280 | Gonablok 200 Capsule | Box of 30 capsules | Valid |
| 123026 | Ladogal 100mg Capsule | Strip of 10 capsules | Valid |
| 124467 | Ladogal 50mg Capsule | Strip of 10 capsules | Valid |
| 247045 | Zendol 200mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-danazol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Danazol the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 13 |
| Pack and dosage form | strip of 10 tablets | 6 |
| Pack and dosage form | box of 30 capsules | 1 |
| Strength (first ingredient only, as recorded) | Danazol (200mg) | 10 |
| Strength (first ingredient only, as recorded) | Danazol (50mg) | 5 |
| Strength (first ingredient only, as recorded) | Danazol (100mg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-danazol-1 -->

## Safety Considerations

**Contraindication signals (from knowledge-graph disease associations, not label text):** epilepsy, porphyria (including inherited porphyria and porphyrin metabolism disease), kidney disease, liver disease, gallbladder disease, female breast carcinoma, migraine disorders, pyoureter, and familial combined hyperlipidemia.

**Drug Interactions:** 138 interactions were identified in total. Examples:
- **Major:** Cisapride
- **Moderate:** Antidiabetic agents, including acarbose, alogliptin, canagliflozin, dapagliflozin, empagliflozin, glimepiride, glipizide, glyburide, human insulin and GLP-1 agonists (albiglutide, dulaglutide, exenatide); also budesonide and eliglustat
- Literature reports also describe increased carbamazepine levels with danazol and rhabdomyolysis/pancreatitis when combined with lovastatin.

Androgenic adverse effects (e.g., voice changes, hair pigmentation) are described in the literature. Please also refer to the package insert, as label warnings were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanistic link is direct, since amenorrhea is the known pharmacological effect of danazol in endometriosis. However, the evidence is L3 only: there are no registered trials, the supporting studies are largely dated or indirect, and the one recent study is a retrospective cohort. The indication is also an intentional drug effect rather than a disease, and the safety profile (many contraindication signals and interactions) calls for caution. It is best treated as a research question at this stage.

**To proceed, the following is needed:**
- Clear definition of the target use (e.g., menstrual suppression in specific populations versus a disease indication)
- Prospective or controlled data on danazol for menstrual suppression, including dose, duration and contraception requirements
- Package insert warnings and contraindications from India licence holders
- Mechanism of action data (MOA) from DrugBank
- Comparison with established alternatives (continuous hormonal contraception, GnRH analogues)
- A safety-monitoring plan addressing androgenic effects, liver function, lipids and the interactions listed above

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: danazol prescribing information, Chartwell RX, LLC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=55ad6325-16f6-4f0c-a1dc-734847052d0b) |
| 2026-12-01 | "Twenty valid single-ingredient registrations exist; the main ones are:" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

