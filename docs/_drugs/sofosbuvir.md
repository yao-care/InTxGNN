---
layout: default
title: Sofosbuvir
parent: Moderate Evidence (L3-L4)
nav_order: 782
evidence_level: L3
indication_count: 8
last_modified_at: 2026-11-24
description: "Sofosbuvir: predicted new indication Hepatitis B virus infection (evidence level L3). Approved use: Chronic hepatitis C virus infection"
monitor_inn: "Sofosbuvir"
predicted_indications: ["hepatitis B virus infection", "hepatitis E virus infection", "hepatitis, viral, animal", "hepatitis A virus infection", "Omsk hemorrhagic fever", "chronic hepatitis B virus infection", "Kyasanur forest disease", "HIV infectious disease"]
---

# Sofosbuvir
{: .fs-9 }

Evidence Level: **L3** | Predicted Indications: **8** 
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

## Sofosbuvir: From Chronic Hepatitis C to Hepatitis B Virus Infection
{: .text-alpha }

## One-Sentence Summary

Sofosbuvir is a nucleotide analogue inhibitor of the HCV NS5B polymerase, originally used to treat chronic hepatitis C virus infection.
The TxGNN model predicts it may be effective for **hepatitis B virus infection**, but the supporting studies are mostly HCV/HBV co-infection trials (**11 clinical trials** and **20 publications** matched), and they mainly describe HBV reactivation and monitoring rather than HBV treatment.
This prediction should be treated as a research question, not a treatment claim.

---

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Chronic hepatitis C virus infection |
| Predicted New Indication | Hepatitis B virus infection |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L3 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

*Note: The Indian licence records compiled for this report have no approved-indication text, so the original indication is not stated here.*

---

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for sofosbuvir: "Sofosbuvir is a direct-acting antiviral agent against the hepatitis C virus. […] Sofosbuvir is an inhibitor of the HCV NS5B RNA-dependent RNA polymerase, which is essential for viral replication. Sofosbuvir is a nucleotide prodrug that undergoes intracellular metabolism to form the pharmacologically active uridine analog triphosphate (GS-461203), which can be incorporated into HCV RNA by the NS5B polymerase and acts as a chain terminator." ([DailyMed: Sovaldi (sofosbuvir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80beab2c-396e-4a37-a4dc-40fdb62859cf), label version 2024-12-26; accessed 2026-11-19.) Based on known information, sofosbuvir is a prodrug whose active triphosphate form inhibits the HCV NS5B RNA-dependent RNA polymerase. Its efficacy in hepatitis C is well established.

The mechanistic link to hepatitis B is weak. HBV is a DNA virus that replicates through a reverse transcriptase, so direct antiviral activity from sofosbuvir is implausible. The high TxGNN score most likely reflects the shared hepatitis and co-infection context rather than a true mechanism.

The clinically relevant observations are about co-infection: HBV reactivation and HBV-DNA/HBsAg kinetics during sofosbuvir-based HCV therapy. One small Phase 2 pilot of ledipasvir/sofosbuvir in HBV-infected subjects (published 2023) explored a modest HBsAg reduction, but it was single-arm and small.

Other predicted indications in the analysis, such as hepatitis E, are mechanistically more plausible because HEV is an RNA virus. That evidence is still limited and inconsistent (see the conclusion).

---

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT03312023](https://clinicaltrials.gov/study/NCT03312023) | Phase 2 | Completed | 21 | Ledipasvir/sofosbuvir for 12 weeks in HBV infection; directly relevant but single-arm, small, and likely co-infected population |
| [NCT02555943](https://clinicaltrials.gov/study/NCT02555943) | Phase 2/3 | Completed | 23 | Anti-HCV direct-acting antivirals in HCV/HBV co-infection; studies HBV reactivation, not HBV efficacy |
| [NCT04997564](https://clinicaltrials.gov/study/NCT04997564) | Phase 4 | Unknown | 120 | SOF/VEL with prophylactic TAF in HCV/HBV co-infection; a safety-management design, not evidence of sofosbuvir activity against HBV |
| [NCT03186313](https://clinicaltrials.gov/study/NCT03186313) | Phase 3 | Completed | 72 | Fixed-dose sofosbuvir/daclatasvir (± ribavirin) in genotype 4 HCV; HBV-specific benefit uncertain |
| [NCT02483156](https://clinicaltrials.gov/study/NCT02483156) | Phase 2/3 | Completed | 80 | Sofosbuvir plus ribavirin in genotype 4 HCV; HBV relevance limited to co-infection |
| [NCT03549312](https://clinicaltrials.gov/study/NCT03549312) | Phase 4 | Unknown | 25 | HIV/HCV switch study; the HBV-active component is TAF, not sofosbuvir |
| [NCT03261349](https://clinicaltrials.gov/study/NCT03261349) | Phase 2 | Unknown | 21 | Ledipasvir/sofosbuvir in HCV-associated B-cell lymphoma; unclear HBV relevance |
| [NCT03579576](https://clinicaltrials.gov/study/NCT03579576) | N/A | Completed | 803 | Simplified HCV treatment model in Myanmar; programmatic, no HBV efficacy signal |

---

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [36045503](https://pubmed.ncbi.nlm.nih.gov/36045503/) | 2023 | Phase 2 open-label trial | J Med Virol | Ledipasvir/sofosbuvir for 12 weeks in HBV mono-infection, testing HBsAg and HBV-DNA decline |
| [42558970](https://pubmed.ncbi.nlm.nih.gov/42558970/) | 2026 | Clinical study | J Clin Transl Hepatol | SOF/VEL with TAF pre-treatment in HBV/HCV co-infection, assessing HBV reactivation |
| [35268497](https://pubmed.ncbi.nlm.nih.gov/35268497/) | 2022 | Cohort | J Clin Med | HBV-DNA and HBsAg kinetics in HCV co-infected patients during DAA therapy |
| [42145438](https://pubmed.ncbi.nlm.nih.gov/42145438/) | 2026 | Comparative study | Bioinformation | Tenofovir/entecavir for HBV compared with sofosbuvir-based or glecaprevir/pibrentasvir regimens for HCV; the drugs treat different viruses |
| [26967675](https://pubmed.ncbi.nlm.nih.gov/26967675/) | 2016 | Review | J Clin Virol | HBV reactivation during DAA treatment of HCV is a further challenge |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | Antiviral medications for hepatitis B and C and their effects on kidney function |
| [33523503](https://pubmed.ncbi.nlm.nih.gov/33523503/) | 2021 | Prospective observational | J Viral Hepat | HBV reactivation in cancer patients receiving DAAs for HCV |
| [31542053](https://pubmed.ncbi.nlm.nih.gov/31542053/) | 2019 | Case report | J Med Case Rep | HBV reactivation with an immune-escape mutant during sofosbuvir/velpatasvir treatment |

---

<!-- review:begin in-lt-20261225-sofosbuvir-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Sofosbuvir is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT07037277](https://clinicaltrials.gov/study/NCT07037277) | C-Forward: Efficacy and Safety of BEM/RZR vs SOF/VEL in Subjects With Chronic HCV | Phase 3 | Active Not Recruiting | 880 | Atea Study Site | 2025-06-02 – 2027-03 |
| [NCT03480932](https://clinicaltrials.gov/study/NCT03480932) | Role of Pegylated Interferon in Combination With DAAs to Cure Hepatitis C As Soon As Possible - Hepatitis C [ASAP-C] | Phase 2/3 | Completed | 150 | YR Gaitonde Centre for AIDS Education and Johns Hopkins University Collaborative Integrated Care Center (YRG-JHU ICC) | 2018-02-02 – 2018-11-02 |
| [NCT02074514](https://clinicaltrials.gov/study/NCT02074514) | Safety and Efficacy of Sofosbuvir Plus Ribavirin in Treatment-Naive Adults With Chronic Genotype 1 or 3 HCV Infection | Phase 3 | Completed | 117 | Hyderabad · Chandigarh · Surat and 9 more | 2014-03 – 2015-11 |
| [NCT03883698](https://clinicaltrials.gov/study/NCT03883698) | Safety of Sofosbuvir in People With Advanced Kidney Failure | Phase 3 | Completed | 30 | Sanjay Gandhi Postgraduate Institute of Medical Sciences | 2019-03-15 – 2020-08-01 |
| [NCT02541409](https://clinicaltrials.gov/study/NCT02541409) | Directly Observed Therapy for HCV in Chennai, India | Phase 2 | Completed | 50 | YR Gaitonde Centre for AIDS Research and Education | 2015-09 – 2016-12 |
| [NCT02464631](https://clinicaltrials.gov/study/NCT02464631) | To Evaluate the Safety and Efficacy of Sofosbuvir and Ribavirin in Patients With HCV (Genotype 3) Related Decompensated Cirrhosis | N/A | Terminated | 62 | Institute of Liver and Biliary Sciences | 2015-06 – 2016-12 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 6 trials found, 6 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-sofosbuvir-1 -->

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. Approved-indication text is not recorded for these licences.

<!-- review:begin in-lic-20261124c-sofosbuvir-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Sofosbuvir has 20 valid single-ingredient registrations in India." Removed: it described the products as single-ingredient, which does not match the Indian medicine data (the Indian Medicine Dataset): some of the products held in the data are fixed-dose combinations. Updated 2026-12-01: fixed licence counts and status removed; the current figures are in the Quick Overview and the product table under India Market Information. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261124c-sofosbuvir-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 46322 | Cimivir 400mg Tablet | Strip of 28 tablets | Valid |
| 103807 | Hepcvel Tablet | Bottle of 28 tablets | Valid |
| 104088 | Hepcvir 400mg Tablet | Strip of 28 tablets | Valid |
| 104281 | Hepcinat Tablet | Strip of 28 tablets | Valid |
| 105369 | Hepcitaj-SV 400mg/100mg Tablet | Strip of 28 tablets | Valid |
| 158387 | Novisof 400mg Tablet | Strip of 28 tablets | Valid |
| 184750 | Resof Total 400mg/100mg Tablet | Bottle of 28 tablets | Valid |
| 185663 | Resof 400mg Tablet | Strip of 28 tablets | Valid |
| 200813 | Sovihep 400mg Tablet | Strip of 28 tablets | Valid |
| 200850 | Sofovir 400mg Tablet | Strip of 7 tablets | Valid |
| 200970 | Sovaldi 400mg Tablet | Bottle of 28 tablets | Valid |
| 201130 | Sofocure- v Tablet | Strip of 28 tablets | Valid |
| 201584 | Sofcivir Tablet | Bottle of 28 tablets | Valid |
| 202464 | Sofocure Tablet | Strip of 10 tablets | Valid |
| 209429 | Sofocruz 400mg Tablet | Strip of 28 tablets | Valid |
| 233460 | Velpanat Tablet | Bottle of 28 tablets | Valid |
| 233562 | Velasof Tablet | Bottle of 28 tablets | Valid |
| 234235 | Velakast Tablet | Bottle of 28 tablets | Valid |
| 235172 | Velpacruz S 400mg/100mg Tablet | Bottle of 28 tablets | Valid |
| 238375 | Virso Tablet | Bottle of 28 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

All dosage forms are oral tablets.

---

<!-- review:begin in-lf-20261225-sofosbuvir-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Sofosbuvir the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | bottle of 28 tablets | 9 |
| Pack and dosage form | strip of 28 tablets | 9 |
| Pack and dosage form | strip of 10 tablets | 1 |
| Pack and dosage form | strip of 7 tablets | 1 |
| Strength (first ingredient only, as recorded) | Sofosbuvir (400mg) | 20 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-sofosbuvir-1 -->

## Safety Considerations

- **Drug Interactions** (8 interactions found): 
  - Major: apalutamide, enzalutamide, lorlatinib
  - Moderate: fostamatinib, warfarin, dicoumarol, encorafenib
  - Minor: cyclosporine
- **HBV reactivation**: Multiple reports and studies describe HBV reactivation in HBV/HCV co-infected patients treated with sofosbuvir-based regimens. HBV screening and prophylaxis or monitoring (e.g., with TAF) are the clinically relevant issue.

Please refer to the package insert for further safety information, including warnings and contraindications.

---

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Sofosbuvir targets an RNA polymerase and has no plausible direct activity against the DNA virus HBV. The available trials and papers mainly concern HCV/HBV co-infection, where the findings relate to HBV reactivation risk rather than HBV treatment. The only directly relevant trial is a small, single-arm Phase 2 pilot of ledipasvir/sofosbuvir, and its population was likely co-infected.

Among the other predictions, hepatitis E virus is more plausible mechanistically (in vitro inhibition, additive effect with ribavirin), but a small Phase 2 pilot (n=10) and case reports show no sustained virological response, with resistance-associated variants emerging. Hepatitis A, Kyasanur forest disease, Omsk hemorrhagic fever and the "animal viral hepatitis" category rest on in vitro or biochemical data or none at all. The HIV prediction reflects HCV cure in HIV-coinfected patients, not HIV activity.

**To proceed, the following is needed:**
- Mechanism of action data from DrugBank
- Package insert warnings and contraindications from the Indian regulatory source, which is a blocking gap for safety screening
- Controlled studies in HBV mono-infected patients with HBV-specific endpoints (HBsAg, HBV-DNA)
- A HBV screening and reactivation monitoring plan for any HCV/HBV co-infected patients

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Sovaldi (sofosbuvir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=80beab2c-396e-4a37-a4dc-40fdb62859cf) |
| 2026-12-01 | Removed: the single-ingredient claim | Corrected (revised 2026-12-01; earlier version kept in the record) | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 6 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

