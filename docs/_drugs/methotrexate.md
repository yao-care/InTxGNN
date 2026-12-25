---
layout: default
title: Methotrexate
parent: Model Prediction Only (L5)
nav_order: 535
evidence_level: L5
indication_count: 7
last_modified_at: 2026-11-24
monitor_inn: "Methotrexate"
predicted_indications: ["pulmonary blastoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "Hodgkins lymphoma", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Methotrexate: predicted new indication Pulmonary blastoma (evidence level L5). In India: at least 20 listed products"
---

# Methotrexate
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **7** 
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

## Methotrexate: Pulmonary blastoma
{: .text-alpha }

## One-Sentence Summary

Methotrexate is an antifolate drug originally used for acute lymphoblastic leukemia, lymphomas (including non-Hodgkin lymphoma and mycosis fungoides), rheumatoid arthritis and psoriasis.
The TxGNN model's top-ranked prediction is **pulmonary blastoma**, but no clinical trials or publications were found for it, so this prediction rests on the model score alone.
Among the other top-10 predictions, **Hodgkin lymphoma** (44 trials, 20 publications, mostly indirect) and **rhabdomyosarcoma** (4 trials, 18 publications, including one Phase 2 trial of high-dose methotrexate) have more supporting data.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Pulmonary blastoma |
| TxGNN Prediction Score | 0.9945 |
| Evidence Level | L5 (model prediction only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

Other predictions in the top 10 (for context):

| Rank | Predicted Indication | Score | Evidence Level | Recommendation |
|---|---|---|---|---|
| 2 | Primary pulmonary lymphoma | 0.9945 | L5 | Hold |
| 4 | Well-differentiated fetal adenocarcinoma of the lung | 0.9942 | L5 | Hold |
| 5 | Hodgkin lymphoma | 0.9932 | L3 | Research question |
| 6 | Rhabdomyosarcoma | 0.9925 | L2 | Research question |
| 9 | Parameningeal embryonal rhabdomyosarcoma | 0.9921 | L5 | Hold |
| 10 | Botryoid-type embryonal rhabdomyosarcoma of the vagina | 0.9921 | L5 | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for methotrexate: "Methotrexate inhibits dihydrofolic acid reductase. Dihydrofolates must be reduced to tetrahydrofolates by this enzyme before they can be utilized as carriers of one-carbon groups in the synthesis of purine nucleotides and thymidylate." ([DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e), label version 2026-11-05; accessed 2026-11-19.) Based on general knowledge, methotrexate is an antifolate that inhibits dihydrofolate reductase (DHFR), which limits DNA synthesis in rapidly dividing cells. Its efficacy in leukemia and lymphoma is established, and mechanistically it could be applicable to other fast-proliferating tumours.

For **pulmonary blastoma** (rank 1), the data compiled for this report contain no trials, literature or mechanistic evidence. The high score (0.9945) comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. No specific link between methotrexate and this rare lung tumour is supported here, so the prediction should be treated as a hypothesis only.

For the better-supported predictions:

- **Primary pulmonary lymphoma:** Non-Hodgkin lymphoma is already an original indication, and high-dose methotrexate is used in extranodal large B-cell lymphoma and primary CNS lymphoma. The supplied literature is mostly case reports and general reviews, with no pulmonary-specific methotrexate evidence evident from the titles.
- **Hodgkin lymphoma:** The VBM regimen (vinblastine, bleomycin, methotrexate) plus radiotherapy has been studied in early-stage disease, with reported complete remission rates of 94–100%. Pulmonary toxicity was considerable in early trials. Most listed trials are mixed lymphoma or transplant studies in which methotrexate is a component or a GVHD agent.
- **Rhabdomyosarcoma:** A Phase 2 trial of high-dose methotrexate in untreated high-risk children (PMID 9329466) supports activity, but methotrexate is not a standard backbone agent in this disease.
- **Small cell lung carcinoma:** Historical regimens (1981–1992) used methotrexate in combination, but the listed trials concern non-small cell lung cancer, not SCLC.

---

## Clinical Trial Evidence

Pulmonary blastoma (rank 1): Currently no related clinical trials registered.

For the most evidence-supported predictions, representative trials are shown below.

**Hodgkin lymphoma (rank 5)**: 44 trials were retrieved; selected examples:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03206671](https://clinicaltrials.gov/study/NCT03206671) | Phase 3 | Active, not recruiting | 650 | NHL-BFM B-NHL 2013 protocol: role of rituximab in mature aggressive B-cell lymphoma in children (non-Hodgkin, not Hodgkin) |
| [NCT00002471](https://clinicaltrials.gov/study/NCT00002471) | Phase 2 | Completed | N/A | Intensive short-course combination chemotherapy in poor-risk non-lymphoblastic lymphoma and recurrent NHL |
| [NCT00290498](https://clinicaltrials.gov/study/NCT00290498) | Phase 2 | Completed | 67 | Rituximab-HCVAD alternating with rituximab-methotrexate-cytarabine vs R-CHOP in high-risk aggressive B-cell NHL |
| [NCT00005977](https://clinicaltrials.gov/study/NCT00005977) | Phase 3 | Completed | 83 | Dose intensification of methotrexate in advanced small non-cleaved cell NHL and B-cell ALL |
| [NCT00928018](https://clinicaltrials.gov/study/NCT00928018) | Phase 3 | Completed | 139 | Tacrolimus/sirolimus/methotrexate GVHD prophylaxis after transplant for lymphoma (methotrexate used for GVHD prevention, not antilymphoma activity) |
| [NCT00574496](https://clinicaltrials.gov/study/NCT00574496) | Phase 2 | Completed | 25 | Salvage chemotherapy then allogeneic transplant in high-risk or relapsed Hodgkin lymphoma |
| [NCT00045539](https://clinicaltrials.gov/study/NCT00045539) | Phase 2 | Completed | N/A | Methotrexate plus thiotepa in newly diagnosed primary CNS lymphoma |

None of these trials tests methotrexate specifically in Hodgkin lymphoma.

**Rhabdomyosarcoma (rank 6)**:

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00357084](https://clinicaltrials.gov/study/NCT00357084) | Phase 2 | Completed | 53 | Methotrexate plus glucocorticoids for acute GVHD after transplant (not tumour treatment; rhabdomyosarcoma relevance unverified) |
| [NCT00112645](https://clinicaltrials.gov/study/NCT00112645) | Phase 1 | Completed | 10 | Allogeneic transplant toxicity in pediatric solid tumours; methotrexate likely used for GVHD prophylaxis |

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03520842](https://clinicaltrials.gov/study/NCT03520842) | Phase 2 | Completed | 22 | Regorafenib plus oral methotrexate in KRAS-mutated NSCLC |
| [NCT05663866](https://clinicaltrials.gov/study/NCT05663866) | Phase 2 | Active, not recruiting | 68 | Methotrexate, dexamethasone or montelukast to prevent amivantamab infusion reactions (supportive care) |

---

## Literature Evidence

Pulmonary blastoma (rank 1): Currently no related literature available.

Selected publications for the better-supported predictions:

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [9329466](https://pubmed.ncbi.nlm.nih.gov/9329466/) | 1997 | Phase 2 trial | J Pediatr Hematol Oncol | High-dose methotrexate in untreated children and adolescents with high-risk unresectable or metastatic rhabdomyosarcoma |
| [14635074](https://pubmed.ncbi.nlm.nih.gov/14635074/) | 2003 | Clinical study | Cancer | VBM chemotherapy plus irradiation in early-stage favourable Hodgkin lymphoma (Italian lymphoma study group) |
| [21592816](https://pubmed.ncbi.nlm.nih.gov/21592816/) | 2012 | Review | Crit Rev Oncol Hematol | Nine small VBM trials: complete remission 94–100%, 5-year PFS 75–95%; pulmonary toxicity in early trials |
| [36614297](https://pubmed.ncbi.nlm.nih.gov/36614297/) | 2023 | Retrospective cohort | Int J Mol Sci | BOMP-EPI regimen (including methotrexate) in adult relapsed or metastatic rhabdomyosarcoma |
| [2991478](https://pubmed.ncbi.nlm.nih.gov/2991478/) | 1985 | Phase 3 | J Clin Oncol | MACC (methotrexate-containing) vs CCV/AV with radiotherapy in limited-stage small-cell lung carcinoma |
| [6284535](https://pubmed.ncbi.nlm.nih.gov/6284535/) | 1981 | Review | Eur J Respir Dis | Methotrexate among the commonly used agents in SCLC combination chemotherapy |
| [2983855](https://pubmed.ncbi.nlm.nih.gov/2983855/) | 1985 | Clinical study | Cancer | Adding methotrexate to VAC in 50 SCLC patients did not improve the incidence of complete response |
| [30842385](https://pubmed.ncbi.nlm.nih.gov/30842385/) | 2019 | Cohort | Rinsho Ketsueki | High-dose methotrexate plus rituximab in primary CNS lymphoma (6 patients) |
| [38720609](https://pubmed.ncbi.nlm.nih.gov/38720609/) | 2024 | Case report | Kyobu Geka | Primary pulmonary DLBCL arising from methotrexate-associated lymphoproliferative disorder |
| [32152484](https://pubmed.ncbi.nlm.nih.gov/32152484/) | 2020 | Review | Nat Rev Clin Oncol | Folate receptor α in oncology; general antifolate rationale |

Note that several papers describe methotrexate as a cause of lymphoproliferative disorders (including Hodgkin-like lesions), which is a safety signal rather than efficacy evidence.

---

<!-- review:begin in-lt-20261225-methotrexate-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Methotrexate is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00422227](https://clinicaltrials.gov/study/NCT00422227) | Study Comparing Etanercept With Usual DMARD Therapy in Subjects With Rheumatoid Arthritis in the Asia Pacific Region | Phase 4 | Completed | 300 | Bangalore · Hyderabaad · New Delhi | 2007-06 – 2009-03 |
| [NCT02644499](https://clinicaltrials.gov/study/NCT02644499) | Comparison of Combination Disease Modifying Antirheumatic Drugs With Methotrexate Therapy in Early Rheumatoid Arthritis | Phase 4 | Completed | 186 | Jawaharlal Institute of Postgraduate Medical Education & Research (JIPMER) | 2015-12-31 – 2017-09-15 |
| [NCT01187264](https://clinicaltrials.gov/study/NCT01187264) | Dose Ranging Study to Compare the Efficacy and Safety of Methotrexate in Plaque Type Psoriasis | Phase 4 | Completed | 100 | Postgraduate Institute of Medical Education and Research | 2008-08 – 2009-09 |
| [NCT01404429](https://clinicaltrials.gov/study/NCT01404429) | Study of Two Different Starting Doses of Methotrexate When Starting Treatment in Rheumatoid Arthritis | Phase 4 | Completed | 100 | New OPD Block, Rheumatology Clinic, Level 3 | 2011-05 – 2012-07 |
| [NCT06260904](https://clinicaltrials.gov/study/NCT06260904) | Efficacy and Safety of add-on Apremilast Versus add-on Methotrexate in Patients With Oral Lichen Planus | Phase 4 | Completed | 64 | AIIMS Bhubaneswar | 2024-01-26 – 2025-10-30 |
| [NCT05984381](https://clinicaltrials.gov/study/NCT05984381) | Efficacy and Safety of add-on Dapsone Versus add-on Methotrexate in Patients With Bullous Pemphigoid | Phase 4 | Completed | 62 | AIIMS Bhubaneswar | 2023-08-01 – 2025-04-01 |
| [NCT02248792](https://clinicaltrials.gov/study/NCT02248792) | Quality of Life of Patients With Psoriasis Treated With Methotrexate: Prospective, Randomized, Double-blind, Parallel Group Study. | Phase 4 | Unknown | 50 | Narayana Med College and Hospital | 2013-11 |
| [NCT01061736](https://clinicaltrials.gov/study/NCT01061736) | Evaluation of Sarilumab (SAR153191/REGN88) on Top of Methotrexate in Rheumatoid Arthritis Patients | Phase 2/3 | Completed | 1675 | Investigational Site Number 356015 · Investigational Site Number 356007 · Investigational Site Number 356003 and 9 more | 2010-03 – 2013-10 |
| [NCT01198002](https://clinicaltrials.gov/study/NCT01198002) | A Rheumatoid Arthritis Study in Participants on a Background Treatment of Methotrexate | Phase 3 | Terminated | 1041 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2010-12 – 2014-01 |
| [NCT00264537](https://clinicaltrials.gov/study/NCT00264537) | A Study of the Safety and Efficacy of Golimumab in Subjects With Rheumatoid Arthritis That Are Methotrexate-naive | Phase 3 | Completed | 637 | Bangalore · Lucknow Gpo · Secunderabad | 2005-12 – 2012-06 |
| [NCT01711359](https://clinicaltrials.gov/study/NCT01711359) | A Study in Participants With Moderate to Severe Rheumatoid Arthritis | Phase 3 | Completed | 588 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-11 – 2015-08 |
| [NCT00206219](https://clinicaltrials.gov/study/NCT00206219) | Head and Neck Phase III Iressa Versus Methotrexate Refractory: Iressa Versus Methotrexate (IMEX) | Phase 3 | Completed | 477 | Research Site | 2003-11 – 2007-09 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 28 trials found, 12 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-methotrexate-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved-indication text is not available in the data compiled for this report.

<!-- review:begin in-lic-20261201p-methotrexate-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 20 valid licenses, all for single-ingredient products." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-methotrexate-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 32303 | Beltrax 5mg Tablet | Strip of 10 tablets | Valid |
| 59688 | Dermotrex 7.5mg Tablet | Strip of 10 tablets | Valid |
| 60948 | Dermotrex 15mg Tablet | Strip of 10 tablets | Valid |
| 63999 | DavaIndia Methotrexate 7.5mg Tablet | Strip of 10 tablets | Valid |
| 67247 | DavaIndia Methotrexate 5mg Tablet | Strip of 10 tablets | Valid |
| 84059 | Folitrax 15 Tablet | Strip of 10 tablets | Valid |
| 106337 | Hitrex 15mg Injection | Vial of 1 ml Injection | Valid |
| 124876 | Leetrexate 2.5mg Tablet | Strip of 10 tablets | Valid |
| 133844 | Mext 7.5 Tablet | Strip of 10 tablets | Valid |
| 134442 | Mexate 7.5 Tablet | Strip of 4 tablets | Valid |
| 134864 | Meditrex 15mg Tablet | Strip of 10 tablets | Valid |
| 139555 | Merex 1000mg Injection | Vial of 10 ml Injection | Valid |
| 139811 | Mexate 2.5 Tablet | Strip of 10 tablets | Valid |
| 143291 | Methocel 500mg Injection | Vial of 5 ml Injection | Valid |
| 143912 | Mevotrex 2.5 Tablet | Strip of 10 tablets | Valid |
| 153521 | Nidtrex 7.5mg Tablet | Strip of 10 tablets | Valid |
| 155913 | Nidtrex 2.5mg Tablet | Strip of 10 tablets | Valid |
| 185645 | RA Mex 15mg Tablet | Strip of 10 tablets | Valid |
| 218647 | Trex 2.5mg Tablet | Strip of 10 tablets | Valid |
| 225140 | Trexglo 5mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Both oral tablets (2.5–15 mg) and injectables (15 mg to 1000 mg vials) are marketed, which covers low-dose and high-dose use.

---

<!-- review:begin in-lf-20261225-methotrexate-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Methotrexate the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 16 |
| Pack and dosage form | strip of 4 tablets | 1 |
| Pack and dosage form | vial of 5 ml Injection | 1 |
| Pack and dosage form | vial of 1 ml Injection | 1 |
| Pack and dosage form | vial of 10 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Methotrexate (7.5mg) | 5 |
| Strength (first ingredient only, as recorded) | Methotrexate (2.5mg) | 5 |
| Strength (first ingredient only, as recorded) | Methotrexate (15mg) | 5 |
| Strength (first ingredient only, as recorded) | Methotrexate (5mg) | 3 |
| Strength (first ingredient only, as recorded) | Methotrexate (500mg) | 1 |
| Strength (first ingredient only, as recorded) | Methotrexate (1000mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-methotrexate-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (antimetabolite, antifolate class) |
| Myelosuppression Risk | High at oncology doses; the knowledge graph lists contraindications including leukopenia, thrombocytopenia and anemia |
| Emetogenicity Classification | Low to moderate for oral low-dose use; moderate for high-dose intravenous use |
| Monitoring Items | CBC with differential, liver and renal function; methotrexate levels with high-dose regimens |
| Handling Protection | Must follow cytotoxic drug handling regulations. Please refer to the package insert warnings and precautions |

---

## Safety Considerations

- **Contraindications (model-derived associations, not label text)**: liver failure, liver disease, kidney disease, gallbladder disease, thrombocytopenia, leukopenia, anemia (including macrocytic anemia), peptic and gastric ulcer, ulcerative colitis, inflammatory bowel disease, interstitial lung disease, pulmonary fibrosis (including postinflammatory), stomatitis, substance abuse/dependence, pyoureter, and immune system disease.
- **Drug Interactions**: 784 interactions are recorded. Examples classified as **Major**: rabeprazole, amoxicillin and acetylsalicylic acid. Many **Moderate** ones include doxycycline, tetracycline, clarithromycin, corticosteroids (hydrocortisone, dexamethasone, budesonide), amphotericin B, mesalazine, balsalazide and pioglitazone. Potassium citrate is Minor.
- **Other signals from the literature**: pulmonary toxicity (relevant to any lung indication) and methotrexate-associated lymphoproliferative disorders.

Please refer to the package insert for label warnings; they were not available in the data compiled for this report.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction, pulmonary blastoma, has only a model score (L5) with no supporting trials or literature, and interstitial lung disease and pulmonary fibrosis are listed among the contraindications, which is a concern for lung-targeted use. The more evidence-rich predictions (Hodgkin lymphoma, rhabdomyosarcoma) are better framed as research questions than as ready-to-advance candidates, because the trials found mostly involve methotrexate as a component or for GVHD prophylaxis rather than as a tested antitumour agent.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the Indian product labels (a blocking gap for safety screening)
- Mechanism of action data from DrugBank to support mechanistic-link analysis
- For pulmonary blastoma: any preclinical or case-level evidence, since none was found
- For Hodgkin lymphoma and rhabdomyosarcoma: a focused review of methotrexate-specific studies (VBM regimens and the Phase 2 high-dose methotrexate trial), with relevance grading of the pending items
- Route and dose compatibility assessment (oral low-dose vs high-dose intravenous) for each candidate indication
- A pulmonary and hematological safety monitoring plan for any lung-related indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Jylamvo (methotrexate) prescribing information, SHORLA ONCOLOGY INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=96e931f5-51ae-4bdf-a441-bb0dd26d4c0e) |
| 2026-12-01 | "There are 20 valid licenses, all for single-ingredient products." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 12 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

