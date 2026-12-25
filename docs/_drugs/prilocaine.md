---
layout: default
title: Prilocaine
parent: Model Prediction Only (L5)
nav_order: 698
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Prilocaine"
predicted_indications: ["papillary conjunctivitis", "manic bipolar affective disorder", "bronchitis", "migraine disorder", "neuralgia", "migraine with brainstem aura", "atopic eczema", "allergic asthma", "rhinitis", "rosacea conjunctivitis"]
description: "Prilocaine: predicted new indication Papillary conjunctivitis (evidence level L5). In India: 19 listed products (19 not discontinued)"
---

# Prilocaine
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

## Prilocaine: Papillary conjunctivitis
{: .text-alpha }

## One-Sentence Summary

Prilocaine is an amide-type local anaesthetic, used topically in India.
The TxGNN model predicts it may be effective for **Neuralgia** (the top-ranked prediction with real supporting evidence), with **2 clinical trials** and **14 publications** currently supporting this direction.
The evidence is mostly small, dated studies of the lidocaine/prilocaine combination (EMLA), so the prilocaine-specific signal is weak.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Papillary conjunctivitis |
| TxGNN Prediction Score | 0.9978 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (19 of 19) – CDSCO approval status is not included in this data |
| Number of Listed Products | 19 (valid: 19) |
| Recommended Decision | Hold (research question; see Conclusion) |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for prilocaine: "Prilocaine stabilizes the neuronal membrane by inhibiting the ionic fluxes required for the initiation and conduction of impulses, thereby effecting local anesthetic action." ([DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41), label version 2021-11-10; accessed 2026-11-19.) Based on known pharmacology, prilocaine is a sodium channel blocker local anaesthetic. It reduces nerve excitability and ectopic discharge in peripheral nociceptors.

The original indications (premature ejaculation and dyspareunia) are treated by topically reducing sensory input from the genital area. Neuralgia, particularly postherpetic neuralgia (PHN), is also driven by hyperexcitable peripheral sensory fibres. A topical sodium channel blocker is therefore mechanistically plausible for localised neuropathic pain.

Historical reports describe the lidocaine/prilocaine eutectic mixture (EMLA) in PHN, including pharmacokinetic data. However, the evidence is small and dated, and it uses a combination product, so the independent contribution of prilocaine is unclear.

Other predictions have much weaker support. Several (papillary conjunctivitis, manic bipolar disorder, bronchitis, migraine with brainstem aura and rosacea conjunctivitis) rest on model prediction alone with no trials or literature. Literature for atopic eczema and allergic asthma mainly signals safety risk rather than benefit.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00916942](https://clinicaltrials.gov/study/NCT00916942) | Phase 2 | Completed | 20 | Open-label study of lidocaine 2.5%/prilocaine 2.5% cream as pre-treatment before the capsaicin 8% patch (NGX-4010) in postherpetic neuralgia; evaluated tolerability, not efficacy against neuralgia |
| [NCT06899438](https://clinicaltrials.gov/study/NCT06899438) | N/A | Completed | 38 | Botulinum toxin type A vs prilocaine injection in myofascial pain syndrome; relevance to prilocaine is indirect |

Evidence for migraine disorder (rank 4) is also thin. One N/A-phase topical analgesic study (NCT02403687, 300 participants) has an unverified link to migraine and prilocaine.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [2493878](https://pubmed.ncbi.nlm.nih.gov/2493878/) | 1989 | Clinical study | BMJ | Lignocaine-prilocaine cream in postherpetic neuralgia |
| [2616182](https://pubmed.ncbi.nlm.nih.gov/2616182/) | 1989 | Clinical study | Pain | EMLA 5% cream applied for 24 h in 12 patients with refractory PHN; pain scores improved significantly at 6 h, with pharmacokinetic profile |
| [1430539](https://pubmed.ncbi.nlm.nih.gov/1430539/) | 1992 | Review | J Dermatol Surg Oncol | EMLA review; lists postherpetic neuralgia among other indications |
| [22182397](https://pubmed.ncbi.nlm.nih.gov/22182397/) | 2011 | Clinical study | BMC Anesthesiology | Tolerability of the capsaicin 8% patch after lidocaine/prilocaine pretreatment in PHN |
| [8695081](https://pubmed.ncbi.nlm.nih.gov/8695081/) | 1996 | Case report | J Clin Anesth | Successful EMLA treatment of PHN resistant to other therapies |
| [10342425](https://pubmed.ncbi.nlm.nih.gov/10342425/) | 1999 | Experimental | Pain | EMLA pre-treatment failed to reduce pain from 1% topical capsaicin in 9 healthy subjects |
| [41777672](https://pubmed.ncbi.nlm.nih.gov/41777672/) | 2026 | Retrospective cohort | Front Aging Neurosci | EMLA alone vs paravertebral block plus EMLA for capsaicin patch tolerability in thoracic PHN |
| [23314014](https://pubmed.ncbi.nlm.nih.gov/23314014/) | 2013 | Review | Curr Opin Support Palliat Care | Evidence-based approach to persistent wound-related pain |
| [7897165](https://pubmed.ncbi.nlm.nih.gov/7897165/) | 1995 | Report | J Allergy Clin Immunol | EMLA-induced allergic contact dermatitis; prilocaine as an immunogen |
| [40519459](https://pubmed.ncbi.nlm.nih.gov/40519459/) | 2025 | Review | Cureus | Topical anaesthetics have higher systemic absorption and toxicity risk in barrier-compromised skin |

---

## India Market Information

In the Indian Medicine Dataset, prilocaine is recorded as topical creams, gels and an ointment. The Quick Overview and the product table under India Market Information show the current number and status of the product records. No approved indication text is recorded for any of them.

<!-- review:begin in-lic-20261106-prilocaine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 19 registrations are valid single-ingredient products, mainly topical creams, gels and an ointment." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-prilocaine-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 3616 | Asthesia Cream | Tube of 30 gm Cream | Valid |
| 4380 | Asthesia Cream | Tube of 5 gm Cream | Valid |
| 58540 | Dolocaine Cream | Tube of 5 gm Cream | Valid |
| 59866 | Dolocaine Cream | Tube of 30 gm Cream | Valid |
| 73043 | Emlap Gel | Tube of 30 gm Gel | Valid |
| 74692 | Epilido Cream | Tube of 10 gm Cream | Valid |
| 150567 | Numbex Cream | Tube of 10 gm Cream | Valid |
| 150896 | Numbex Cream | Jar of 50 gm Cream | Valid |
| 151152 | Numbex Cream | Tube of 30 gm Cream | Valid |
| 173855 | Prilox Cream | Tube of 30 gm Cream | Valid |
| 174279 | Prilox Cream | Tube of 5 gm Cream | Valid |
| 175175 | Prilido Cream | Tube of 5 gm Cream | Valid |
| 189031 | RE Nopain Cream | Tube of 30 gm Cream | Valid |
| 215166 | Toplap Gel | Tube of 30 gm Gel | Valid |
| 215483 | Toplap Gel | Tube of 10 gm Gel | Valid |
| 243866 | Xylap Cream | Tube of 30 gm Cream | Valid |
| 244144 | Xynova P Gel | Tube of 30 gm Gel | Valid |
| 244328 | Xyloplus Ointment | Tube of 15 gm Ointment | Valid |
| 245124 | Xynova P Cream | Tube of 5 gm Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-prilocaine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Prilocaine the data hold 19 product entries; entries not marked as discontinued: 19; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 30 gm Cream | 6 |
| Pack and dosage form | tube of 5 gm Cream | 5 |
| Pack and dosage form | tube of 30 gm Gel | 3 |
| Pack and dosage form | tube of 10 gm Cream | 2 |
| Pack and dosage form | tube of 15 gm Ointment | 1 |
| Pack and dosage form | tube of 10 gm Gel | 1 |
| Pack and dosage form | jar of 50 gm Cream | 1 |
| Strength (first ingredient only, as recorded) | Prilocaine (2.5% w/w) | 12 |
| Strength (first ingredient only, as recorded) | Prilocaine (NA) | 3 |
| Strength (first ingredient only, as recorded) | Prilocaine (25mg) | 2 |
| Strength (first ingredient only, as recorded) | Prilocaine (25mg/gm) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 19 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-prilocaine-1 -->

## Safety Considerations

- **Contraindications flagged in the knowledge graph (not label text):** hypertension, epilepsy, kidney disease, liver disease, diabetes mellitus, coronary artery disease and myocardial infarction, heart conduction disease and atrioventricular block, respiratory failure, angle-closure glaucoma, myasthenia gravis and other neuromuscular junction disease, butyrylcholinesterase deficiency, hemoglobinopathy, and hyperthyroidism.
- **Drug interactions:** 22 interactions were identified, most rated Major. Many involve agents that can cause methemoglobinemia, including:
  - Dapsone (oral and topical)
  - Primaquine, chloroquine, quinine and tafenoquine
  - Nitrites and nitric oxide (amyl nitrite, nitrous acid)
  - Rasburicase
  - Sulfasalazine
  - Silver nitrate and silver sulfadiazine
  - Other local anaesthetics (lidocaine, topical benzocaine, topical cinchocaine)
  - Metoclopramide

  Moderate (liposomal morphine) and Minor (hyaluronidase) interactions were also reported.
- **Literature safety signals:** methemoglobinemia and seizures after EMLA use in a young child with atopic dermatitis, higher systemic absorption through compromised skin, contact allergy, and purpura.

Package insert warnings were not available in the compiled data, so refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prilocaine-specific evidence is limited to small, dated studies of the lidocaine/prilocaine combination (EMLA). It is supported by a plausible sodium-channel mechanism for neuralgia, but it does not isolate prilocaine's contribution. All other predictions rest on model scores alone or on safety-oriented literature. Neuralgia is worth pursuing as a research question rather than a go decision.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Mechanism of action data from DrugBank
- Controlled studies of topical lidocaine/prilocaine in neuralgia that include a comparator and clearly separate the effect of prilocaine
- A safety plan for methemoglobinemia risk, covering the interacting drugs, barrier-compromised skin, and young or vulnerable patients
- Confirmation of route and formulation compatibility with the intended neuropathic pain use

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Citanest Plain (prilocaine hydrochloride) prescribing information, Dentsply Pharmaceutical Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=db23a56f-1e41-4843-9220-1b2e3059db41) |
| 2026-12-25 | Registration facts for India (counted over 19 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

