---
layout: default
title: Zidovudine
parent: Model Prediction Only (L5)
nav_order: 903
evidence_level: L5
indication_count: 4
monitor_inn: "Zidovudine"
predicted_indications: ["feline acquired immunodeficiency syndrome", "simian immunodeficiency virus infection", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "obsolete familial combined hyperlipidemia"]
last_modified_at: 2026-12-01
description: "Zidovudine: predicted new indication Feline acquired immunodeficiency syndrome (evidence level L5). Approved use: HIV infectious disease"
---

# Zidovudine
{: .fs-9 }

Evidence Level: **L5** | Predicted Indications: **4** 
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

## Zidovudine: From HIV Infection to Feline Acquired Immunodeficiency Syndrome
{: .text-alpha }

## One-Sentence Summary

Zidovudine is a nucleoside reverse transcriptase inhibitor, with HIV infectious disease and AIDS recorded as its original indications in the knowledge graph. The TxGNN model predicts it may be effective for **feline acquired immunodeficiency syndrome**. The supporting evidence is **0 clinical trials** and **19 publications**, nearly all of them veterinary or animal studies.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | HIV infectious disease; AIDS (relations recorded in the knowledge graph; the Indian licence records contain no indication text) |
| Predicted New Indication | Feline acquired immunodeficiency syndrome |
| TxGNN Prediction Score | 0.9996 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (19 of 19) – CDSCO approval status is not included in this data |
| Number of Listed Products | 19 (valid: 19) |
| Number of Approvals | 19 (valid: 19) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action and Microbiology sections of the US FDA-approved prescribing information for zidovudine: "Zidovudine is an antiretroviral agent. […] Zidovudine is a synthetic nucleoside analogue. Intracellularly, zidovudine is phosphorylated to its active 5′-triphosphate metabolite, zidovudine triphosphate (ZDV-TP). The principal mode of action of ZDV-TP is inhibition of reverse transcriptase (RT) via DNA chain termination after incorporation of the nucleotide analogue." ([DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84), label version 2024-11-13; accessed 2026-11-19.) Based on known pharmacology, zidovudine is a nucleoside reverse transcriptase inhibitor (NRTI). Its use against HIV is recorded in the knowledge graph.

Feline immunodeficiency virus (FIV) and feline leukemia virus (FeLV) are retroviruses that depend on reverse transcriptase, so zidovudine is biologically plausible against them. Studies in cats and in experimentally infected animals report lower plasma virus titers, reduced provirus burden, and higher CD4 counts. Some studies found that treatment did not prevent infection or the spread of the virus, and one FeLV study found no effect on circulating virus without interferon.

This is a veterinary indication, and it is essentially the animal model of the human disease rather than a new human use. Its relevance to human drug repurposing is limited. Zidovudine toxicity in FeLV-infected cats is documented, so haematological safety is a concern.

On the evidence level: the literature does study this disease directly, but only as animal studies. There are no clinical trials, and no systematic review or observational study in humans. Under the evidence rules, the level is **L5** rather than the L3 shown in the internal scoring.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

Showing the most relevant publications (animal studies, clinical studies in cats, and one review):

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [22816032](https://pubmed.ncbi.nlm.nih.gov/22816032/) | 2012 | Clinical study in naturally infected cats | Viruses | Compared zidovudine alone and combined with interferon-α, lamivudine or valproic acid in naturally FIV-infected cats over one year |
| [7495172](https://pubmed.ncbi.nlm.nih.gov/7495172/) | 1995 | Clinical study in cats | Zentralblatt fur Veterinarmedizin A | Long-term oral AZT versus conventional symptomatic therapy in FIV-seropositive cats with clinical symptoms |
| [25855689](https://pubmed.ncbi.nlm.nih.gov/25855689/) | 2016 | Follow-up study in cats | J Feline Med Surg | Effects of long-term antiretroviral therapy starting with AZT for 5-6 years in FIV-infected cats |
| [1363008](https://pubmed.ncbi.nlm.nih.gov/1363008/) | 1992 | Clinical study in cats | Vet Immunol Immunopathol | Efficacy and side effects of AZT and PMEA in naturally FIV- and FeLV-infected cats with symptoms |
| [7688949](https://pubmed.ncbi.nlm.nih.gov/7688949/) | 1993 | Animal study | Arch Virol | Zidovudine did not prevent FIV infection, but plasma virus titers were lower than controls at 2 weeks |
| [8381867](https://pubmed.ncbi.nlm.nih.gov/8381867/) | 1993 | Animal study | J Acquir Immune Defic Syndr | Prophylactic ZDV prevented early viremia and lymphocyte decline but not primary infection |
| [7749786](https://pubmed.ncbi.nlm.nih.gov/7749786/) | 1995 | Animal study | J Acquir Immune Defic Syndr Hum Retrovirol | Early suppression of viremia kept CD4 counts higher but did not alter spread of infection |
| [7618256](https://pubmed.ncbi.nlm.nih.gov/7618256/) | 1995 | Animal study | Vet Immunol Immunopathol | Reduced provirus burden and enhanced humoral immune function in AZT-treated SCID-feline mice |
| [2163339](https://pubmed.ncbi.nlm.nih.gov/2163339/) | 1990 | Animal toxicity study | Fundam Appl Toxicol | Zidovudine toxicity evaluated in FeLV-infected cats |
| [8820595](https://pubmed.ncbi.nlm.nih.gov/8820595/) | 1995 | Review | Semin Vet Med Surg (Small Anim) | Management of retrovirus-infected cats, including virus-specific therapy such as zidovudine |

<!-- review:begin in-lt-20261225-zidovudine-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Zidovudine is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT00084136](https://clinicaltrials.gov/study/NCT00084136) | Prospective Evaluation of Anti-retroviral Combinations for Treatment Naive, HIV Infected Persons in Resource-limited Settings | Phase 4 | Completed | 1571 | YRG CARE Medical Ctr., VHS Chennai CRS · NARI Pune CRS · NARI Clinic at NIV CRS and 1 more | 2005-05 – 2010-05 |
| [NCT01694017](https://clinicaltrials.gov/study/NCT01694017) | Economic, Clinical and Quality of Life Assessment in Patients on Antiretroviral Therapy | Phase 4 | Completed | 68 | Christian Medical College | 2012-11 – 2014-08 |
| [NCT01061151](https://clinicaltrials.gov/study/NCT01061151) | Evaluating Strategies to Reduce Mother-to-Child Transmission of HIV Infection in Resource-Limited Countries | Phase 3 | Completed | 3747 | Byramjee Jeejeebhoy Medical College (BJMC) CRS | 2011-03-01 – 2016-09-30 |
| [NCT00074581](https://clinicaltrials.gov/study/NCT00074581) | Preventing Sexual Transmission of HIV With Anti-HIV Drugs | Phase 3 | Completed | 3526 | NARI Clinic at Gadikhana Dr. Kotnis Municipal Dispensary CRS · NARI Clinic at NIV CRS · NARI Pune CRS and 1 more | 2005-02 – 2015-05 |
| [NCT01352715](https://clinicaltrials.gov/study/NCT01352715) | Study of Options for Second-Line Effective Combination Therapy (SELECT) | Phase 3 | Completed | 515 | BJ Medical College CRS (31441) · NARI Pune CRS · Y.R.G Ctr, for AIDS Research and Education (11701) | 2012-03-13 – 2014-10-29 |
| [NCT00099632](https://clinicaltrials.gov/study/NCT00099632) | Comparison of Three Anti-HIV Regimens to Prevent Nevirapine Resistance in Women Who Take Nevirapine During Pregnancy | Phase 2 | Completed | 484 | Byramjee Jeejeebhoy Government Medical College CRS · Chennai Antiviral Research and Treatment (CART) CRS | 2006-03 – 2011-11 |
| [NCT00307151](https://clinicaltrials.gov/study/NCT00307151) | Antiviral Responses to NNRTI-Based vs. PI-Based ARV Therapy in HIV Infected Infants Who Have or Have Not Received Single Dose NVP for Prevention of Mo… | Phase 2 | Completed | 452 | BJ Medical College CRS | 2005-12 – 2016-12 |
| [NCT00799864](https://clinicaltrials.gov/study/NCT00799864) | A Study to Evaluate the Pharmacokinetics, Safety, Tolerability, and Antiviral Activity of Rilpivirine (TMC278) in Human Immunodeficiency Virus Infecte… | Phase 2 | Completed | 54 | Chennai · Mangalore | 2011-01 – 2022-08 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 8 trials found, 8 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-zidovudine-1 -->

## India Market Information

The 19 licences are all single-ingredient products, and none carries approved-indication text in the records.

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 236626 | Viro Z 100mg Tablet | Strip of 10 tablets | Valid |
| 236810 | Viro Z 300mg Tablet | Strip of 10 tablets | Valid |
| 247170 | Zidovir 300mg Tablet | Strip of 10 tablets | Valid |
| 248526 | Zidine 300mg Tablet | Bottle of 60 tablets | Valid |
| 249116 | Ziddivir 300mg Tablet | Strip of 10 tablets | Valid |
| 250103 | Zvd 100mg Tablet | Strip of 10 tablets | Valid |
| 250183 | Ziddivir 100mg Tablet | Strip of 10 tablets | Valid |
| 250241 | Zido H 100mg Capsule | Strip of 10 capsules | Valid |
| 250381 | Zidohope 300mg Tablet | Bottle of 60 tablets | Valid |
| 251471 | Zidohope 100mg Tablet | Bottle of 100 tablets | Valid |
| 251487 | Zilion 300mg Tablet | Strip of 10 tablets | Valid |
| 251540 | Zidomax 100mg Capsule | Strip of 10 capsules | Valid |
| 251604 | Zidovex 100mg Capsule | Strip of 10 capsules | Valid |
| 251790 | Zvd 300mg Tablet | Strip of 10 tablets | Valid |
| 251906 | Zidovex L Plus E 300mg Tablet | Strip of 3 tablets | Valid |
| 252786 | Zivudin 100mg Tablet | Strip of 10 tablets | Valid |
| 252928 | Zidomax 300mg Tablet | Strip of 10 tablets | Valid |
| 253590 | Zivudin 300mg Tablet | Strip of 10 tablets | Valid |
| 253733 | Zidovex 300mg Capsule | Strip of 10 capsules | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-zidovudine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Zidovudine the data hold 19 product entries; entries not marked as discontinued: 19; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 11 |
| Pack and dosage form | strip of 10 capsules | 4 |
| Pack and dosage form | bottle of 60 tablets | 2 |
| Pack and dosage form | bottle of 100 tablets | 1 |
| Pack and dosage form | strip of 3 tablets | 1 |
| Strength (first ingredient only, as recorded) | Zidovudine (300mg) | 11 |
| Strength (first ingredient only, as recorded) | Zidovudine (100mg) | 8 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 19 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-zidovudine-1 -->

## Safety Considerations

- **Relations recorded in the knowledge graph (not label text):** the knowledge graph records zidovudine contraindication relations with liver failure, liver disease, kidney disease, pancreatitis, neutropenia, agranulocytosis, anaemia (including macrocytic anaemia), lactic acidosis, myopathy, myositis, dermatomyositis, fatty liver disease and hypertriglyceridaemia, among others.
- **Drug Interactions:** 235 interactions were found. Moderate-level examples include amphotericin B, corticosteroids (dexamethasone, prednisone, hydrocortisone, betamethasone, budesonide, prednisolone, triamcinolone), rosuvastatin, simvastatin, naltrexone and orlistat. Minor-level examples include cimetidine and clarithromycin.
- **Animal toxicity:** zidovudine toxicity has been documented in FeLV-infected cats, so haematological monitoring is relevant.

Please refer to the package insert for the official warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
Support for feline acquired immunodeficiency syndrome comes entirely from veterinary and animal studies, with no registered clinical trials. It is essentially the animal model of zidovudine's existing HIV use. It therefore does not constitute a new human indication, and the evidence level is L5.

**To proceed, the following is needed:**
- Confirmation of whether a veterinary development path is actually intended, since human repurposing relevance is limited
- Package insert warnings and contraindications from the Indian licence holders
- Mechanism of action data
- Haematological and mitochondrial safety data relevant to the target species

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Retrovir (zidovudine) prescribing information, ViiV Healthcare Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6df09f15-b102-431c-adde-d7aeef6f5d84) |
| 2026-12-25 | Registration facts for India (counted over 19 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 8 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

