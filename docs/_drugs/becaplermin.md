---
layout: default
title: Becaplermin
parent: Model Prediction Only (L5)
nav_order: 93
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Becaplermin: predicted new indication amenorrhea (disease) (evidence level L5). Approved use: Not stated in the India licence record"
monitor_inn: "Becaplermin"
predicted_indications: ["amenorrhea (disease)", "erectile dysfunction (disease)", "HER2 positive breast carcinoma", "progesterone-receptor negative breast cancer", "pulmonary hypertension", "progesterone-receptor positive breast cancer", "normal breast-like subtype of breast carcinoma", "breast tumor luminal A or B", "hypogonadotropic hypogonadism with or without anosmia", "Leydig cell hypoplasia due to LH resistance"]
---

# Becaplermin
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

## Becaplermin: From Diabetic Foot Ulcer Wound Healing to amenorrhea (disease)
{: .text-alpha }

## One-Sentence Summary

Becaplermin is a recombinant human platelet-derived growth factor (PDGF-BB) applied topically as a gel to promote wound healing, and it is listed in the Indian Medicine Dataset (Plermin Gel).
The TxGNN model predicts it may be effective for **amenorrhea**, but **no clinical trials** and **no directly relevant publications** currently support this prediction.
The prediction rests on the TxGNN model (deep learning) alone and has no plausible biological support. The score may reflect similarities the model learned between related diseases, not biological evidence.

<!-- review:begin in-lic-20261201s-becaplermin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Becaplermin is a recombinant human platelet-derived growth factor (PDGF-BB) applied topically as a gel to promote wound healing, and it is marketed in India." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-becaplermin-1 -->

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not stated in the India licence record; the literature describes topical treatment of diabetic neuropathic foot ulcers and pressure ulcers |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9986 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (1 of 1) – CDSCO approval status is not included in this data |
| Number of Listed Products | 1 (valid: 1) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of becaplermin as: Platelet-derived growth factor receptor agonist ([ChEMBL CHEMBL1201556 (becaplermin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201556), CC BY-SA 3.0; accessed 2026-11-19.) From general knowledge, becaplermin is recombinant human PDGF-BB. It acts on PDGF receptors alpha and beta to drive fibroblast and smooth muscle proliferation, granulation tissue formation and angiogenesis. This is the basis of its use in chronic skin wounds.

For amenorrhea, no plausible mechanistic link has been established. Amenorrhea generally involves the hypothalamic-pituitary-ovarian axis or endometrial function, and PDGF-BB wound-healing biology does not obviously act on either. The high TxGNN score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence; it should not be read as evidence of benefit.

The other top predictions fall into similar groups, and none has supporting trials:
- **Breast cancers (several subtypes):** PDGFR agonism would be expected to promote tumour stroma and angiogenesis, so the biological rationale points the wrong way.
- **Pulmonary hypertension:** PDGF drives pulmonary vascular remodelling, and PDGFR inhibitors have been studied instead. An agonist would likely worsen the disease.
- **Erectile dysfunction, hypogonadotropic hypogonadism and Leydig cell hypoplasia:** Any link is indirect or loose, and none is supported by clinical data.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

No literature addresses amenorrhea. The only publications linked to any predicted indication were attached to "breast tumor luminal A or B". They all concern becaplermin in diabetic foot ulcers and wound healing, so they are off-topic for the predicted indication and serve only as background on the approved topical use.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [20486728](https://pubmed.ncbi.nlm.nih.gov/20486728/) | 2010 | Review | Drug Safety | Benefit-risk assessment: RCTs show increased healing rates of neuropathic diabetic foot ulcers |
| [11849120](https://pubmed.ncbi.nlm.nih.gov/11849120/) | 2002 | Review | Expert Opin Biol Ther | Becaplermin as a recombinant PDGF treatment for healing diabetic foot ulcers |
| [18031145](https://pubmed.ncbi.nlm.nih.gov/18031145/) | 1999 | Review | BioDrugs | Topical rh-PDGF-BB promotes wound healing in diabetic neuropathic and pressure ulcers |
| [37894789](https://pubmed.ncbi.nlm.nih.gov/37894789/) | 2023 | Review | Int J Mol Sci | Becaplermin gel remains the only FDA-approved wound healing therapeutic after more than 25 years |
| [41220237](https://pubmed.ncbi.nlm.nih.gov/41220237/) | 2025 | Clinical safety study | Wound Repair Regen | Safety of up to 140 daily topical applications of rhPDGF-BB onto skin wounds |
| [17628536](https://pubmed.ncbi.nlm.nih.gov/17628536/) | 2007 | Preclinical | Eur J Pharmacol | PL 14736 compared with PDGF-BB for granulation tissue formation in rat wound models |

---

<!-- review:begin in-lt-20261225-becaplermin-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Becaplermin is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01098357](https://clinicaltrials.gov/study/NCT01098357) | Comparative Study of 3 Dose Regimens of BioChaperone to Becaplermin Gel for the Treatment of Diabetic Foot Ulcer | Phase 1/2 | Completed | 192 | Vijay Vachharajani Memorial · Jain Institute of Vascular sciences · Karnataka Institute of Diabetology and 4 more | 2010-06 – 2011-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-becaplermin-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 174121 | Plermin Gel | Tube of 7.5 gm Gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-becaplermin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Becaplermin the data hold 1 product entries; entries not marked as discontinued: 1; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 7.5 gm Gel | 1 |
| Strength (first ingredient only, as recorded) | Becaplermin (100mcg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 1 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-becaplermin-1 -->

## Safety Considerations

- **Oncologic concern:** Becaplermin carried a boxed warning for malignancy earlier in its label history. It was later removed, but caution continues. As a PDGFR agonist, it carries a theoretical risk of promoting tumour growth, which is especially relevant to the breast cancer predictions.
- **Fibrosis:** Systemic or local PDGF-BB exposure could theoretically promote fibrosis, which is relevant to the erectile dysfunction prediction.
- **Route:** The only registered product is a topical gel. Whether it could reach tissues relevant to the predicted indications has not been assessed.

Package insert warnings, contraindications and drug interaction data were not available for this report. Please refer to the package insert for full safety information.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is supported only by a TxGNN model (deep learning) score, which may reflect similarities the model learned between related diseases, not biological evidence, with no clinical trials and no relevant literature. The known PDGFR agonist biology offers no mechanistic link to amenorrhea, and for several other top predictions (breast cancers, pulmonary hypertension) it points in the opposite direction.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the India-marketed product
- Detailed mechanism of action data
- Preclinical or mechanistic evidence linking PDGF-BB to reproductive-axis or endometrial function
- Assessment of route compatibility, since the approved product is topical
- A formal safety review of the theoretical oncologic and fibrosis risks before any further consideration

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the compiled drug record" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL1201556 (becaplermin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1201556) |
| 2026-12-01 | "Becaplermin is a recombinant human platelet-derived growth factor (PDGF-BB) applied topica" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 1 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

