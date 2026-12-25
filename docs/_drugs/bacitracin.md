---
layout: default
title: Bacitracin
parent: Model Prediction Only (L5)
nav_order: 88
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Bacitracin: predicted new indication Punctate epithelial keratoconjunctivitis (evidence level L5). Approved use: Keratitis, keratoconjunctivitis, blepharoconjunctivitis"
monitor_inn: "Bacitracin"
predicted_indications: ["punctate epithelial keratoconjunctivitis", "exposure keratitis", "non-human animal disease", "otitis externa", "postinfectious vasculitis", "post-bacterial disorder", "infective urethral stricture", "post-infectious syndrome", "infection-related hemolytic uremic syndrome", "Chagas cardiomyopathy"]
---

# Bacitracin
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

## Bacitracin: From Keratitis to Punctate Epithelial Keratoconjunctivitis
{: .text-alpha }

## One-Sentence Summary

Bacitracin is a topical antibiotic originally used for ocular surface infections such as keratitis, keratoconjunctivitis and blepharoconjunctivitis.
The TxGNN model predicts it may be effective for **punctate epithelial keratoconjunctivitis**,
but **no clinical trials and no publications** currently support this specific prediction, so it rests on model prediction alone.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Keratitis, keratoconjunctivitis, blepharoconjunctivitis |
| Predicted New Indication | Punctate epithelial keratoconjunctivitis |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (11 of 11) – CDSCO approval status is not included in this data |
| Number of Listed Products | 11 (valid: 11) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of bacitracin as: C55-isoprenyl pyrophosphate inhibitor ([ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558), CC BY-SA 3.0; accessed 2026-11-19.) Based on known information, bacitracin is a topical polypeptide antibiotic that acts on Gram-positive bacterial cell wall synthesis. It is used for ocular surface infections, and mechanistically it could be applicable to bacterial forms of surface eye disease.

The predicted indication is biologically close to the approved ocular uses, which likely explains the very high score. However, punctate epithelial keratoconjunctivitis is frequently viral (for example adenoviral) or non-infectious, and an antibacterial would not be expected to act on those causes. The score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Other predictions in the top 10 are weaker still. Exposure keratitis may benefit only from supportive protection against secondary infection. Otitis externa has a plausible antibacterial rationale, mainly through combination ear products. Most of the remaining predictions are non-specific categories or conditions with no plausible mechanistic link (for example Chagas cardiomyopathy, infection-related hemolytic uremic syndrome).

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Currently no related literature available for the top predicted indication.

For reference, the fourth-ranked prediction, otitis externa, has limited literature, mostly on combination products:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [17503066](https://pubmed.ncbi.nlm.nih.gov/17503066/) | 2007 | Double-blind clinical study (151 patients) | Eur Arch Otorhinolaryngol | Polymyxin B + bacitracin ointment compared with the same ointment plus hydrocortisone in acute bacterial otitis externa |
| [9820118](https://pubmed.ncbi.nlm.nih.gov/9820118/) | 1998 | In vitro susceptibility study (veterinary) | Zentralbl Veterinarmed B | Increased antibiotic resistance in bacteria from chronic canine otitis externa |
| [14055264](https://pubmed.ncbi.nlm.nih.gov/14055264/) | 1963 | Review / practice article | Maryland State Med J | Practical treatment of otitis externa |
| [14048629](https://pubmed.ncbi.nlm.nih.gov/14048629/) | 1963 | Clinical report (combination product) | Z Laryngol Rhinol Otol | Local treatment of inflammatory, secretory ear conditions with a combination product |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 114511 | Jisporin Ointment | Tube of 5 gm Ointment | Valid |
| 150294 | Neosporin Skin Ointment | Tube of 30 gm Ointment | Valid |
| 150299 | Neosporin Dusting Powder | Packet of 10 gm Dusting Powder | Valid |
| 150452 | Neosporin Ointment | Tube of 10 gm Ointment | Valid |
| 150820 | Neosporin Antibiotic Ointment | Tube of 10 gm Ointment | Valid |
| 150914 | Neosporin Eye Drop | Packet of 10 ml Eye Drop | Valid |
| 151066 | Nebasulf Ointment | Tube of 5 gm Ointment | Valid |
| 151573 | Nebaspor Ointment | Tube of 5 gm Ointment | Valid |
| 152114 | Nebazine Ointment | Tube of 20 gm Ointment | Valid |
| 153050 | Nocin L Ointment | Tube of 15 gm Ointment | Valid |
| 191182 | Relibact Powder | Bottle of 10 gm Powder | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Only one is an ophthalmic product (Neosporin Eye Drop). The others are ointments or powders.

<!-- review:begin in-lic-20261106-bacitracin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "All 11 registrations are valid single-ingredient licences." Removed: it described the products as single-ingredient or combination products in a way that did not match the Indian medicine data (the Indian Medicine Dataset as of 2026-11-06). Revised 2026-11-24: the hard-coded number of records and the wording about the old table were dropped; the Quick Overview and the product table under India Market Information show the current figures. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261106-bacitracin-1 -->

<!-- review:begin in-lf-20261225-bacitracin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Bacitracin the data hold 11 product entries; entries not marked as discontinued: 11; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 5 gm Ointment | 3 |
| Pack and dosage form | tube of 10 gm Ointment | 2 |
| Pack and dosage form | packet of 10 ml Eye Drop | 1 |
| Pack and dosage form | bottle of 10 gm Powder | 1 |
| Pack and dosage form | packet of 10 gm Dusting Powder | 1 |
| Pack and dosage form | tube of 20 gm Ointment | 1 |
| Pack and dosage form | tube of 15 gm Ointment | 1 |
| Pack and dosage form | tube of 30 gm Ointment | 1 |
| Strength (first ingredient only, as recorded) | Bacitracin (400IU) | 9 |
| Strength (first ingredient only, as recorded) | Bacitracin (400units) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 11 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-bacitracin-1 -->

## Safety Considerations

- **Contraindications (from knowledge-graph disease associations, not label text)**: Eye-related entries include herpes simplex virus keratitis, viral eye infection, fungal infection of the eye, conjunctivitis, eye infectious disease, open-angle glaucoma and ocular hypertension. Other listed conditions include kidney disease, liver disease, myasthenia gravis and neuromuscular junction disease, epilepsy, diabetes mellitus, adrenocortical insufficiency, and heart block. These associations likely partly reflect companion ingredients in combination products and should be verified against the label.
- **Drug Interactions** (84 recorded; selected examples):
  - **Major**: kanamycin, neomycin, streptomycin (additive nephrotoxicity and neurotoxicity risk with aminoglycosides), deferasirox, and iodinated contrast agents (diatrizoate, iodipamide, iodixanol, iohexol).
  - **Moderate**: mesalazine, balsalazide, olsalazine, sulfasalazine, vancomycin, exenatide, picosulfuric acid.
- Systemic bacitracin is nephrotoxic, so any use beyond topical application is a concern.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by the model score, with no trials or literature. The most likely causes of punctate epithelial keratoconjunctivitis (viral or non-infectious) are not addressed by an antibacterial, so the high score, which comes from the TxGNN model (deep learning), may reflect similarities the model learned between related diseases, not biological evidence.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the Indian products (currently a blocking gap for safety screening)
- Mechanism of action data
- Clarification of the cause of punctate epithelial keratoconjunctivitis, and whether a bacterial subset exists
- Clinical or preclinical evidence specific to this condition
- Confirmation of approved indications for the Indian licences, and whether an ophthalmic ointment is available
- If the project continues, otitis externa (the only prediction with some clinical literature) could be explored as a separate research question, using evidence on bacitracin as a single agent

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-12-01 | Removed: "single-ingredient" | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1200558 (bacitracin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200558) |
| 2026-12-25 | Registration facts for India (counted over 11 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

