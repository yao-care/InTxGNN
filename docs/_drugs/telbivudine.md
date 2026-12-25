---
layout: default
title: Telbivudine
parent: Model Prediction Only (L5)
nav_order: 811
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Telbivudine"
predicted_indications: ["chronic hepatitis C virus infection", "HIV infectious disease", "hepatitis C virus infection", "disorder of phenylalanine metabolism", "disorder of tyrosine metabolism", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "tetrahydrobiopterin-responsive hyperphenylalaninemia/phenylketonuria"]
description: "Telbivudine: predicted new indication Chronic hepatitis C virus infection (evidence level L5). In India: 2 listed products (2 not discontinued)"
---

# Telbivudine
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

## Telbivudine: Chronic hepatitis C virus infection
{: .text-alpha }

## One-Sentence Summary

Telbivudine is an oral nucleoside analogue originally used to treat chronic hepatitis B virus (HBV) infection.
The TxGNN model predicts it may be effective for **chronic hepatitis C virus infection**, but this is currently a **model-only prediction**, with **0 clinical trials** and **6 publications**, none of which report telbivudine activity against hepatitis C virus (HCV).

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Chronic hepatitis C virus infection |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (2 of 2) – CDSCO approval status is not included in this data |
| Number of Listed Products | 2 (valid: 2) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

ChEMBL (EMBL-EBI) records the mechanism of action of telbivudine as: DNA polymerase/reverse transcriptase inhibitor ([ChEMBL CHEMBL374731 (telbivudine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374731), CC BY-SA 3.0; accessed 2026-11-19.) Published literature describes telbivudine as a thymidine nucleoside analogue that selectively inhibits HBV DNA polymerase. Its efficacy in chronic hepatitis B is well established.

The mechanistic link to hepatitis C is weak. HCV replicates through an RNA-dependent RNA polymerase (NS5B), which differs structurally and functionally from HBV DNA polymerase. HCV is now treated with direct-acting antivirals. The high score most likely reflects similarities the TxGNN model (deep learning) learned between related diseases, since both are chronic viral hepatitis, not biological evidence. It does not reflect demonstrated antiviral activity.

The retrieved literature supports this reading. Most papers are reviews covering both hepatitis B and C, and none shows telbivudine acting against HCV.

Hepatitis B itself appears as the second-ranked prediction. This is the approved indication, with Phase 3 and Phase 4 trials, and it acts as a positive control for the model rather than a true repurposing finding.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [25233195](https://pubmed.ncbi.nlm.nih.gov/25233195/) | 2014 | Review | J Perinatol | Hepatitis B and C in pregnancy and efforts to reduce mother-to-child transmission. No telbivudine-specific HCV data. |
| [25027705](https://pubmed.ncbi.nlm.nih.gov/25027705/) | 2014 | Review | Minerva Gastroenterol Dietol | Effects of hepatitis B and C antiviral drugs, including telbivudine for hepatitis B, on kidney function. |
| [16937041](https://pubmed.ncbi.nlm.nih.gov/16937041/) | 2006 | Review | Wien Med Wochenschr | Current and future treatment of chronic hepatitis B and C, mainly interferon and lamivudine. |
| [18340426](https://pubmed.ncbi.nlm.nih.gov/18340426/) | 2008 | Review | Der Internist | German recommendations for antiviral therapy of hepatitis B and C. Telbivudine is listed as an option for hepatitis B only. |
| [21999649](https://pubmed.ncbi.nlm.nih.gov/21999649/) | 2011 | Review | Paediatr Drugs | Management of chronic liver disease in children, including viral hepatitis. |
| [23697556](https://pubmed.ncbi.nlm.nih.gov/23697556/) | 2013 | Cohort | J Interferon Cytokine Res | Serum IL-37 levels and HBeAg seroconversion in HBV patients on telbivudine. HBV-specific, not HCV. |

<!-- review:begin in-lt-20261225-telbivudine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Telbivudine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00537537](https://clinicaltrials.gov/study/NCT00537537) | To Evaluate Antiviral Efficacy of Telbivudine in Hepatitis B Antigen Positive (HbeAg-positive) Compensated Chronic Hepatitis B (CHB) | Phase 4 | Completed | 100 | Novartis Investigative Site | 2007-08 |
| [NCT00142298](https://clinicaltrials.gov/study/NCT00142298) | Telbivudine in Adults Previously Treated in Idenix-Sponsored Telbivudine Studies | Phase 3 | Completed | 1869 | Novartis Investigational Site | 2005-03 – 2009-11 |
| [NCT00076336](https://clinicaltrials.gov/study/NCT00076336) | Telbivudine Versus Lamivudine in Adults With Decompensated Chronic Hepatitis B and Evidence of Cirrhosis | Phase 3 | Completed | 232 | Novartis | 2003-12 |
| [NCT01732224](https://clinicaltrials.gov/study/NCT01732224) | To Compare the Efficacy of Combined Tenofovir Plus Telbivudine vs Tenofovir Alone in Patients With Spontaneous Reactivation of Hepatitis B | N/A | Completed | 69 | Institute of Liver & Biliary Sciences (ILBS) | 2012-11 – 2014-04 |
| [NCT01260610](https://clinicaltrials.gov/study/NCT01260610) | Randomized Controlled Study of Tenofovir Plus Telbivudine Versus Monotherapy With Either Drug in HBeAg Negative Chronic Hepatitis B Patients | N/A | Withdrawn | 0 | Institute of Liver & Biliary Sciences | 2011-06 – 2011-06 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 5 trials found, 5 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-telbivudine-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 203070 | Sebivo 600mg Tablet | Strip of 15 tablets | Valid |
| 223925 | Telbihep 600mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, telbivudine is recorded as oral tablets. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-telbivudine-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Both are valid single-ingredient registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-telbivudine-1 -->

<!-- review:begin in-lf-20261225-telbivudine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Telbivudine the data hold 2 product entries; entries not marked as discontinued: 2; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 1 |
| Pack and dosage form | strip of 15 tablets | 1 |
| Strength (first ingredient only, as recorded) | Telbivudine (600mg) | 2 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 2 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-telbivudine-1 -->

## Safety Considerations

- **Conditions flagged as contraindication-related:** kidney disease, pyoureter, myopathy, muscular disease, skeletal muscle disease, familial periodic paralysis, peripheral nervous system disease, peripheral neuropathy, fatty liver disease, non-alcoholic steatohepatitis, lactic acidosis, dermatomyositis, myositis. These come from drug-disease relationship data, not from package insert text.
- **Drug interactions:** 96 interacting drugs are recorded. The 20 listed in the data are all rated Moderate. They include:
  - corticosteroids (hydrocortisone, prednisone, dexamethasone, betamethasone, budesonide, triamcinolone)
  - amphotericin B formulations
  - aminoglycosides and other antibiotics (kanamycin, neomycin, vancomycin, metronidazole)
  - statins (rosuvastatin, simvastatin)
  - aminosalicylates (mesalazine, sulfasalazine, balsalazide, olsalazine)
  - orlistat

Package insert warnings were not available. Please refer to the package insert for full safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests only on model score. There are no clinical trials, no plausible mechanism (HBV DNA polymerase versus HCV NS5B), and no literature showing activity against HCV. Effective direct-acting antivirals already exist for hepatitis C. The neuromuscular and renal safety signals add further caution.

**To proceed, the following is needed:**
- In vitro HCV replicon or enzyme data showing any telbivudine activity against HCV
- Detailed mechanism of action data
- Package insert warnings and contraindications from the India registrations
- A clear comparison against current direct-acting antiviral regimens to justify any clinical development

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [ChEMBL CHEMBL374731 (telbivudine): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL374731) |
| 2026-12-01 | "Both are valid single-ingredient registrations." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 2 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 5 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

