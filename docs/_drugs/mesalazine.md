---
layout: default
title: Mesalazine
parent: Model Prediction Only (L5)
nav_order: 529
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
monitor_inn: "Mesalazine"
predicted_indications: ["congenital hypotrichosis with juvenile macular dystrophy", "osteoarthritis", "rheumatoid arthritis", "seborrheic keratosis", "vulvar inverted follicular keratosis", "pseudoachondroplasia"]
description: "Mesalazine: predicted new indication Congenital hypotrichosis with juvenile macular dystrophy (evidence level L5). In India: at least 20 listed products"
---

# Mesalazine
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

## Mesalazine: Congenital hypotrichosis with juvenile macular dystrophy
{: .text-alpha }

## One-Sentence Summary

Mesalazine (5-aminosalicylic acid) was originally used to treat ulcerative colitis and other inflammatory bowel conditions.
The TxGNN model predicts it may be effective for **congenital hypotrichosis with juvenile macular dystrophy**, but **no clinical trials and no publications** support this prediction, so it rests on a computational score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Congenital hypotrichosis with juvenile macular dystrophy |
| TxGNN Prediction Score | 0.9965 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for mesalazine: "The mechanism of action of mesalamine is not fully understood, but it appears to have a topical anti-inflammatory effect on the colonic epithelial cells. Mucosal production of arachidonic acid metabolites, both through the cyclooxygenase and lipoxygenase pathways, is increased in patients with ulcerative colitis, and it is possible that mesalamine diminishes inflammation by blocking cyclooxygenase and inhibiting prostaglandin production in the colon." ([DailyMed: Lialda (mesalamine) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3098a080-be86-4265-9818-7fc4beab77b7), label version 2026-10-26; accessed 2026-11-19.) Based on known information, mesalazine is an aminosalicylate anti-inflammatory agent. Its efficacy in ulcerative colitis is established, and its activity is generally attributed to reduced prostaglandin and leukotriene synthesis, PPAR-gamma activation and NF-kB modulation.

For this predicted indication, **no credible mechanistic link was identified**. Congenital hypotrichosis with juvenile macular dystrophy is an ultra-rare genetic disorder caused by CDH3 (cadherin-3) mutations that affect hair follicle and retinal development. Mesalazine's anti-inflammatory activity has no plausible connection to this structural defect.

The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. It is not backed by any trial or publication. It should be treated as a hypothesis only.

### Other Predicted Indications (for context)

| Rank | Predicted Indication | Score | Evidence Level | Assessment |
|------|------|------|------|------|
| 2 | Osteoarthritis | 0.9963 | L5 | Theoretical anti-inflammatory rationale, but poor systemic absorption limits joint exposure. The only publication is a computational target-identification study, not clinical evidence. |
| 3 | Rheumatoid arthritis | 0.9957 | L4 | Indirect rationale via sulfasalazine, which is metabolised to mesalazine. The antirheumatic effect is mainly attributed to sulfapyridine or the intact parent compound, and mesalazine alone has not shown comparable efficacy. |
| 4 | Seborrheic keratosis | 0.9950 | L5 | No credible mechanistic link. |
| 6 | Vulvar inverted follicular keratosis | 0.9933 | L5 | No plausible mechanistic link. |
| 7 | Pseudoachondroplasia | 0.9919 | L5 | COMP-mutation skeletal dysplasia, with no link to mesalazine's mechanism. |

Of the seven predictions, rheumatoid arthritis has the most (though still indirect) support.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top-ranked prediction.

<!-- review:begin in-lt-20261225-mesalazine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Mesalazine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01124149](https://clinicaltrials.gov/study/NCT01124149) | Ability to Maintain or Achieve Clinical and Endoscopic Remission With MMX Mesalamine Once Daily in Adults With Ulcerative Colitis | Phase 4 | Completed | 759 | Asian Institute of Gastroenterology · Manikya Institute of Gastroenterology & Hepatology · Institute of Digestive & Liver Diseases and 10 more | 2010-06-29 – 2012-12-07 |
| [NCT00151892](https://clinicaltrials.gov/study/NCT00151892) | Efficacy and Safety of SPD476 in Maintaining Remission in Patients With Ulcerative Colitis | Phase 3 | Completed | 829 | Amrita Institute of Medical Sciences · Lifeline Multispeciality Hospital · Asian Institute of Gastreoenterology and 6 more | 2005-04-08 – 2009-09-07 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-mesalazine-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The licence records contain no approved indication text.

<!-- review:begin in-lic-20261201p-mesalazine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 20 registrations are valid single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-mesalazine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 36786 | Cosala OD 1200mg Tablet | Strip of 10 tablets | Valid |
| 44537 | Cosala 400mg Tablet | Strip of 10 tablets | Valid |
| 47043 | Cosala 800mg Tablet | Strip of 10 tablets | Valid |
| 85602 | Fibrimin-OD Tablet | Strip of 10 Tablet pr | Valid |
| 133634 | Mesacol Tablet DR | Strip of 15 Tablet DR | Valid |
| 133780 | Mesacol Suppository | Strip of 5 suppositories | Valid |
| 134043 | Mesacol 1g Suppository | Strip of 5 suppositories | Valid |
| 134861 | Mesahenz 800 Tablet | Strip of 10 tablets | Valid |
| 134957 | Mosart-OD Tablet | Strip of 10 tablets | Valid |
| 136546 | Mesadac 1200mg Tablet PR | Strip of 10 Tablet pr | Valid |
| 138392 | Mosart 2gm Sachet | Packet of 1 Sachet | Valid |
| 143133 | Mesanur 1200mg Tablet PR | Strip of 10 Tablet pr | Valid |
| 143614 | Meslataj 1gm Pellets | Bottle of 1 Pellets | Valid |
| 143994 | Meslacare 400mg Tablet | Strip of 10 tablets | Valid |
| 145641 | Mesloc 1200 Tablet DR | Strip of 10 Tablet DR | Valid |
| 174017 | Pentasa 2gm Prolonged Release Granules | Sachet of 2 gm Granules | Valid |
| 174418 | Pentasa 1gm Enema | Bottle of 100 ml Enema | Valid |
| 181727 | Pantesa Tablet | Strip of 10 tablets | Valid |
| 184427 | Rowasa 1gm Pellets | Packet of 1 gm Pellets | Valid |
| 185116 | Rowasa 500mg Pellets | Sachet of 1 Granules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available forms include oral tablets, granules and pellets, enemas and suppositories.

<!-- review:begin in-lf-20261225-mesalazine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Mesalazine the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 7 |
| Pack and dosage form | strip of 10 Tablet pr | 3 |
| Pack and dosage form | strip of 5 suppositories | 2 |
| Pack and dosage form | packet of 1 gm Pellets | 1 |
| Pack and dosage form | strip of 15 Tablet DR | 1 |
| Pack and dosage form | sachet of 1 Granules | 1 |
| Pack and dosage form | bottle of 100 ml Enema | 1 |
| Pack and dosage form | packet of 1 Sachet | 1 |
| Pack and dosage form | Other items: 3 | 3 |
| Strength (first ingredient only, as recorded) | Mesalazine (1200mg) | 6 |
| Strength (first ingredient only, as recorded) | Mesalazine (1gm) | 4 |
| Strength (first ingredient only, as recorded) | Mesalazine (400mg) | 3 |
| Strength (first ingredient only, as recorded) | Mesalazine (500mg) | 2 |
| Strength (first ingredient only, as recorded) | Mesalazine (2gm) | 2 |
| Strength (first ingredient only, as recorded) | Mesalazine (800mg) | 2 |
| Strength (first ingredient only, as recorded) | Other items: 1 | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-mesalazine-1 -->

## Safety Considerations

- **Kidney and liver conditions:** The knowledge graph links mesalazine to contraindication or caution in kidney disease, interstitial nephritis, lipoid nephrosis, pyoureter, liver disease and gallbladder disease.
- **Blood disorders:** Neutropenia, agranulocytosis, anaemia and macrocytic anaemia are listed. These are knowledge-graph relationships, not label text.
- **Pyloric stenosis:** Also listed in the knowledge graph.
- **Drug interactions:** 291 interactions were identified. Major ones include cidofovir and human botulinum neurotoxin A/B immune globulin. Moderate ones include NSAIDs (ketorolac, ibuprofen, celecoxib, bromfenac), azathioprine, aminoglycosides (amikacin), amphotericin B formulations, acyclovir, cisplatin, capreomycin and sulfonylureas (chlorpropamide, acetohexamide). Many of these relate to additive kidney toxicity.
- **Reported adverse reactions in the literature:** Published case reports describe 5-ASA-induced colitis and DRESS syndrome with acute renal failure after mesalazine exposure.

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for authoritative safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction rests only on a score from the TxGNN model (deep learning), which may reflect similarities the model learned between related diseases, not biological evidence. It has no clinical trials or publications and no plausible mechanistic link to mesalazine's anti-inflammatory action. The evidence level is L5.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- For the top prediction, a mechanistic rationale linking mesalazine to CDH3-related pathology, plus any preclinical evidence
- If a more actionable direction is wanted, re-prioritise rheumatoid arthritis (L4) and review direct evidence for mesalazine, as opposed to sulfasalazine, in that condition

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Lialda (mesalamine) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3098a080-be86-4265-9818-7fc4beab77b7) |
| 2026-12-01 | "All 20 registrations are valid single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

