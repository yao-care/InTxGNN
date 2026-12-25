---
layout: default
title: Alprostadil
parent: Model Prediction Only (L5)
nav_order: 40
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Alprostadil"
predicted_indications: ["aortic malformation", "congenital tricuspid stenosis", "congenital valvular dysplasia", "straddling or overriding tricuspid valve", "tricuspid valve prolapse (disease)", "anomaly of the tricuspid subvalvular apparatus", "double outlet right ventricle with atrioventricular septal defect, pulmonary stenosis, heterotaxy", "heart septal defect", "endemic goiter"]
description: "Alprostadil: predicted new indication Aortic malformation (evidence level L5). In India: 5 listed products (5 not discontinued)"
---

# Alprostadil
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

## Alprostadil: Aortic malformation
{: .text-alpha }

## One-Sentence Summary

Alprostadil is a prostaglandin E1 analogue given by injection that relaxes smooth muscle and keeps the ductus arteriosus open in newborns.
The TxGNN model predicts it may be useful for **aortic malformation**.
Support is limited to **8 publications** (case reports, reviews and small clinical studies) and **no registered clinical trials**.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Aortic malformation |
| TxGNN Prediction Score | 0.9998 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (5 of 5) – CDSCO approval status is not included in this data |
| Number of Listed Products | 5 (valid: 5) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for alprostadil: "Alprostadil (PGE1) is a prostaglandin with a wide variety of pharmacological actions including vasodilation and inhibition of platelet aggregation. Alprostadil induces erection by relaxation of trabecular smooth muscle and by dilation of cavernosal arteries by binding to its receptors and increasing intracellular cyclic adenosine monophosphate (cAMP) levels via modulation of adenylate cyclase." ([DailyMed: Caverject (alprostadil) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a295fc1e-d82c-4f44-bc2d-a552bf594c98), label version 2024-05-13; accessed 2026-11-19.) Alprostadil is prostaglandin E1 (PGE1). Published clinical literature describes it relaxing the smooth muscle of the ductus arteriosus, which dilates the duct and keeps it open.

In newborns whose circulation depends on an open duct, such as those with certain obstructive aortic arch lesions (for example interrupted aortic arch), keeping the duct patent supports blood flow until surgery. The literature includes an infant with interrupted aortic arch type B who received alprostadil to hold the duct open before single-stage repair.

This prediction therefore reflects an established clinical practice more than a novel repurposing idea. Secondary anti-inflammatory and organ-protective effects, such as reduced lung injury after cardiopulmonary bypass in children with congenital heart disease, are plausible but come from indirect or preclinical work.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [6763200](https://pubmed.ncbi.nlm.nih.gov/6763200/) | 1982 | Review / clinical evaluation | Pharmacotherapy | Alprostadil infusion dilates the ductus arteriosus and increases pulmonary blood flow in infants with congenital heart malformations |
| [19068708](https://pubmed.ncbi.nlm.nih.gov/19068708/) | 2008 | Case report | Kyobu Geka | Neonate with interrupted aortic arch type B; alprostadil kept the duct open before single-stage repair |
| [19080093](https://pubmed.ncbi.nlm.nih.gov/19080093/) | 2008 | Clinical study | Zhonghua Yi Xue Za Zhi | Alprostadil with ulinastatin studied for inflammatory response and lung injury after cardiopulmonary bypass in children with congenital heart disease |
| [30184041](https://pubmed.ncbi.nlm.nih.gov/30184041/) | 2018 | Case report | Braz J Cardiovasc Surg | Aortopulmonary window repair; alprostadil and milrinone used before surgery to counter high lung pressure |
| [15362549](https://pubmed.ncbi.nlm.nih.gov/15362549/) | 2004 | Review | Kyobu Geka | Alprostadil keeps the duct open in transposition of the great arteries before the arterial switch operation |
| [41167776](https://pubmed.ncbi.nlm.nih.gov/41167776/) | 2025 | Retrospective cohort | Zhonghua Fu Chan Ke Za Zhi | Delivery mode and timing in 123 fetuses with complex congenital heart disease |
| [42469655](https://pubmed.ncbi.nlm.nih.gov/42469655/) | 2026 | Retrospective cohort | BMC Pregnancy Childbirth | Pregnancy and perinatal management of complex fetal congenital heart disease |
| [20029353](https://pubmed.ncbi.nlm.nih.gov/20029353/) | 2009 | Preclinical (rat) | Minerva Chir | Alprostadil reduced skeletal muscle ischaemia-reperfusion injury markers in rats |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 889 | Alpostin 500mcg Injection | Vial of 1 ml Injection | Valid |
| 26832 | Bioglandin 500mcg Injection | Vial of 1 Injection | Valid |
| 175429 | Prostal Injection | Vial of 1 ml Injection | Valid |
| 175756 | Prostin VR 500mcg Injection | Vial of 1 ml Injection | Valid |
| 178514 | Prostaver 500mcg Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-alprostadil-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Alprostadil the data hold 5 product entries; entries not marked as discontinued: 5; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 ml Injection | 3 |
| Pack and dosage form | vial of 1 Injection | 2 |
| Strength (first ingredient only, as recorded) | Alprostadil (500mcg) | 5 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 5 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-alprostadil-1 -->

## Safety Considerations

- **Drug Interactions**: 59 interactions are recorded. Those rated Moderate include canagliflozin, dapagliflozin, empagliflozin, ertugliflozin, lorcaserin and sapropterin. Others, such as morphine, metformin, omeprazole, prednisone and vancomycin, have no rated severity.
- **Neonatal safety signals in the literature**: Prolonged infusion has been linked to gastric outlet obstruction (antral foveolar hyperplasia and hypertrophic pyloric stenosis) and to iatrogenic pseudo-Bartter syndrome in neonates, so close monitoring is needed.

For other safety information, please refer to the package insert.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Published reports support alprostadil for keeping the duct open in infants with aortic arch lesions, but the evidence is mostly case reports and reviews with no registered trials. Safety signals with prolonged neonatal infusion call for monitoring.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the marketed Indian products
- Mechanism of action data
- Controlled clinical data on aortic malformation specifically
- A neonatal infusion monitoring plan covering duration, gastric outlet and electrolyte effects

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Caverject (alprostadil) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a295fc1e-d82c-4f44-bc2d-a552bf594c98) |
| 2026-12-25 | Registration facts for India (counted over 5 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

