---
layout: default
title: Imatinib
parent: Model Prediction Only (L5)
nav_order: 425
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
description: "Imatinib: predicted new indication Heart fibrosarcoma (evidence level L5). In India: at least 20 listed products"
---

# Imatinib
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

## Imatinib: Heart fibrosarcoma
{: .text-alpha }

## One-Sentence Summary

Imatinib is a tyrosine kinase inhibitor originally used for BCR-ABL1-positive chronic myelogenous leukemia, gastrointestinal stromal tumor (GIST), dermatofibrosarcoma protuberans and several related conditions.
The TxGNN model's top-ranked prediction is **heart fibrosarcoma**, but for this specific indication the evidence is very thin: **no clinical trials** and **only 1 publication** (a 2008 commentary), so the prediction rests mainly on the model score.
The more evidence-supported directions among the top 10 predictions are **liposarcoma** (3 Phase 1/2 or Phase 2 trials) and **fibroblastic neoplasm** (largely dermatofibrosarcoma protuberans, which is already an approved use).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Heart fibrosarcoma |
| TxGNN Prediction Score | 0.9994 |
| Evidence Level | L5 (heart fibrosarcoma); L2 for the best-supported alternative, liposarcoma |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for imatinib: "Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia." ([DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b), label version 2026-07-13; accessed 2026-11-19.) Based on widely known pharmacology, imatinib inhibits the BCR-ABL, KIT and PDGFR tyrosine kinases. Its efficacy in CML and GIST is established, and these kinases drive growth in those diseases.

The link to heart fibrosarcoma is indirect. In dermatofibrosarcoma protuberans (DFSP), a fibroblastic tumour, the COL1A1-PDGFB fusion causes constitutive PDGFR activation, which imatinib blocks. This makes a plausible but unverified connection to fibroblastic sarcomas in general. The only literature linked to heart fibrosarcoma is a 2008 commentary on new imatinib indications, which does not address cardiac tumours directly.

The fit is weaker for several other predicted sarcomas. Conventional fibrosarcoma generally lacks the COL1A1-PDGFB fusion. Liposarcoma is mainly driven by MDM2/CDK4 amplification, low grade fibromyxoid sarcoma by FUS-CREB3L2 fusions, myxoid liposarcoma by FUS-DDIT3 fusions, and rhabdoid tumors by SMARCB1 loss. None of these has an established dependence on imatinib's targets. Any benefit would probably be limited to KIT/PDGFR-positive subsets, so molecular confirmation of target dependence would be essential before extrapolating.

---

## Clinical Trial Evidence

No clinical trials are registered for heart fibrosarcoma. The trials below were retrieved for other top-10 predictions and are relevant only by analogy.

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00031915](https://clinicaltrials.gov/study/NCT00031915) | Phase 2 | Completed | Not reported | Imatinib in metastatic or unresectable soft tissue and bone sarcoma (liposarcoma prediction); subtype results not available |
| [NCT00006357](https://clinicaltrials.gov/study/NCT00006357) | Phase 1/2 | Completed | 91 | Dose-finding and efficacy of STI571 (imatinib) in recurrent or refractory soft tissue sarcoma (liposarcoma prediction); no liposarcoma-specific results |
| [NCT00154388](https://clinicaltrials.gov/study/NCT00154388) | Phase 2 | Completed | 185 | Exploratory basket study in life-threatening rare malignancies with imatinib-sensitive kinases (cited for kidney fibrosarcoma and liposarcoma); no organ-specific results |

---

## Literature Evidence

**Heart fibrosarcoma (the top prediction)**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire International | Commentary on new imatinib indications; evidence described as not robust, and not specific to cardiac tumours |

**Supporting literature from related predictions**

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [39904126](https://pubmed.ncbi.nlm.nih.gov/39904126/) | 2025 | Guideline | Eur J Cancer | European interdisciplinary guideline update on DFSP diagnosis and treatment |
| [19451433](https://pubmed.ncbi.nlm.nih.gov/19451433/) | 2009 | Phase 2 trial | J Clin Oncol | Multicenter Phase 2 trial of imatinib across 10 sarcoma subtypes using a Bayesian model |
| [42062942](https://pubmed.ncbi.nlm.nih.gov/42062942/) | 2026 | Cohort | BMC Cancer | 153 Chinese DFSP patients; Mohs surgery plus postoperative imatinib |
| [25852058](https://pubmed.ncbi.nlm.nih.gov/25852058/) | 2015 | Preclinical | Mol Cancer Ther | CDKN2A/p16 loss implicates CDK4 as a target in imatinib-resistant DFSP |
| [40558511](https://pubmed.ncbi.nlm.nih.gov/40558511/) | 2025 | Preclinical | Cells | Patient-derived cell line profiling predicts imatinib sensitivity in DFSP |
| [30901500](https://pubmed.ncbi.nlm.nih.gov/30901500/) | 2019 | Preclinical | Drug Dev Res | Imatinib plus dexketoprofen liposomes against fibrosarcoma (weak supporting signal) |
| [12702540](https://pubmed.ncbi.nlm.nih.gov/12702540/) | 2003 | Report | Ann Oncol | Potential use of imatinib in c-KIT-expressing ocular melanoma and liposarcoma |
| [16158966](https://pubmed.ncbi.nlm.nih.gov/16158966/) | 2005 | Study | Anticancer Res | c-kit expression in dedifferentiated and well-differentiated liposarcomas |
| [36999599](https://pubmed.ncbi.nlm.nih.gov/36999599/) | 2023 | Review | J Surg Oncol | Surgical management of DFSP; imatinib used in advanced or unresectable disease |
| [15794712](https://pubmed.ncbi.nlm.nih.gov/15794712/) | 2005 | Review | Expert Opin Drug Saf | Development and application of imatinib |

---

<!-- review:begin in-lt-20261225-imatinib-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Imatinib is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT02735707](https://clinicaltrials.gov/study/NCT02735707) | Randomized, Embedded, Multifactorial Adaptive Platform Trial for Community- Acquired Pneumonia | Phase 3 | Recruiting | 20000 | Apollo Main Hospital · Apollo First Med Hospital · Apollo Vanagaram Hospital and 1 more | 2016-04-11 – 2029-02 |
| [NCT07585266](https://clinicaltrials.gov/study/NCT07585266) | A Study to Investigate Velzatinib Compared With Imatinib in Adult Participants With Previously Untreated Metastatic and/or Unresectable Gastrointestin… | Phase 3 | Recruiting | 800 | GSK Investigational Site | 2026-07-27 – 2032-09-28 |
| [NCT00481247](https://clinicaltrials.gov/study/NCT00481247) | A Phase III Study of Dasatinib vs Imatinib in Patients With Newly Diagnosed Chronic Phase Chronic Myeloid Leukemia | Phase 3 | Completed | 547 | Local Institution | 2007-09 – 2015-12 |
| [NCT00574873](https://clinicaltrials.gov/study/NCT00574873) | Compare Bosutinib To Imatinib In Subjects With Newly Diagnosed Chronic Phase Philadelphia Chromosome Positive CML | Phase 3 | Completed | 502 | Tata Memorial Center, Tata Memorial Hospital · Advanced Centre for Treatment, Research and Education in Cancer · Jehangir Clinical Development Centre, and 2 more | 2008-02-05 – 2015-05-27 |
| [NCT04971226](https://clinicaltrials.gov/study/NCT04971226) | A Study of Oral Asciminib Versus Other TKIs in Adult Patients With Newly Diagnosed Ph+ CML-CP | Phase 3 | Active Not Recruiting | 405 | Novartis Investigative Site | 2021-10-06 – 2031-01-18 |
| [NCT03112603](https://clinicaltrials.gov/study/NCT03112603) | A Study of Ruxolitinib vs Best Available Therapy (BAT) in Patients With Steroid-refractory Chronic Graft vs. Host Disease (GvHD) After Bone Marrow Tra… | Phase 3 | Completed | 330 | Novartis Investigative Site | 2017-06-29 – 2022-12-15 |
| [NCT00802841](https://clinicaltrials.gov/study/NCT00802841) | Randomized Phase Lll Study of Imatinib Dose Optimization vs Nilotinib in CML Patients With Suboptimal Response to Imatinib | Phase 3 | Completed | 191 | Novartis Investigative Site | 2009-05 – 2014-07 |
| [NCT02103322](https://clinicaltrials.gov/study/NCT02103322) | Comparative Bioequivalence Study in Adult Patients Suffering From Chronic Myeloid Leukemia & Gastrointestinal Stromal Tumor Under Fed Conditions | Phase 2/3 | Completed | 48 | Kailash Cancer Hospital & Research Centre · Srinivasam Cancer Care Hospitals India Pvt. · Karnataka Caner Hospital and 2 more | 2014-02 – 2014-06 |
| [NCT01172548](https://clinicaltrials.gov/study/NCT01172548) | Safety and Efficacy Evaluation of Two Year Imatinib Treatment in Adjuvant Gastrointestinal Stromal Tumor (GIST) | Phase 2 | Completed | 132 | Novartis Investigative Site | 2008-08 – 2014-03 |
| [NCT04953052](https://clinicaltrials.gov/study/NCT04953052) | A Randomized Study to Investigate the Effect of Intravenous Imatinib on the Amount of Oxygen in the Lungs and Blood of Adults With COVID-19 Needing Me… | Phase 2 | Withdrawn | 0 | Sir Sayajirao General Hospital (SSG Hospital), Medical College Baroda, Jail Road Indira Avenue)Anandpura · St George's Hospital, P D Mello Road, Fort Road, CST Terminal, · Government Medical College and Hospital and 5 more | 2021-10-14 – 2022-11-30 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 10 trials found, 10 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-imatinib-1 -->

## India Market Information

Imatinib is listed in the Indian Medicine Dataset; the Quick Overview and the product table under India Market Information show the current number and status of the product records. The approved indication text is not recorded in the licence data.

<!-- review:begin in-lic-20261201p-imatinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Imatinib is marketed in India with 20 valid single-ingredient registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-imatinib-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 38616 | Chemotinib 400mg Tablet | Strip of 10 tablets | Valid |
| 80605 | Entinib 100mg Tablet | Strip of 10 tablets | Valid |
| 81694 | Entinib 400mg Tablet | Strip of 10 tablets | Valid |
| 95895 | Glivec 100mg Tablet | Strip of 10 tablets | Valid |
| 100962 | Gleevac 100mg Tablet | Bottle of 60 tablets | Valid |
| 107956 | Imat 400 Tablet | Strip of 10 tablets | Valid |
| 108048 | Imatib 100 Tablet | Strip of 10 tablets | Valid |
| 109296 | Imat 100mg Tablet | Strip of 10 tablets | Valid |
| 109575 | Imatova 400mg Tablet | Strip of 10 tablets | Valid |
| 111040 | Imatinate 400 Capsule | Bottle of 10 capsules | Valid |
| 111287 | Imarech Tablet | Strip of 10 tablets | Valid |
| 111302 | Imalek 400mg Tablet | Strip of 10 tablets | Valid |
| 111456 | Imatero 100mg Tablet | Strip of 10 tablets | Valid |
| 111604 | Imatumor 400mg Tablet | Strip of 10 tablets | Valid |
| 112593 | Imashil 100mg Tablet | Strip of 10 tablets | Valid |
| 131261 | Leukanib 100mg Tablet | Strip of 10 tablets | Valid |
| 145618 | Matnib 400mg Tablet | Strip of 10 tablets | Valid |
| 146343 | Mesylonib 100mg Tablet | Strip of 10 tablets | Valid |
| 205221 | Stritinib 400mg Tablet | Strip of 10 tablets | Valid |
| 231785 | Unitinib 400mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All products are oral (tablets or capsules).

---

<!-- review:begin in-lf-20261225-imatinib-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Imatinib the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 17 |
| Pack and dosage form | bottle of 10 capsules | 1 |
| Pack and dosage form | strip of 10 capsules | 1 |
| Pack and dosage form | bottle of 60 tablets | 1 |
| Strength (first ingredient only, as recorded) | Imatinib mesylate (400mg) | 11 |
| Strength (first ingredient only, as recorded) | Imatinib mesylate (100mg) | 9 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-imatinib-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (tyrosine kinase inhibitor), not a conventional cytotoxic agent |
| Myelosuppression Risk | Please refer to the package insert; the knowledge graph flags thrombocytopenia, neutropenia and agranulocytosis as contraindication-related conditions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Handling Protection | Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Contraindication-related conditions (from the knowledge graph, not label text):** liver failure and liver disease, kidney disease, congestive heart failure and heart failure, coronary artery disease, heart valve disease, pericardial effusion, thrombocytopenia, neutropenia, agranulocytosis, anemia, hypertension, pulmonary edema, brain edema, diabetes mellitus, diabetic ketoacidosis, hyperbilirubinemia and Gilbert syndrome, active peptic ulcer disease, hypophosphatemia, obesity, and congenital heart disease. These should be verified against the official package insert.
- **Drug Interactions:** 675 interactions were identified. Major-level examples include **eliglustat** and **naloxegol**. Moderate-level examples include corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), pioglitazone, glimepiride, saxagliptin, aprepitant, morphine, cimetidine, clarithromycin, lansoprazole, dexlansoprazole, naltrexone, naldemedine and metreleptin.
- **Case report signal:** a case of imatinib-induced drug reaction with eosinophilia and systemic symptoms (DRESS) was reported in a DFSP patient, successfully managed with desensitization ([PMID 30096127](https://pubmed.ncbi.nlm.nih.gov/30096127/)).

Given the cardiac-related flags, extra caution applies if the heart is the disease site. Please refer to the package insert for full warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top prediction, heart fibrosarcoma, has no clinical trials and only one indirect commentary (evidence level L4), and the high model score (0.9994) is not corroborated by data. The best-supported alternatives are soft tissue sarcoma subsets (liposarcoma, L2, with Phase 2 trials but no subtype-specific results) and fibroblastic neoplasms driven by PDGFB (DFSP, already an approved use). The remaining predictions (familial Mediterranean fever, ovarian myxoid liposarcoma, familial rhabdoid tumor) are model-only (L5).

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India regulatory source (currently a blocking gap for safety screening)
- Detailed mechanism of action data
- Subtype-level results from the soft tissue sarcoma trials (NCT00031915, NCT00006357, NCT00154388) and the 10-subtype Phase 2 trial (PMID 19451433)
- Molecular confirmation of PDGFR/KIT dependence (e.g., PDGFB rearrangement) in any target tumour type
- A cardiac safety assessment, given the knowledge graph contraindication flags for heart disease

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-01 | "Imatinib is marketed in India with 20 valid single-ingredient registrations." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 10 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

