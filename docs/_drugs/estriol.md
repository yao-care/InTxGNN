---
layout: default
title: Estriol
parent: Moderate Evidence (L3-L4)
nav_order: 325
evidence_level: L3
indication_count: 1
last_modified_at: 2026-11-24
description: "Estriol: predicted new indication Amenorrhea (evidence level L3). Approved use: Not specified in the India licence records"
monitor_inn: "Estriol"
predicted_indications: ["amenorrhea (disease)"]
---

# Estriol
{: .fs-9 }

Evidence Level: **L3** | Predicted Indications: **1** 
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

## Estriol: From Menopausal Hormone Therapy to Amenorrhea
{: .text-alpha }

## One-Sentence Summary

Estriol is a weak estrogen receptor agonist marketed in India as oral tablets and vaginal creams. It has long been used in Europe and Asia for post-menopausal hot flashes. The TxGNN model predicts it may be effective for **amenorrhea**, with **no registered clinical trials** and **6 publications** (only 2 directly relevant) currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not specified in the India licence records (the pharmacology data lists post-menopausal hot flashes as its use in Europe and Asia) |
| Predicted New Indication | Amenorrhea |
| TxGNN Prediction Score | 0.9918 |
| Evidence Level | L3 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of estriol as: Estrogen receptor modulator ([ChEMBL CHEMBL193482 (estriol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL193482), CC BY-SA 3.0; accessed 2026-11-19.) Pharmacology data shows that estriol binds estrogen receptor alpha (ESR1) and estrogen receptor beta (ESR2). It is a weak estrogen agonist.

The predicted indication is amenorrhea, particularly functional hypothalamic amenorrhea (FHA). In FHA, the hypothalamus releases GnRH in an impaired pattern. This leaves the body in a low-estrogen state with reduced ovarian function. Low-dose estrogen replacement may act as a neuroendocrine modulator. It may help restore feedback on LH secretion and support endometrial and bone health.

Two publications support this idea. A 2012 study (PMID 22137494) reports that estriol administration modulates LH secretion in women with FHA. A 2023 review (PMID 37371858) proposes a similar putative mechanism for low-dose estrogens. The high TxGNN score is consistent with this rationale, but it is a computational prediction, not clinical evidence. Mechanistic plausibility is good. However, no controlled data show that estriol restores menses or ovulation.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22137494](https://pubmed.ncbi.nlm.nih.gov/22137494/) | 2012 | Clinical study (small physiological study, not an RCT) | Fertility and Sterility | Evaluated how estriol affects hypothalamus-pituitary function and gonadotropin secretion in FHA patients; reports modulation of LH secretion |
| [37371858](https://pubmed.ncbi.nlm.nih.gov/37371858/) | 2023 | Review | Biomedicines | Proposes low-dose estrogens as neuroendocrine modulators in FHA, possibly triggering positive feedback mechanisms |
| [5935707](https://pubmed.ncbi.nlm.nih.gov/5935707/) | 1966 | Case series | Am J Obstet Gynecol | Prolonged amenorrhea after medroxyprogesterone in pregnancy; indirect, not estriol-specific |
| [14194444](https://pubmed.ncbi.nlm.nih.gov/14194444/) | 1964 | Clinical trial | J Obstet Gynaecol Br Commonw | Human gonadotrophins in idiopathic secondary amenorrhoea; historical, indirect |
| [13931724](https://pubmed.ncbi.nlm.nih.gov/13931724/) | 1963 | Review | J Clin Endocrinol Metab | Mechanisms of anti-ovulatory compounds; historical, indirect |
| [979592](https://pubmed.ncbi.nlm.nih.gov/979592/) | 1976 | Methods/Review | Die Medizinische Welt | Radioimmunoassay for hormone measurement; not therapeutic evidence |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 72332 | Evalon Cream | Tube of 15 gm Vaginal Cream | Valid |
| 72888 | Evolon Cream | Tube of 15 gm Vaginal Cream | Valid |
| 72964 | Evalon 1mg Tablet | Strip of 30 tablets | Valid |
| 73078 | Evalon 2mg Tablet | Strip of 30 tablets | Valid |
| 233909 | Vagimoist Vaginal Cream | Tube of 15 gm Vaginal Cream | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-estriol-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Estriol the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 15 gm Vaginal Cream | 3 |
| Pack and dosage form | strip of 30 tablets | 2 |
| Strength (first ingredient only, as recorded) | Estriol (1mg) | 4 |
| Strength (first ingredient only, as recorded) | Estriol (2mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-estriol-1 -->

## Safety Considerations

Please refer to the package insert for safety information.

Pharmacology data confirms that estriol acts on estrogen receptor alpha (ESR1) and beta (ESR2). No drug-drug interactions with specific interacting drugs are listed.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is biologically plausible and has a high model score. However, direct evidence is limited to one small physiological study and one review, with no registered clinical trials and no controlled efficacy data. Package insert safety information is also missing.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source
- Approved indication text for the Indian licences
- Detailed mechanism of action data
- Controlled clinical studies of estriol in amenorrhea (especially FHA), with menses and ovulation outcomes
- Route compatibility assessment: the Indian products are oral tablets and vaginal creams, and the route best suited to amenorrhea needs to be determined

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the compiled data" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL193482 (estriol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL193482) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

