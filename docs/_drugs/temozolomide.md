---
layout: default
title: Temozolomide
parent: Model Prediction Only (L5)
nav_order: 813
evidence_level: L5
indication_count: 1
monitor_inn: "Temozolomide"
predicted_indications: ["cauda equina neoplasm"]
last_modified_at: 2026-11-24
description: "Temozolomide: predicted new indication Cauda equina neoplasm (evidence level L5). Approved use: Anaplastic astrocytoma, astrocytoma (excluding glioblastoma)…"
---

# Temozolomide
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **1** 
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

## Temozolomide: From Glioma to Cauda Equina Neoplasm
{: .text-alpha }

## One-Sentence Summary

Temozolomide is an oral alkylating chemotherapy drug. The knowledge graph records it for anaplastic astrocytoma, astrocytoma (excluding glioblastoma) and brain glioblastoma.
The TxGNN model predicts it may be effective for **cauda equina neoplasm**, but the evidence is thin: **no registered clinical trials** and only **3 case reports**, of which just one concerns a tumour of this type (a spinal myxopapillary ependymoma).

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Anaplastic astrocytoma, astrocytoma (excluding glioblastoma), brain glioblastoma (relations recorded in the knowledge graph; the licence records compiled for this report contain no indication text) |
| Predicted New Indication | Cauda equina neoplasm |
| TxGNN Prediction Score | 0.9930 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

Temozolomide is an oral DNA alkylating agent. It methylates guanine (O6 and N7 positions) and adenine (N3 position), and it crosses the blood-brain barrier, so it is active in tumours of the central nervous system. This description comes from general knowledge of temozolomide pharmacology. According to the Mechanism of Action section of the US FDA-approved prescribing information for temozolomide: "Temozolomide is not directly active but undergoes rapid nonenzymatic conversion at physiologic pH to the reactive compound 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide (MTIC). The cytotoxicity of MTIC is thought to be primarily due to DNA alkylation, mainly at the O 6 and N 7 positions of guanine, which causes DNA double strand breaks and results in programmed cell death." ([DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56), label version 2026-02-20; accessed 2026-11-19.)

Cauda equina neoplasms are mostly myxopapillary ependymomas, which are glial-derived tumours of the filum terminale and conus region. Because gliomas and these tumours share a glial origin, a plausible biological link exists. Activity is likely to depend on MGMT promoter methylation status, which is not reported in the available evidence.

The high TxGNN score (0.993) is a computational prediction only and is not clinical evidence.

---

## Clinical Trial Evidence

Currently no related clinical trials registered.

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [29270703](https://pubmed.ncbi.nlm.nih.gov/29270703/) | 2018 | Case report | Eur Spine J | Remarkable response to temozolomide in a recurrent spinal myxopapillary ependymoma with cerebrospinal dissemination |
| [42760727](https://pubmed.ncbi.nlm.nih.gov/42760727/) | 2026 | Case report | Medicine | Nasal NUT carcinoma managed with multimodal treatment including radiotherapy; not a cauda equina tumour |
| [18706663](https://pubmed.ncbi.nlm.nih.gov/18706663/) | 2009 | Case report | Neuro-Chirurgie | Cryptococcal infection in a child treated for pontine glioma; not a study of cauda equina neoplasm |

Only the first report relates to a tumour of this type, and it is a single case. It is a related condition (spinal myxopapillary ependymoma) rather than a study of cauda equina neoplasm as a defined disease. No cited study directly addresses the predicted disease, so the evidence level is capped at L5.

---

<!-- review:begin in-lt-20261225-temozolomide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Temozolomide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01480479](https://clinicaltrials.gov/study/NCT01480479) | Phase III Study of Rindopepimut/GM-CSF in Patients With Newly Diagnosed Glioblastoma | Phase 3 | Completed | 745 | City Cancer Centre, Vijayawada · HCG - Bangalore Institute of Oncology, Bangalore · Amrita Institute of Medical Sciences and Research Centre, Kochi and 8 more | 2011-11 – 2016-11 |
| [NCT04919226](https://clinicaltrials.gov/study/NCT04919226) | Lutetium 177Lu-Edotreotide Versus Best Standard of Care in Well-differentiated Aggressive Grade-2 and Grade-3 GastroEnteroPancreatic NeuroEndocrine Tu… | Phase 3 | Active Not Recruiting | 259 | HCG Cancer Centre, Medical Oncology · All India Institute Of Medical Sciences, Nuclear Medicine · Tata Memorial Hospital, Nuclear Medicine & Molecular Imaging | 2021-12-21 – 2027-09 |
| [NCT00068952](https://clinicaltrials.gov/study/NCT00068952) | Study of IV Edotecarin Vs Temozolomide or Carmustine (BCNU) or Lomustine (CCNU) in Patients With Glioblastoma Multiforme | Phase 3 | Completed | 118 | Pfizer Investigational Site | 2003-08 – 2006-03 |
| [NCT00761280](https://clinicaltrials.gov/study/NCT00761280) | Efficacy and Safety of AP 12009 in Patients With Recurrent or Refractory Anaplastic Astrocytoma or Secondary Glioblastoma | Phase 3 | Terminated | 27 | Manipal Hospital & Manipal Institute for Neurological Disorders · NIMHANS · BGS Global Hospital and 9 more | 2008-12 – 2012-06 |
| [NCT00431561](https://clinicaltrials.gov/study/NCT00431561) | Phase IIb Clinical Trial With TGF-β2 Antisense Compound AP 12009 for Recurrent or Refractory High-grade Glioma | Phase 2 | Completed | 141 | Department of Neurosurgery, Amrita Institute of Medical Sciences & Research Centre · Sree Chitra Tirunal Institute for Medical Sciences & Technology, Department of Neurosurgery · Manipal Hospital; Manipal Institute for Neurological Disorders and 5 more | 2003-04 – 2009-03 |
| [NCT03709680](https://clinicaltrials.gov/study/NCT03709680) | Study Of Palbociclib Combined With Chemotherapy In Pediatric Patients With Recurrent/Refractory Solid Tumors | Phase 2 | Completed | 128 | Artemis hospital · All India Institute of Medical Sciences · Rajiv Gandhi Cancer Institute And Research Centre | 2019-05-24 – 2025-08-06 |
| [NCT01587144](https://clinicaltrials.gov/study/NCT01587144) | Safety and Efficacy Study of Lucanthone When Used in Combination With Temozolomide(TMZ) and Radiation to Treat Glioblastoma Multiforme(GBM) | Phase 2 | Terminated | 18 | Gujarat Cancer Research Institute · Jaslok Hospital & Research Centre · Bhagwan Mahaveer Cancer Hospital & Reseach Centre and 1 more | 2012-06-19 – 2013-04-15 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 7 trials found, 7 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-temozolomide-1 -->

## India Market Information

At least 20 single-ingredient licences are recorded (the list may be partial). The licence records compiled for this report contain no approved-indication text.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 7918 | Axiotem 100 Capsule | Bottle of 5 capsules | Valid |
| 95657 | Gliotem 100mg Capsule | Strip of 1 Capsule | Valid |
| 96306 | Gliotem 250mg Capsule | Strip of 1 Capsule | Valid |
| 97154 | Gliotem 20mg Capsule | Strip of 5 capsules | Valid |
| 98879 | Gliotaz 100mg Capsule | Strip of 5 capsules | Valid |
| 148828 | Myzotem 250mg Capsule | Strip of 5 capsules | Valid |
| 153980 | Nublast 250mg Capsule | Strip of 5 capsules | Valid |
| 158477 | Nublast 20mg Capsule | Strip of 5 capsules | Valid |
| 217387 | Temotero 250 Capsule | Strip of 5 capsules | Valid |
| 217621 | TEMOZAM 20 MG CAPSULE | Strip of 5 capsules | Valid |
| 218859 | Temozol 100 Capsule | Bottle of 5 capsules | Valid |
| 220212 | Temotide 100mg Tablet | Strip of 5 tablets | Valid |
| 220213 | TEMOZAM 100 MG CAPSULE | Strip of 5 capsules | Valid |
| 221504 | Temonat 100mg Capsule | Strip of 5 capsules | Valid |
| 223951 | Temo GBM 250mg Capsule | Bottle of 5 capsules | Valid |
| 225370 | Temokem 100mg Injection | Packet of 5 injections | Valid |
| 226571 | Tolmd 2.5mg Tablet | Strip of 10 tablets | Valid |
| 227293 | Temospan 250 Capsule | Bottle of 5 capsules | Valid |
| 228645 | Temoblast 250mg Capsule | Strip of 5 capsules | Valid |
| 229169 | Temotrust 250mg Capsule | Strip of 5 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Products are available as oral capsules and tablets, and as an injection.

---

<!-- review:begin in-lf-20261225-temozolomide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Temozolomide the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 5 capsules | 11 |
| Pack and dosage form | bottle of 5 capsules | 4 |
| Pack and dosage form | strip of 1 Capsule | 2 |
| Pack and dosage form | strip of 5 tablets | 1 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Pack and dosage form | packet of 5 injections | 1 |
| Strength (first ingredient only, as recorded) | Temozolomide (250mg) | 8 |
| Strength (first ingredient only, as recorded) | Temozolomide (100mg) | 8 |
| Strength (first ingredient only, as recorded) | Temozolomide (20mg) | 3 |
| Strength (first ingredient only, as recorded) | Temozolomide (2.5mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-temozolomide-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (alkylating agent) |
| Myelosuppression Risk | High. The knowledge graph records contraindication relations with neutropenia, thrombocytopenia, pancytopenia, lymphopenia, anaemia and aplastic anaemia |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Complete blood count with differential, liver function |
| Handling Protection | Must follow cytotoxic drug handling regulations |

---

## Safety Considerations

- **Contraindication relations recorded in the knowledge graph** (not label text): liver failure, thrombocytopenia, neutropenia, agranulocytosis, anaemia, macrocytic anaemia, pneumocystosis, pancytopenia, lymphopenia, myelodysplastic syndrome, idiopathic aplastic anaemia, aplastic anaemia.
- **Drug Interactions**: 320 interactions are recorded in total. The only graded ones in the list reviewed are Naltrexone (Moderate) and Levofloxacin (Minor). Others, such as Metformin, Omeprazole, Prednisone and Morphine, have no graded severity.

Please refer to the package insert for warnings and labelled contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction is biologically plausible, since the tumour is glial-derived and temozolomide penetrates the CNS. However, the only supporting clinical evidence is a single case report in a related condition, with no registered trials. The label-based safety information is also missing.

**To proceed, the following is needed:**
- Clinical studies directly addressing cauda equina neoplasm, such as case series or prospective trials in myxopapillary ependymoma
- MGMT promoter methylation data for these tumours
- Package insert warnings, contraindications and approved indication text for the Indian licences
- Detailed mechanism-of-action data
- A myelosuppression monitoring plan for this patient population

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-20 | "Detailed mechanism-of-action data were not available in the data compiled for this report, so this description comes from general knowledge of temozolomide pharmacology" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt (revised 2026-11-20; earlier version kept in the record) | [DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 7 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

