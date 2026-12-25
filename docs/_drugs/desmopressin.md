---
layout: default
title: Desmopressin
parent: Model Prediction Only (L5)
nav_order: 244
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-24
description: "Desmopressin: predicted new indication Congenital prothrombin deficiency (evidence level L5). Approved use: Hereditary von Willebrand disease (also von Willebrand disease…"
monitor_inn: "Desmopressin"
predicted_indications: ["congenital prothrombin deficiency", "inherited thrombophilia", "Glanzmann thrombasthenia", "primary release disorder of platelets", "Scott syndrome", "flood factor deficiency"]
---

# Desmopressin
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

## Desmopressin: From von Willebrand Disease to Congenital Prothrombin Deficiency
{: .text-alpha }

## One-Sentence Summary

Desmopressin is a synthetic vasopressin analogue originally used for hereditary von Willebrand disease, hemophilia A (including symptomatic female carriers) and nocturnal enuresis.
The TxGNN model's top-ranked prediction is **congenital prothrombin deficiency** (score 0.9970), but it has **no clinical trials** and only **1 general review** behind it, and the mechanism does not hold up.
The best-supported option among the ten predictions is a different one: **primary release disorder of platelets**, with one pediatric cohort study and a 2023 review.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Hereditary von Willebrand disease (also von Willebrand disease, hemophilia, nocturnal enuresis) |
| Predicted New Indication | Congenital prothrombin deficiency |
| TxGNN Prediction Score | 0.9970 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (10 of 10) – CDSCO approval status is not included in this data |
| Number of Listed Products | 10 (valid: 10) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for desmopressin: "Desmopressin acetate increases plasma levels of factor VIII activity in patients with hemophilia and von Willebrand's disease Type I. The antidiuretic effects of desmopressin acetate are mediated by stimulation of vasopressin 2 (V2) receptors, thereby increasing water re-absorption in the kidney, and hence reducing urine production. Desmopressin acetate is a replacement hormone for antidiuretic hormone in the treatment of central diabetes insipidus." ([DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244), label version 2022-09-28; accessed 2026-11-19.) Based on known information, desmopressin is a vasopressin analogue that raises plasma von Willebrand factor (VWF) and factor VIII. Its efficacy in von Willebrand disease and mild hemophilia A is established.

For the top-ranked prediction, **congenital prothrombin deficiency**, this mechanism does not apply. Prothrombin (factor II) levels are not affected by desmopressin, so there is no plausible way for it to correct this deficiency. The only linked paper is a 1993 general review of inherited bleeding disorders. The high score (0.9970) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence.

Across the ten predictions, the picture is mixed:

- **Most plausible:** *Primary release disorder of platelets* (L3). VWF release and improved platelet adhesion may partly compensate for granule-release defects (storage pool and aspirin-like disorders). Evidence is small and non-randomized, and responses are variable.
- **Research questions only:** *Glanzmann thrombasthenia* (L4) and *bleeding diathesis due to a collagen receptor defect* (L4). Desmopressin does not correct the underlying defects. In Glanzmann thrombasthenia it is at most an adjunct for mild bleeding.
- **Safety signals rather than benefits:** *Inherited thrombophilia*, *thrombocytopenic purpura* (including TTP) and *pseudo-von Willebrand disease* (platelet-type). Desmopressin-induced VWF release may worsen these conditions. Case reports describe desmopressin-induced or worsened TTP.
- **Likely artifacts:** *Flood factor deficiency* (not an established disease name), *Scott syndrome* and *hereditary thrombocytosis with transverse limb defect*. These have no supporting evidence of desmopressin use.

## Clinical Trial Evidence

Currently no related clinical trials registered for any of the ten predicted indications.

## Literature Evidence

**Top-ranked prediction (congenital prothrombin deficiency)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [7684674](https://pubmed.ncbi.nlm.nih.gov/7684674/) | 1993 | Review | Drugs | General review of treatment options for inherited bleeding disorders; no specific evidence for desmopressin in prothrombin deficiency |

**Best-supported prediction (primary release disorder of platelets)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36656570](https://pubmed.ncbi.nlm.nih.gov/36656570/) | 2023 | Review | Eur J Haematol | Desmopressin releases VWF and FVIII, enhances platelet adhesion and shortens bleeding time. Effective in mild hemophilia A, certain VWD subtypes, uremia and liver disease. Use can be complicated by hyponatremia and, rarely, arterial thrombotic events |
| [21509710](https://pubmed.ncbi.nlm.nih.gov/21509710/) | 2011 | Cohort | Klin Padiatr | Effect of desmopressin on primary hemostasis in children with aspirin-like defect (hereditary thrombocytopathy) |
| [23051555](https://pubmed.ncbi.nlm.nih.gov/23051555/) | 2013 | Cohort | Haemophilia | Increased amounts of VWF bound to microparticles after desmopressin infusion; may help explain effects in platelet disorders |
| [22057877](https://pubmed.ncbi.nlm.nih.gov/22057877/) | 2011 | Case report | Hamostaseologie | Therapy-refractory menorrhagia as first manifestation of Hermansky-Pudlak syndrome (platelet storage pool defect) |
| [22726100](https://pubmed.ncbi.nlm.nih.gov/22726100/) | 2012 | Review | Haemophilia | Overview of inherited platelet disorders |

**Other predictions: key items**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [10509036](https://pubmed.ncbi.nlm.nih.gov/10509036/) | 1999 | Not classified | Haematologica | In vitro and ex vivo effects of desmopressin on platelet function (Glanzmann thrombasthenia prediction) |
| [16444446](https://pubmed.ncbi.nlm.nih.gov/16444446/) | 2006 | Case report | Clin Appl Thromb Hemost | Dental extraction in a patient with Glanzmann thrombasthenia: desmopressin was ineffective, and bleeding was controlled with recombinant factor VIIa |
| [1785670](https://pubmed.ncbi.nlm.nih.gov/1785670/) | 1991 | Cohort | Am J Pediatr Hematol Oncol | Desmopressin plus ethamsylate synergistically shortened bleeding time in 12 patients with constitutional bleeding disorders who did not respond to desmopressin alone |
| [22726101](https://pubmed.ncbi.nlm.nih.gov/22726101/) | 2012 | Review | Haemophilia | Treatment of inherited platelet disorders; platelet transfusion is frequently needed in severe cases |
| [15499705](https://pubmed.ncbi.nlm.nih.gov/15499705/) | 2004 | Case report | Thromb Haemost | **Safety signal:** worsening of TTP symptoms after desmopressin |
| [21921792](https://pubmed.ncbi.nlm.nih.gov/21921792/) | 2011 | Case report | Blood Coagul Fibrinolysis | **Safety signal:** Moschcowitz-like syndrome (TTP-like) after desmopressin for postpartum hemorrhage |
| [16460464](https://pubmed.ncbi.nlm.nih.gov/16460464/) | 2006 | Case report | J Thromb Haemost | Link between desmopressin use for nocturnal enuresis and inherited TTP (Upshaw-Schulman syndrome) |
| [12109311](https://pubmed.ncbi.nlm.nih.gov/12109311/) | 2002 | Case report | Ned Tijdschr Geneeskd | **Safety signal:** a trial dose of desmopressin caused severe thrombocytopenia in a patient with VWD type 2B |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 59224 | Dpressin Nasal Spray | Packet of 5 ml Nasal Spray | Valid |
| 59569 | Dpressin 0.1mg Tablet | Strip of 10 tablets | Valid |
| 59946 | D Void Tablet | Strip of 10 tablets | Valid |
| 63544 | Dessin Nasal Spray | Pump bottle of 5 ml Nasal Spray | Valid |
| 133549 | Minirin 0.1mg Tablet | Bottle of 15 tablets | Valid |
| 133872 | Minirin Melt 60mcg Tablet MD | Strip of 10 tablet md | Valid |
| 133878 | Minirin Nasal Spray | Packet of 2.5 ml Nasal Spray | Valid |
| 133960 | Minirin 0.2mg Tablet | Strip of 30 tablets | Valid |
| 134712 | Minirin Melt 120mcg Tablet | Strip of 10 tablets | Valid |
| 136924 | Minirin Melt 0.1mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, desmopressin is recorded as oral tablets (including melt/orally disintegrating forms) and nasal sprays. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text was not available for any of them.

<!-- review:begin in-lic-20261201s-desmopressin-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Ten valid single-ingredient registrations are on record in total, covering oral tablets (including melt/orally disintegrating forms) and nasal sprays." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-desmopressin-1 -->

<!-- review:begin in-lf-20261225-desmopressin-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Desmopressin the data hold 10 product entries; entries not marked as discontinued: 10; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 4 |
| Pack and dosage form | bottle of 15 tablets | 1 |
| Pack and dosage form | strip of 10 tablet md | 1 |
| Pack and dosage form | strip of 30 tablets | 1 |
| Pack and dosage form | packet of 2.5 ml Nasal Spray | 1 |
| Pack and dosage form | packet of 5 ml Nasal Spray | 1 |
| Pack and dosage form | pump bottle of 5 ml Nasal Spray | 1 |
| Strength (first ingredient only, as recorded) | Desmopressin (0.1mg) | 3 |
| Strength (first ingredient only, as recorded) | Desmopressin (0.2mg) | 2 |
| Strength (first ingredient only, as recorded) | Desmopressin (0.1mg/ml) | 2 |
| Strength (first ingredient only, as recorded) | Desmopressin (120mcg) | 1 |
| Strength (first ingredient only, as recorded) | Desmopressin (0.06mg) | 1 |
| Strength (first ingredient only, as recorded) | Desmopressin (0.01% w/v) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 10 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-desmopressin-1 -->

## Safety Considerations

- **Contraindications and disease associations (knowledge graph, not label text):** hypertension and hypertensive disorder, coronary artery disease, impaired renal function, cystic fibrosis, water intoxication, polydipsia, dipsogenic diabetes insipidus, allergic and vasomotor rhinitis, common cold, pharyngitis, respiratory tract infection, and von Willebrand disease (the last likely refers to specific subtypes such as type 2B).
- **Drug interactions:** 172 interactions were identified. Major interactions are with corticosteroids: hydrocortisone, triamcinolone, dexamethasone, beclomethasone, betamethasone, budesonide, prednisolone and prednisone. Moderate interactions include epinephrine, loperamide, morphine, opium and chlorpropamide. Aspirin is a minor interaction.
- **Literature-based safety signals:**
  - Hyponatremia and rarely arterial thrombotic events (2023 review).
  - Worsening or induction of TTP-like syndromes.
  - Severe thrombocytopenia in VWD type 2B.
  
  These signals bear directly on three of the ten predictions (inherited thrombophilia, thrombocytopenic purpura, pseudo-von Willebrand disease).

Package insert warnings and contraindications were not available for this report. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, congenital prothrombin deficiency, has no clinical trials, one general review, and no plausible mechanism, since desmopressin does not raise prothrombin. Across all ten predictions there are no registered clinical trials. Three predictions carry safety signals of possible harm, and several others probably reflect similarities the TxGNN model (deep learning) learned between related diseases, not biological evidence. The only prediction with meaningful support is primary release disorder of platelets (L3), and that evidence is small, non-randomized and variable.

**To proceed, the following is needed:**
- Shift the focus from the top-ranked prediction to **primary release disorder of platelets**. Plan a prospective, controlled study of desmopressin response in storage pool and aspirin-like disorders, with a desmopressin challenge test before use.
- Treat Glanzmann thrombasthenia and collagen receptor defects as research questions only, with desmopressin positioned at most as an adjunct.
- Flag thrombotic thrombocytopenic purpura, inherited thrombophilia and platelet-type (pseudo-) von Willebrand disease as **cautions, not opportunities**, in any repurposing plan.
- Verify the disease definition of "flood factor deficiency" before any assessment.
- Obtain package insert warnings and contraindications from the India regulatory sources, as well as approved indication text for the ten registrations.
- Obtain detailed mechanism of action data from DrugBank.
- Define a monitoring plan for hyponatremia (sodium and fluid restriction) and for thrombotic risk in any new population.

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ddavp (desmopressin acetate) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=651f6fee-a2c7-431b-8d5d-58b156c72244) |
| 2026-12-01 | "Ten valid single-ingredient registrations are on record in total, covering oral tablets (i" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 10 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

