---
layout: default
title: Tacrolimus
parent: High Evidence (L1-L2)
nav_order: 802
evidence_level: L2
indication_count: 2
last_modified_at: 2026-11-24
description: "Tacrolimus: predicted new indication Seborrheic dermatitis (evidence level L2). Approved use: Atopic eczema / atopic dermatitis"
monitor_inn: "Tacrolimus"
predicted_indications: ["seborrheic dermatitis", "parapsoriasis"]
---

# Tacrolimus
{: .fs-9 }

Evidence Level: **L2** | Predicted Indications: **2** 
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

## Tacrolimus: From Atopic Eczema to Seborrheic Dermatitis
{: .text-alpha }

## One-Sentence Summary

Tacrolimus is a calcineurin inhibitor, originally used to treat atopic eczema (atopic dermatitis).
The TxGNN model predicts it may be effective for **Seborrheic Dermatitis**,
with **2 clinical trials** (one completed Phase 3 and one completed Phase 4) and **20 publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Atopic eczema / atopic dermatitis |
| Predicted New Indication | Seborrheic dermatitis |
| TxGNN Prediction Score | 0.9926 |
| Evidence Level | L2 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for tacrolimus: "Tacrolimus binds to an intracellular protein, FKBP-12. A complex of tacrolimus-FKBP-12, calcium, calmodulin, and calcineurin (an ubiquitous mammalian intracellular enzyme) is then formed and the phosphatase activity of calcineurin inhibited." ([DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7), label version 2025-02-26; accessed 2026-11-19.) Based on known information, tacrolimus is a calcineurin inhibitor. It blocks T-cell activation and the release of pro-inflammatory cytokines. This is the pathway behind its established use in atopic dermatitis.

Seborrheic dermatitis is a chronic, relapsing inflammatory skin disease of the face and scalp. It involves an inflammatory response to *Malassezia* yeast. Atopic dermatitis and seborrheic dermatitis share an inflammatory, T-cell-driven component, so calcineurin inhibition is a plausible way to treat both. Tacrolimus may also have indirect effects on *Malassezia*-related inflammation. The very high TxGNN score is consistent with this rationale.

Note on the evidence level: the completed Phase 3 trial supports the topical ointment form specifically. A strict reading of the L1 rule (at least two completed Phase 3 RCTs) is not met for seborrheic dermatitis, because the second trial is Phase 4. The evidence is therefore placed at L2 here, a conservative reading of one completed Phase 3 trial plus supportive Phase 4 and published clinical data.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT02004860](https://clinicaltrials.gov/study/NCT02004860) | Phase 3 | Completed | 120 | Tacrolimus ointment (Protopic) as maintenance treatment of severe seborrheic dermatitis on the adult face, aiming to reduce relapses and steroid use |
| [NCT01591070](https://clinicaltrials.gov/study/NCT01591070) | Phase 4 | Completed | 104 | Proactive once- or twice-weekly 0.1% tacrolimus ointment to keep adult facial seborrheic dermatitis in remission and reduce exacerbations |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [26512166](https://pubmed.ncbi.nlm.nih.gov/26512166/) | 2015 | RCT/Clinical study | Annals of Dermatology | Maintenance therapy of facial seborrheic dermatitis with 0.1% tacrolimus ointment |
| [27804089](https://pubmed.ncbi.nlm.nih.gov/27804089/) | 2017 | Systematic Review | American Journal of Clinical Dermatology | Systematic review of topical treatments for facial seborrheic dermatitis |
| [19222250](https://pubmed.ncbi.nlm.nih.gov/19222250/) | 2009 | Review | American Journal of Clinical Dermatology | Role of topical calcineurin inhibitors in seborrheic dermatitis: pathophysiology, safety and efficacy |
| [24171300](https://pubmed.ncbi.nlm.nih.gov/24171300/) | 2013 | Clinical trial | Annals of Parasitology | Sertaconazole 2% cream compared with tacrolimus 0.03% cream in 60 patients with seborrheic dermatitis |
| [19213227](https://pubmed.ncbi.nlm.nih.gov/19213227/) | 2009 | Review | Journal of Drugs in Dermatology | Current status and therapeutic horizons for facial seborrheic dermatitis |
| [31476936](https://pubmed.ncbi.nlm.nih.gov/31476936/) | 2019 | Review | Journal of Cutaneous Medicine and Surgery | Off-label use of topical calcineurin inhibitors in dermatologic disorders |
| [17685874](https://pubmed.ncbi.nlm.nih.gov/17685874/) | 2007 | Review | Expert Opinion on Investigational Drugs | New roles for topical tacrolimus beyond atopic dermatitis |
| [15461548](https://pubmed.ncbi.nlm.nih.gov/15461548/) | 2004 | Review | Expert Opinion on Pharmacotherapy | Tacrolimus ointment for atopic dermatitis and other inflammatory skin diseases |
| [11770914](https://pubmed.ncbi.nlm.nih.gov/11770914/) | 2001 | Review | Seminars in Cutaneous Medicine and Surgery | Future directions for topical tacrolimus and pimecrolimus, including seborrheic dermatitis |
| [39219446](https://pubmed.ncbi.nlm.nih.gov/39219446/) | 2024 | Systematic Review / Network Meta-analysis | Clinical and Experimental Allergy | Cochrane review of topical anti-inflammatory treatments for eczema (indirect for this indication) |

<!-- review:begin in-lt-20261225-tacrolimus-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Tacrolimus is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02382575](https://clinicaltrials.gov/study/NCT02382575) | Efficacy and Safety of Rituximab to That of Calcineurin Inhibitors in Children With Steroid Resistant Nephrotic Syndrome | Phase 4 | Unknown | 120 | NRS Medical College & Hospital | 2015-03-15 – 2023-12 |
| [NCT05252754](https://clinicaltrials.gov/study/NCT05252754) | Rectal Indomethacin and Oral Tacrolimus Versus Combination to Prevent Post-ERCP Pancreatitis | Phase 3 | Recruiting | 4874 | Asian Institute of Gastroenterology · Apollo Multispecialty Hospitals, · Post Graduate Institute of Medical Education and Research | 2023-01-18 – 2028-12 |
| [NCT01114529](https://clinicaltrials.gov/study/NCT01114529) | Efficacy, Safety and Evolution of Cardiovascular Parameters in Renal Transplant Recipients | Phase 3 | Completed | 828 | Novartis Investigative Site | 2010-08-09 – 2014-10-30 |
| [NCT01888432](https://clinicaltrials.gov/study/NCT01888432) | Efficacy and Safety of Everolimus in Liver Transplant Recipients of Living Donor Liver Transplants | Phase 3 | Completed | 285 | Novartis Investigative Site | 2013-09-25 – 2018-04-21 |
| [NCT06962800](https://clinicaltrials.gov/study/NCT06962800) | A Study to Learn More About the Effects and Safety of Felzartamab Infusions in Adults With Primary Membranous Nephropathy (PMN) | Phase 3 | Recruiting | 180 | Osmania General Hospital · Nizams Institute of Medical Sciences · Manipal Hospital Bangalore and 9 more | 2025-05-22 – 2031-01-17 |
| [NCT02438982](https://clinicaltrials.gov/study/NCT02438982) | Efficacy and Safety of Rituximab to That of Calcineurin Inhibitors in Children With Steroid Dependent Nephrotic Syndrome | Phase 3 | Completed | 120 | NRS Medical College & Hospital | 2015-05-08 – 2016-09 |
| [NCT00402168](https://clinicaltrials.gov/study/NCT00402168) | A Study of BMS-224818 (Belatacept) in Patients Who Have Undergone a Kidney Transplant and Are Currently on Stable Cyclosporine or Tacrolimus Regimen W… | Phase 2 | Completed | 173 | Local Institution | 2007-01 – 2013-06 |
| [NCT01131988](https://clinicaltrials.gov/study/NCT01131988) | Bioavailability Study of Tacrolimus Capsules, 5 mg of Dr. Reddy's Under Fasting Conditions | Phase 1 | Completed | 40 | BA Research India Limited | 2008-01 – 2008-03 |
| [NCT01132027](https://clinicaltrials.gov/study/NCT01132027) | Bioavailability Study of Tacrolimus Capsules, 5 mg of Dr. Reddys's Laboratories Limited Under Non-Fasting Conditions | Phase 1 | Completed | 40 | BA Research India Limited | 2008-01 – 2008-03 |
| [NCT01080456](https://clinicaltrials.gov/study/NCT01080456) | Bioequivalence Study of Tacrolimus 1 mg Capsule Under Fasting Condition | N/A | Completed | 36 | Accutest Research Laboratories (I) Pvt. Ltd. | 2007-09 – 2007-10 |
| [NCT01080469](https://clinicaltrials.gov/study/NCT01080469) | Bioequivalence Study of Tacrolimus 1 mg Capsule Under Fed Condition | N/A | Completed | 36 | Accutest Research Laboratories (I) Pvt. Ltd. | 2007-09 – 2007-10 |
| [NCT01080482](https://clinicaltrials.gov/study/NCT01080482) | Bioequivalence Study of Tacrolimus 5 mg Capsule Under Fasting Condition | N/A | Completed | 36 | Accutest Research Laboratories (I) Pvt. Ltd. | 2007-09 – 2007-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 13 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-tacrolimus-1 -->

## India Market Information

The approved indication text is not recorded for these licences. The recorded products are mostly oral capsules, plus an ointment (Tames Forte) and a prolonged-release capsule (Advagraf); the Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201p-tacrolimus-1 -->

> **Review correction (2026-12-01)**: Originally stated: "The 20 valid single-ingredient licences are mostly oral capsules, plus one ointment (Tames Forte) and one prolonged-release capsule (Advagraf)." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-tacrolimus-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 2091 | Advagraf 1mg Capsule PR | Strip of 10 capsule pr | Valid |
| 43949 | Citac 1mg Capsule | Strip of 10 capsules | Valid |
| 44617 | Crolimus 0.5mg Capsule | Strip of 10 capsules | Valid |
| 158985 | Nefgraf 2mg Capsule | Strip of 10 capsules | Valid |
| 168194 | Olmis 1mg Capsule | Strip of 10 capsules | Valid |
| 172166 | Olmis 0.5mg Capsule | Strip of 10 capsules | Valid |
| 190385 | Rengraf 0.5mg Capsule | Strip of 10 capsules | Valid |
| 216640 | Tacsant 0.5mg Capsule | Strip of 10 capsules | Valid |
| 216750 | Tacrograf 0.25 Capsule | Strip of 10 capsules | Valid |
| 219172 | Takfa 0.25 Capsule | Strip of 10 capsules | Valid |
| 220926 | Tacrolim 1mg Capsule | Strip of 10 capsules | Valid |
| 221068 | Tames Forte Ointment | Tube of 10 gm Ointment | Valid |
| 224410 | Tacromus 5mg Capsule | Strip of 10 capsules | Valid |
| 224807 | Tacren 0.5 Capsule | Strip of 10 capsules | Valid |
| 224971 | Tacroriv 1mg Capsule | Strip of 10 capsules | Valid |
| 225148 | Tacimun 1mg Capsule | Strip of 10 capsules | Valid |
| 227244 | Tacroten 0.5mg Capsule | Strip of 10 capsules | Valid |
| 228055 | Tacromist 1mg Capsule | Strip of 10 capsules | Valid |
| 229470 | Tacrotaj 5mg Capsule | Strip of 10 capsules | Valid |
| 233947 | Vingraf 2mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Only one topical product (Tames Forte Ointment) is registered, and the other registrations are oral capsules. The predicted indication relies on topical use, so the topical supply and its approved labelling need to be confirmed.

<!-- review:begin in-lf-20261225-tacrolimus-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Tacrolimus the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 capsules | 18 |
| Pack and dosage form | tube of 10 gm Ointment | 1 |
| Pack and dosage form | strip of 10 capsule pr | 1 |
| Strength (first ingredient only, as recorded) | Tacrolimus (1mg) | 7 |
| Strength (first ingredient only, as recorded) | Tacrolimus (0.5mg) | 6 |
| Strength (first ingredient only, as recorded) | Tacrolimus (0.25mg) | 2 |
| Strength (first ingredient only, as recorded) | Tacrolimus (5mg) | 2 |
| Strength (first ingredient only, as recorded) | Tacrolimus (2mg) | 2 |
| Strength (first ingredient only, as recorded) | Tacrolimus (NA) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-tacrolimus-1 -->

## Safety Considerations

- **Contraindications / disease associations (from the knowledge graph, not label text):** hypertension, long QT syndrome, torsades de pointes, liver failure, kidney disease, epilepsy, diabetes mellitus, hyperglycaemia, diabetic ketoacidosis, active infections (including herpes simplex and herpes zoster), cancer, lymphoma, progressive multifocal leukoencephalopathy and posterior leukoencephalopathy syndrome. Many of these relate to systemic immunosuppressive use and may apply less to topical use.
- **Drug Interactions:** 868 interactions were found. Major-level examples include amphotericin B, loperamide, mesalazine, omeprazole and balsalazide. Moderate-level examples include acarbose, famotidine, rabeprazole, hydrocortisone, metformin, pioglitazone, dexamethasone and aprepitant.
- **Cancer risk with topical use:** a 2023 systematic review and meta-analysis (PMID 36370744) examined cancer risk with topical calcineurin inhibitors, a safety concern that should be part of any monitoring plan.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
A completed Phase 3 trial and a completed Phase 4 study of tacrolimus ointment in facial seborrheic dermatitis, plus a published clinical study and several reviews, support the TxGNN prediction. The mechanism is consistent with its use in atopic dermatitis. The evidence is limited by the small trials and the lack of a second Phase 3 RCT.

**To proceed, the following is needed:**
- Review of the Phase 3 (NCT02004860) and Phase 4 (NCT01591070) results, and ideally a second confirmatory RCT
- The package insert warnings and contraindications for the India products, which are not yet available
- Confirmation of topical ointment availability and labelling in India, since most registrations are oral capsules
- Detailed mechanism of action data
- A safety monitoring plan covering infection risk, long-term cancer risk, and interactions with concomitant drugs

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Envarsus Xr (tacrolimus) prescribing information, Veloxis Pharmaceuticals, Inc](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de2315b0-6344-43ac-9aea-3e3b68d828e7) |
| 2026-12-01 | "The 20 valid single-ingredient licences are mostly oral capsules, plus one ointment (Tames" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

