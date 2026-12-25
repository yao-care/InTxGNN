---
layout: default
title: Ifosfamide
parent: Model Prediction Only (L5)
nav_order: 422
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
monitor_inn: "Ifosfamide"
predicted_indications: ["female breast carcinoma", "unclassified myelodysplastic syndrome", "partial deletion of the long arm of chromosome 5", "refractory cytopenia of childhood", "severe congenital hypochromic anemia with ringed sideroblasts", "aregenerative anemia", "rhabdomyosarcoma (disease)", "myelodysplastic syndrome", "monocytic leukemia", "botryoid-type embryonal rhabdomyosarcoma of the vagina"]
description: "Ifosfamide: predicted new indication Female breast carcinoma (evidence level L5)."
---

# Ifosfamide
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

## Ifosfamide: From Cytotoxic Chemotherapy (Alkylating Agent) to Female Breast Carcinoma
{: .text-alpha }

## One-Sentence Summary

Ifosfamide is an injectable alkylating chemotherapy drug, marketed in India under 15 registrations. The registration records compiled for this report do not list an approved indication text.
The TxGNN model predicts it may be useful in **female breast carcinoma**, with **6 clinical trials** (all Phase 1/2, none with results) and **20 publications** pointing in this direction.
The evidence is mostly small Phase 2 studies and reviews, and ifosfamide is not a standard-of-care breast cancer agent.

---

## Quick Overview

| Item | Content |
|------|------|
| Predicted New Indication | Female breast carcinoma |
| TxGNN Prediction Score | 0.9991 |
| Evidence Level | L5 (Phase 2 studies, cohorts and reviews; no completed Phase 2/3 RCT) |
| India Market Status | Listed in a compiled Indian medicine price dataset (15 of 15) – CDSCO approval status is not included in this data |
| Number of Listed Products | 15 (valid: 15) |
| Recommended Decision | Hold |

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for ifosfamide: "Ifosfamide is a prodrug that requires metabolic activation by hepatic cytochrome P450 isoenzymes to exert its cytotoxic activity. Activation occurs by hydroxylation at the ring carbon atom forming the unstable intermediate 4-hydroxyifosfamide and its ring-opened aldo tautomer, which decomposes to yield the cytotoxic and urotoxic compound acrolein and an alkylating isophosphoramide mustard." ([DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a), label version 2026-10-07; accessed 2026-11-19.) Ifosfamide is known to be an alkylating prodrug. The liver activates it through cytochrome P450 enzymes to isophosphoramide mustard, which cross-links DNA and triggers apoptosis in rapidly dividing tumour cells.

Ifosfamide is an analogue of cyclophosphamide, a drug long used in breast cancer, so activity in this disease is mechanistically plausible. Published work supports this. Single-agent response rates of roughly 7–30% have been reported in pretreated advanced breast cancer. Phase 2 combinations with vinorelbine, mitoxantrone, etoposide, paclitaxel and docetaxel have also been reported.

Several limitations apply:
- Most of the evidence is from the 1990s and early 2000s.
- Ifosfamide is not part of standard breast cancer regimens.
- The newer retrospective support is limited to rare subsets, such as metaplastic breast cancer and malignant phyllodes tumours.

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00026078](https://clinicaltrials.gov/study/NCT00026078) | Phase 2 | Unknown | 42 | Docetaxel plus ifosfamide as first-line chemotherapy in metastatic breast cancer. This is the most direct test of the drug in the target indication; no results are posted. |
| [NCT00012311](https://clinicaltrials.gov/study/NCT00012311) | Phase 2 | Unknown | Not reported | Randomised comparison of multi-cycle high-dose chemotherapy with stem cell support versus optimised conventional chemotherapy in metastatic breast cancer. Ifosfamide is likely part of the regimen but is not the tested variable. |
| [NCT00002854](https://clinicaltrials.gov/study/NCT00002854) | Phase 1 | Completed | 33 | Sequential high-dose cisplatin, cyclophosphamide, etoposide/ifosfamide, carboplatin and paclitaxel with stem cell support in advanced cancer. Provides feasibility and safety data. |
| [NCT00006032](https://clinicaltrials.gov/study/NCT00006032) | Phase 2 | Terminated | Not reported | TIME regimen (topotecan, ifosfamide/mesna, etoposide) with autologous stem cell rescue in metastatic breast cancer. Confounded by the transplant. |
| [NCT00003086](https://clinicaltrials.gov/study/NCT00003086) | Phase 1/2 | Terminated | 12 | Samarium-153 with sequential autologous transplant in stage IV breast cancer. Ifosfamide is not the focus. |
| [NCT00020722](https://clinicaltrials.gov/study/NCT00020722) | Phase 2 | Terminated | 7 | Activated T cells after stem cell transplant in stage IV breast cancer. Only tangentially related to ifosfamide. |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [14586149](https://pubmed.ncbi.nlm.nih.gov/14586149/) | 2003 | Review | Oncology | Ifosfamide is active in breast cancer. Single-agent response rates are 7–30% in pretreated patients, and combinations with active drugs look more promising. Mesna has largely removed the main dose-limiting toxicity, urotoxicity. |
| [39306877](https://pubmed.ncbi.nlm.nih.gov/39306877/) | 2024 | Cohort | Current Problems in Cancer | Experience with first-line ifosfamide-based chemotherapy in metaplastic breast cancer, a rare variant that responds poorly to standard anthracycline/taxane regimens. |
| [8918497](https://pubmed.ncbi.nlm.nih.gov/8918497/) | 1996 | Phase 2 study | J Clin Oncol | Ifosfamide plus vinorelbine as first-line chemotherapy for metastatic breast cancer. |
| [8445421](https://pubmed.ncbi.nlm.nih.gov/8445421/) | 1993 | Phase 2 study | J Clin Oncol | Ifosfamide plus mitoxantrone as first-line chemotherapy for metastatic breast carcinoma. |
| [11932893](https://pubmed.ncbi.nlm.nih.gov/11932893/) | 2002 | Phase 2 study | Cancer | 24-hour paclitaxel plus ifosfamide in anthracycline-resistant metastatic breast carcinoma. |
| [9226029](https://pubmed.ncbi.nlm.nih.gov/9226029/) | 1997 | Clinical study | Tumori | Ifosfamide plus etoposide in previously treated advanced breast cancer, evaluating response and toxicity. |
| [2112056](https://pubmed.ncbi.nlm.nih.gov/2112056/) | 1990 | Clinical study | Cancer Chemother Pharmacol | Ifosfamide/etoposide with mesna uroprotection in 44 patients with refractory advanced breast cancer. |
| [1390313](https://pubmed.ncbi.nlm.nih.gov/1390313/) | 1992 | Review | Ann Oncol | Ifosfamide shows about 20% objective response as monotherapy in breast cancer and has been combined with other agents. |
| [1720382](https://pubmed.ncbi.nlm.nih.gov/1720382/) | 1991 | Review | Drugs | Review of ifosfamide/mesna: its antineoplastic activity, pharmacokinetics and efficacy. Mesna has almost eliminated haemorrhagic cystitis. |
| [39074497](https://pubmed.ncbi.nlm.nih.gov/39074497/) | 2024 | Cohort | J Natl Compr Canc Netw | Propensity-matched study of adjuvant chemotherapy and long-term prognosis in malignant phyllodes tumours of the breast. |

---

<!-- review:begin in-lt-20261225-ifosfamide-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Ifosfamide is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT01168791](https://clinicaltrials.gov/study/NCT01168791) | Study of Palifosfamide-tris in Combination With Doxorubicin in Patients With Front-line Metastatic Soft Tissue Sarcoma | Phase 3 | Terminated | 447 | Jaipur · Mumbai · Nashik and 2 more | 2010-08-16 – 2013-03-13 |
| [NCT00018954](https://clinicaltrials.gov/study/NCT00018954) | Chemotherapy in Treating Patients With Acute Lymphoblastic Leukemia and Diffuse Non-Hodgkin's Lymphoma | Phase 2 | Completed | – | Kidwai Memorial Institute of Oncology · Cancer Institute (W.I.A.) · Tata Memorial Centre | 1992-10 – 2002-10 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 2 trials found, 2 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-ifosfamide-1 -->

## India Market Information

In the Indian Medicine Dataset, ifosfamide is recorded as injectable products. The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved indication text is not recorded in the registration data.

<!-- review:begin in-lic-20261201s-ifosfamide-1 -->

> **Review correction (2026-12-01)**: Originally stated: "There are 15 valid single-ingredient registrations, all injectable." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-ifosfamide-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 37422 | Celofos 1gm Injection | Vial of 1 ml Injection | Valid |
| 41611 | Celofos 2gm Injection | Vial of 1 ml Injection | Valid |
| 87255 | Fosfa 2gm Injection | Vial of 1 Injection | Valid |
| 87681 | Fosfa 1gm Injection | Vial of 1 Injection | Valid |
| 104310 | Holoxan 1gm Injection | Vial of 1 Injection | Valid |
| 105878 | Holoxan 500mg Injection | Vial of 1 Injection | Valid |
| 109524 | Ipoget 1gm Injection | Vial of 1 Powder for Injection | Valid |
| 110220 | Ifos 1gm Injection | Vial of 1 Injection | Valid |
| 110222 | Ifoneon 1gm Injection | Vial of 1 Injection | Valid |
| 110588 | Ifopar 2gm Injection | Vial of 1 Injection | Valid |
| 111081 | Isoxan 1gm Injection | Vial of 1 Injection | Valid |
| 111208 | Ipamide 2gm Injection | Vial of 1 Injection | Valid |
| 111483 | Ipoget 2gm Injection | Vial of 1 Injection | Valid |
| 111858 | Ifopar 1gm Injection | Vial of 1 Injection | Valid |
| 209864 | Soloxan with Mesna 2gm Injection | Vial of 1 Injection | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

---

<!-- review:begin in-lf-20261225-ifosfamide-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Ifosfamide the data hold 15 product entries; entries not marked as discontinued: 15; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | vial of 1 Injection | 12 |
| Pack and dosage form | vial of 1 ml Injection | 2 |
| Pack and dosage form | vial of 1 Powder for Injection | 1 |
| Strength (first ingredient only, as recorded) | Ifosfamide (1gm) | 8 |
| Strength (first ingredient only, as recorded) | Ifosfamide (2gm) | 6 |
| Strength (first ingredient only, as recorded) | Ifosfamide (500mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 15 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-ifosfamide-1 -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Conventional cytotoxic (oxazaphosphorine alkylating agent, prodrug) |
| Myelosuppression Risk | High (leukopenia, thrombocytopenia and anaemia are expected) |
| Emetogenicity Classification | Moderate to high, depending on dose |
| Monitoring Items | CBC with differential, renal function and electrolytes (including potassium), liver function and bilirubin, urinalysis for haematuria, neurological status |
| Handling Protection | Must follow cytotoxic drug handling regulations. Concurrent mesna uroprotection is standard. |

---

## Safety Considerations

- **Disease-related cautions (from the TxGNN knowledge graph, not label text):** The graph links ifosfamide to contraindication or caution with kidney disease, liver disease, gallbladder disease, thrombocytopenia, leukopenia, anaemia, potassium deficiency, hyperbilirubinaemia (including Gilbert syndrome), renal tubular acidosis, Fanconi syndrome and pyoureter.
- **Secondary malignancy signal:** Literature in the compiled data links ifosfamide-containing chemotherapy to therapy-related myelodysplastic syndrome and secondary leukaemia in cancer survivors.
- **Drug interactions:** 471 interactions were found. The examples reviewed were mostly moderate:
  - Amphotericin B (including the lipid complex), kanamycin and neomycin
  - Aprepitant, bupropion, metoclopramide and morphine
  - Sulfonylureas and glinides (glimepiride, glipizide, glyburide, chlorpropamide, tolazamide, acetohexamide, nateglinide, repaglinide)
  - Dronabinol, nabilone and scopolamine

  Levofloxacin was minor.

Please refer to the package insert for official warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The mechanism is plausible and a body of Phase 2 literature supports activity in metastatic breast cancer. However, the supporting trials are old, small and unresolved (unknown or terminated, with no posted results), and ifosfamide is not a standard-of-care breast cancer agent. It also carries significant haematological, renal and neurological toxicity. This supports treating it as a research question, not advancing it as a development candidate.

Among the other TxGNN predictions, **rhabdomyosarcoma** has far stronger support. It is backed by several completed Phase 3 trials in soft tissue sarcoma and by ifosfamide's established role in rhabdomyosarcoma regimens. It would be the better candidate to prioritise, with guardrails (mesna uroprotection, nephrotoxicity, neurotoxicity and myelosuppression monitoring). The myelodysplastic syndrome, cytopenia and anaemia predictions are not biologically supported, because ifosfamide causes those conditions.

**To proceed, the following is needed:**
- Results or publication of the unresolved Phase 2 breast cancer trials, or a new randomised trial in a defined subset such as metaplastic breast cancer or malignant phyllodes tumours
- Detailed mechanism-of-action data from DrugBank
- Package insert warnings and contraindications from the Indian regulator's records, including approved indication text
- A comparison of benefit and toxicity against current standard breast cancer regimens

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism-of-action data are not available in the compiled dataset" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Ifex (ifosfamide) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b7241707-7538-4d1a-91e7-3a25a91e0b9a) |
| 2026-12-01 | "There are 15 valid single-ingredient registrations, all injectable." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 15 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 2 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

