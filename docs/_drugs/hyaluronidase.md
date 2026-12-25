---
layout: default
title: Hyaluronidase
parent: Model Prediction Only (L5)
nav_order: 411
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Hyaluronidase"
predicted_indications: ["esotropia", "amenorrhea (disease)", "severe nonproliferative diabetic retinopathy", "renal tubular acidosis", "dermatitis", "diabetic retinopathy", "acrodermatitis chronica atrophicans", "diabetic cataract", "neonatal dermatomyositis", "non-syndromic esophageal malformation"]
description: "Hyaluronidase: predicted new indication Esotropia (evidence level L5). In India: 7 listed products (7 not discontinued)"
---

# Hyaluronidase
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **10** 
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

## Hyaluronidase: Esotropia
{: .text-alpha }

## One-Sentence Summary

Hyaluronidase is an enzyme that breaks down hyaluronan in tissue. It is marketed in India as an injectable, but the approved indication text was not available in the data compiled for this report.
The TxGNN model's top-ranked prediction is **esotropia**, but the evidence supports it only as a complication of anesthetic blocks, not as a therapy. The best-supported candidate is **diabetic retinopathy**, which has **3 clinical trials** (2 completed Phase 3 trials, both in vitreous hemorrhage) and **19 publications**.
This report therefore evaluates diabetic retinopathy as the lead candidate and also summarises the other predictions.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Esotropia |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | Diabetic retinopathy: L5 (as scored, based on two completed Phase 3 trials in vitreous hemorrhage; efficacy results not reviewed). Esotropia: L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Proceed with Guardrails (diabetic retinopathy, as a research question only); Hold for all other predictions |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for hyaluronidase: "Hyaluronidase is a dispersion agent, which modifies the permeability of connective tissue through the hydrolysis of hyaluronic acid, a polysaccharide found in the intercellular ground substance of connective tissue, and of certain specialized tissues, such as the umbilical cord and vitreous humor. Hyaluronic acid is also present in the capsules of type A and C hemolytic streptococci." ([DailyMed: Hylenex Recombinant (hyaluronidase) prescribing information, Antares Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3023cc56-ed4b-4e87-b3a1-81b20943f658), label version 2024-11-11; accessed 2026-11-19.) Based on known information, hyaluronidase is an enzyme that degrades hyaluronan, a component of the extracellular matrix. It is widely used to help other injected drugs spread through tissue. In the eye, it acts as a "pharmacologic vitreolysis" agent: it liquefies the vitreous gel and can promote posterior vitreous detachment.

**Diabetic retinopathy (the best-supported prediction).** Hyaluronan metabolism is dysregulated in proliferative diabetic retinopathy and appears to drive inflammation and new blood vessel growth. Preclinical studies (diabetic rats, the HIF-1α pathway, the retinal endothelial glycocalyx in mice) support a biological rationale. Intravitreal ovine hyaluronidase (Vitrase) was tested in large Phase 3 trials for clearing severe vitreous hemorrhage, a common complication of diabetic eye disease. However, hyaluronidase is not an established treatment for diabetic retinopathy, and anti-VEGF therapy remains the standard of care.

**Other predictions.** The link to esotropia reflects a case report in which strabismus appeared as a complication after anesthetic blocks that included hyaluronidase. It does not reflect therapeutic benefit. For dermatitis, the literature points in the opposite direction: inhibiting hyaluronidase improved experimental dermatitis in mice, and hyaluronidase injection carries allergic risks. Amenorrhea, renal tubular acidosis, acrodermatitis chronica atrophicans, neonatal dermatomyositis and non-syndromic esophageal malformation have no meaningful supporting data. Diabetic cataract is supported only by indirect surgical-adjuvant papers.

---

## Clinical Trial Evidence

Trials for the lead candidate, diabetic retinopathy:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00198497](https://clinicaltrials.gov/study/NCT00198497) | Phase 3 | Completed | 510 | Safety and efficacy of intravitreal ovine hyaluronidase (Vitrase) for clearing severe vitreous hemorrhage; efficacy results were not available for this review |
| [NCT00198510](https://clinicaltrials.gov/study/NCT00198510) | Phase 3 | Completed | 750 | Companion trial to NCT00198497 with the same drug and route; results were not available for this review |
| [NCT00198471](https://clinicaltrials.gov/study/NCT00198471) | Phase 2 | Completed | 10 | Open-label, single-arm study of intravitreal Vitrase to induce posterior vitreous detachment in moderate to severe non-proliferative diabetic retinopathy; supports feasibility only |

No clinical trials are registered for the other nine predicted indications.

---

## Literature Evidence

Papers for diabetic retinopathy (priority given to reviews and mechanistic work; the 1960s Argentine case reports and unrelated items are omitted):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17713597](https://pubmed.ncbi.nlm.nih.gov/17713597/) | 2007 | Review | Experimental Diabetes Research | Overview of present and future pharmacotherapies for diabetic retinopathy |
| [20939804](https://pubmed.ncbi.nlm.nih.gov/20939804/) | 2011 | Review | Current Pharmaceutical Biotechnology | Pharmacologic vitreolysis; intravitreal ovine hyaluronidase was effective in clearing vitreous hemorrhage |
| [41789111](https://pubmed.ncbi.nlm.nih.gov/41789111/) | 2026 | Mechanistic study | Frontiers in Immunology | Dysregulated hyaluronan metabolism drives inflammation and angiogenesis in proliferative diabetic retinopathy |
| [23847321](https://pubmed.ncbi.nlm.nih.gov/23847321/) | 2013 | Preclinical | Invest Ophthalmol Vis Sci | Enzyme-induced vitreolysis may slow diabetic retinopathy progression through the HIF-1α pathway |
| [19050667](https://pubmed.ncbi.nlm.nih.gov/19050667/) | 2009 | Preclinical (rat) | Retina | Feasibility of inducing posterior vitreous detachment with plasmin and hyaluronidase in diabetic rats |
| [30445048](https://pubmed.ncbi.nlm.nih.gov/30445048/) | 2019 | Preclinical (mouse) | Experimental Eye Research | Effect of diabetes and hyaluronidase on the retinal endothelial glycocalyx |
| [12757408](https://pubmed.ncbi.nlm.nih.gov/12757408/) | 2003 | Drug profile | Drugs in R&D | Vitrase developed for vitreous hemorrhage and diabetic retinopathy |
| [34293791](https://pubmed.ncbi.nlm.nih.gov/34293791/) | 2022 | Pharmacokinetic study | Ophthalmic Plast Reconstr Surg | Examines whether retrobulbar hyaluronidase reaches the vitreous cavity |
| [19644368](https://pubmed.ncbi.nlm.nih.gov/19644368/) | 2009 | Review | Current Opinion in Ophthalmology | Changing treatment paradigms in diabetic retinopathy |
| [19668479](https://pubmed.ncbi.nlm.nih.gov/19668479/) | 2007 | Review | Clinical Ophthalmology | Clinical and economic review of diabetic retinopathy management |

For other predictions, the literature is limited to a case report of strabismus after cataract surgery under local anesthesia (esotropia, [16934027](https://pubmed.ncbi.nlm.nih.gov/16934027/)), a 1975 basic study of endogenous enzyme activity in endometrial tissue (amenorrhea, [1218911](https://pubmed.ncbi.nlm.nih.gov/1218911/)), and a review of allergic complications of hyaluronidase injection (dermatitis, [37145319](https://pubmed.ncbi.nlm.nih.gov/37145319/)). None of these shows therapeutic benefit.

---

<!-- review:begin in-lt-20261225-hyaluronidase-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Hyaluronidase is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07436546](https://clinicaltrials.gov/study/NCT07436546) | Prospective Evaluation of Efficacy of Tumescent Steroid Infiltration in Mandibular Third Molar Surgery: a Split Mouth Randomized Study | N/A | Completed | 25 | Pgids Rohtak | 2025-03-23 – 2025-12-23 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-hyaluronidase-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for any of them.

<!-- review:begin in-lic-20261201s-hyaluronidase-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Seven valid single-ingredient registrations are on record." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-hyaluronidase-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 8884 | Anvase 1500IU Injection | Vial of 5 ml Injection | Valid |
| 12108 | Alldase 1500IU Injection | Vial of 1 Injection | Valid |
| 75207 | Entodase Injection | Vial of 1 ml Injection | Valid |
| 103731 | Hynidase Injection | Vial of 1 Injection | Valid |
| 104733 | Hylorase 1500IU Injection | Vial of 1 ml Injection | Valid |
| 163261 | Omnidase 1500IU Injection | Vial of 1 ml Injection | Valid |
| 236101 | Visial 1% Injection | Prefilled syringe of 1 ml Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

All registered products in the table above are injectables.

<!-- review:begin in-lic-20261124b-hyaluronidase-1 -->

> **Review correction (2026-11-24)**: Originally stated: "Two further registrations are Hylorase 1500IU (Biosena Lifescience) and Alldase 1500IU (Uniword Pharma). All registered products are injectables." Revised: the sentence referred to the earlier table on this page, which showed only some of the products, and described other products as additional, further, remaining or not shown. The product table under India Market Information now lists every product held in the data, so that relative wording and the hard-coded counts were dropped; current figures are in the Quick Overview and that table. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124b-hyaluronidase-1 -->

---

<!-- review:begin in-lf-20261225-hyaluronidase-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Hyaluronidase the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 3 |
| Pack and dosage form | vial of 1 Injection | 2 |
| Pack and dosage form | prefilled syringe of 1 ml Injection | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Hyaluronidase (1500IU) | 6 |
| Strength (first ingredient only, as recorded) | Hyaluronidase (1%) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-hyaluronidase-1 -->

## Safety Considerations

- **Drug Interactions:** 63 interactions were identified, and the 20 reviewed are all classified as Minor. They include corticosteroids (hydrocortisone, triamcinolone, dexamethasone, betamethasone, budesonide, prednisolone, prednisone), antihistamines (promethazine, chlorpheniramine, loratadine, cetirizine), oestrogens (ethinylestradiol, estradiol, conjugated estrogens), aspirin and local anaesthetics (lidocaine, articaine).
- **Hypersensitivity:** The literature describes allergic complications of hyaluronidase injection, which are frequently misdiagnosed. A 1978 prospective study also reported a higher incidence of cystoid macular edema after cataract surgery when hyaluronidase was mixed with the local anesthetic. These are relevant to any ocular use.

Please refer to the package insert for warnings and contraindications, which were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Proceed with Guardrails (diabetic retinopathy, as a research question only). Hold for all other predicted indications.**

**Rationale:**
- Diabetic retinopathy has two completed large Phase 3 trials (510 and 750 patients) plus a small Phase 2 study with intravitreal hyaluronidase, and a coherent biological rationale. However, the Phase 3 trials targeted vitreous hemorrhage, their results were not reviewed here, and the programme did not lead to an approval for this use. Anti-VEGF therapy remains standard of care.
- The top-scoring prediction, esotropia, reflects an adverse-event association and not benefit. The other predictions have no or only indirect support, so they should be held.

**To proceed, the following is needed:**
- Full results of NCT00198497 and NCT00198510, including efficacy and safety outcomes, to decide whether the evidence moves beyond the current research-question stage
- Package insert warnings and contraindications, plus approved indication text for the Indian licences
- Detailed mechanism of action data
- An assessment of intravitreal formulation and route availability in India, since all current products are general-purpose injectables
- A safety plan covering hypersensitivity and ocular adverse events

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Hylenex Recombinant (hyaluronidase) prescribing information, Antares Pharma, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3023cc56-ed4b-4e87-b3a1-81b20943f658) |
| 2026-11-24 | Revised: wording about the earlier partial table and hard-coded counts | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-01 | "Seven valid single-ingredient registrations are on record." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

