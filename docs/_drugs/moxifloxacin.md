---
layout: default
title: Moxifloxacin
parent: Model Prediction Only (L5)
nav_order: 571
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Moxifloxacin"
predicted_indications: ["polyclonal hyperviscosity syndrome", "hyperamylasemia", "congenital analbuminemia", "blood group incompatibility", "premalignant hematological system disease", "monoclonal gammopathy", "hematological disease associated with an acquired peripheral neuropathy", "congenital hematological disorder", "hematopoietic and lymphoid system neoplasm"]
description: "Moxifloxacin: predicted new indication Polyclonal hyperviscosity syndrome (evidence level L5). In India: at least 20 listed products"
---

# Moxifloxacin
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

## Moxifloxacin: Polyclonal hyperviscosity syndrome
{: .text-alpha }

## One-Sentence Summary

Moxifloxacin is a fluoroquinolone antibiotic originally used to treat bacterial infections such as pneumonia, conjunctivitis, peritonitis and plague.
The TxGNN model predicts it may be effective for **polyclonal hyperviscosity syndrome**, but **no clinical trials and no publications** support this prediction, so it rests on the model score alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Polyclonal hyperviscosity syndrome |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for moxifloxacin: "Moxifloxacin Tablet is a member of the fluoroquinolone class of antibacterial agents. […] The bactericidal action of moxifloxacin results from inhibition of the topoisomerase II (DNA gyrase) and topoisomerase IV required for bacterial DNA replication, transcription, repair, and recombination." ([DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5), label version 2026-11-06; accessed 2026-11-19.) Moxifloxacin belongs to the fluoroquinolone class of antibacterials, which inhibit bacterial DNA gyrase and topoisomerase IV. Its efficacy is established in bacterial infections.

That mechanism has no known effect on serum viscosity or on the raised polyclonal immunoglobulins that characterise hyperviscosity syndrome. The expert review of the data found no plausible mechanistic link. The high TxGNN score is a model output only and should not be read as evidence of benefit.

The other top-ranked predictions show the same pattern. Hyperamylasemia (0.9998), congenital analbuminemia (0.9997), blood group incompatibility (0.9996), premalignant haematological disease (0.9995), monoclonal gammopathy (0.9995), congenital haematological disorder (0.9991) and haematopoietic neoplasm (0.9967) have no supporting mechanism either.

## Clinical Trial Evidence

Currently no related clinical trials are registered for polyclonal hyperviscosity syndrome.

For context, trials linked to other predicted indications are indirect and not relevant to this one:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00324324](https://clinicaltrials.gov/study/NCT00324324) | Phase 3 | Terminated | 240 | Moxifloxacin vs placebo for preventing bacterial infection after allogeneic stem cell transplant (linked to congenital haematological disorder; indirect) |
| [NCT00062231](https://clinicaltrials.gov/study/NCT00062231) | NA | Terminated | 351 | Moxifloxacin alone vs ciprofloxacin plus amoxicillin/clavulanate for fever in low-risk neutropenic cancer patients (indirect) |
| [NCT07023029](https://clinicaltrials.gov/study/NCT07023029) | Phase 1 | Completed | 33 | Etavopivat cardiac repolarisation study in healthy volunteers; moxifloxacin probably a QT positive control, so no efficacy evidence |

## Literature Evidence

Currently no related literature is available for polyclonal hyperviscosity syndrome.

For the closest-to-label alternative (bubonic plague), the following preclinical and safety publications exist:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [15555886](https://pubmed.ncbi.nlm.nih.gov/15555886/) | 2004 | Animal model | Int J Antimicrob Agents | Moxifloxacin, gatifloxacin and ciprofloxacin gave full protection in mouse models of systemic and pneumonic plague |
| [20052916](https://pubmed.ncbi.nlm.nih.gov/20052916/) | 2009 | Animal model | Antibiot Khimioter | Levofloxacin and moxifloxacin were highly active against Y. pestis strains in mice (ED50 5.5–14.0 mg/kg) |
| [21115791](https://pubmed.ncbi.nlm.nih.gov/21115791/) | 2011 | In vitro model | Antimicrob Agents Chemother | A pharmacodynamic model was used to derive a moxifloxacin regimen that optimises Y. pestis kill and prevents resistance |
| [21486959](https://pubmed.ncbi.nlm.nih.gov/21486959/) | 2011 | In vitro model | Antimicrob Agents Chemother | Comparative efficacy of candidate antibiotics against Y. pestis |
| [29623187](https://pubmed.ncbi.nlm.nih.gov/29623187/) | 2018 | Case report | Ther Adv Drug Saf | Moxifloxacin-induced tinnitus in an older adult (safety report) |

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not available in the records.

<!-- review:begin in-lic-20261124c-moxifloxacin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Moxifloxacin has 20 valid single-ingredient registrations, with no cancelled ones." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-moxifloxacin-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 66819 | Dufloxin 400mg Tablet | Strip of 10 tablets | Valid |
| 88744 | Fleximox 400 Tablet | Strip of 10 tablets | Valid |
| 118385 | Kwinmox 400mg Tablet | Strip of 5 tablets | Valid |
| 133597 | Moxiflox Tablet | Strip of 5 tablets | Valid |
| 133641 | Moxif 400 Tablet | Strip of 5 tablets | Valid |
| 135779 | Moxiford 400mg Tablet | Strip of 5 tablets | Valid |
| 136016 | Moximac IV 400mg Infusion | Bottle of 100 ml Infusion | Valid |
| 137477 | Maxiflox 400mg Tablet | Strip of 5 tablets | Valid |
| 137659 | Moxitak DM Eye Drop | Packet of 5 ml Eye Drop | Valid |
| 138873 | Moxam Infusion | Bottle of 100 ml Infusion | Valid |
| 140106 | Moxam 250mg Capsule | Strip of 10 capsules | Valid |
| 140821 | Moxiocin 400mg Tablet | Strip of 10 tablets | Valid |
| 142572 | Moxof 400mg Infusion | Bottle of 100 ml Infusion | Valid |
| 142790 | Melocin 400mg Tablet | Strip of 10 tablets | Valid |
| 155031 | Navimox 400mg Tablet | Strip of 5 tablets | Valid |
| 204031 | S Moxy 400mg Tablet | Strip of 10 tablets | Valid |
| 206291 | Sariflox 400mg Tablet | Strip of 5 tablets | Valid |
| 209948 | Staxom 400mg Infusion | Bottle of 250 ml Infusion | Valid |
| 239370 | Vodamox Eye Ointment | Tube of 5 gm Eye Ointment | Valid |
| 242410 | Wemox 400mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available routes: oral (tablets, capsules), injectable (infusion) and ophthalmic (eye drops, eye ointment).

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text):** long QT syndrome, familial long QT syndrome, torsades de pointes, heart conduction disease, sudden cardiac arrest, myocardial ischemia, coronary artery disease, epilepsy, cirrhosis of the liver, drug-induced liver injury, potassium deficiency, tendinitis, peripheral neuropathy and peripheral nervous system disease, myasthenia gravis and neuromuscular junction disease, *Clostridium difficile* colitis, and necrotizing enterocolitis.
- **Drug Interactions:** 336 interactions were identified. Major-level ones in the sample include hydrocortisone, dexamethasone, betamethasone, triamcinolone (corticosteroids, notably relevant to tendon risk), bupropion and chlorpropamide. Moderate-level ones include antidiabetic agents (metformin, pioglitazone, alogliptin, canagliflozin, acarbose, albiglutide), famotidine, loperamide, aspirin, and calcium and potassium salts.
- **Additional concerns for the predictions:** fluoroquinolones carry a known warning for peripheral neuropathy, which is directly relevant to the predicted neuropathy-associated haematological disease. They are also known to cause blood sugar disturbances, which is relevant to congenital analbuminemia.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction for polyclonal hyperviscosity syndrome is supported only by the model score (L5), with no trials, no literature and no plausible mechanism. Across all ten predictions, only bubonic plague has a coherent rationale, and that is essentially an existing label use backed by preclinical data.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (the safety screening cannot proceed without them)
- Mechanism of action data from DrugBank
- Any mechanistic or clinical evidence linking moxifloxacin to hyperviscosity, otherwise deprioritise this candidate
- If a plague-related direction is pursued, human clinical data and confirmation of the approved indication text

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Moxifloxacin (moxifloxacin hydrochloride) prescribing information, Kesin Pharma Corportation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5a6d3ff1-e853-a3d8-e063-6394a90a18f5) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

