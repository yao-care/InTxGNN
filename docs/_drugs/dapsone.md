---
layout: default
title: Dapsone
parent: High Evidence (L1-L2)
nav_order: 232
evidence_level: L1
indication_count: 1
last_modified_at: 2026-11-24
description: "Dapsone: predicted new indication Pneumocystosis (evidence level L1). Approved use: Dermatitis herpetiformis, acne, leprosy"
monitor_inn: "Dapsone"
predicted_indications: ["pneumocystosis"]
---

# Dapsone
{: .fs-9 }

Evidence Level: **L1** | Predicted Indications: **1** 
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

## Dapsone: From Dermatitis Herpetiformis to Pneumocystosis
{: .text-alpha }

## One-Sentence Summary

Dapsone is an anti-infective and anti-inflammatory drug originally used for dermatitis herpetiformis, acne and leprosy.
The TxGNN model predicts it may be effective for **Pneumocystosis (Pneumocystis pneumonia, PCP)**,
with **10 clinical trials** (4 rated as directly relevant Phase 3 studies) and **20 publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Dermatitis herpetiformis, acne, leprosy (the approved indication text in the India registrations is empty) |
| Predicted New Indication | Pneumocystosis |
| TxGNN Prediction Score | 0.9973 |
| Evidence Level | L1 |
| India Market Status | Listed in a compiled Indian medicine price dataset (7 of 7) – CDSCO approval status is not included in this data |
| Number of Listed Products | 7 (valid: 7) |
| Recommended Decision | Proceed with Guardrails |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for dapsone: "The mechanism of action in Dermatitis herpetiformis has not been established. By the kinetic method in mice, Dapsone is bactericidal as well as bacteriostatic against Mycobacterium leprae." ([DailyMed: dapsone prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=347c753b-8daa-40f8-9391-0339c9d6679c), label version 2026-10-01; accessed 2026-11-19.) Based on established pharmacology, dapsone inhibits dihydropteroate synthase (DHPS) in the folate synthesis pathway, the same target as sulfonamides such as sulfamethoxazole.

*Pneumocystis jirovecii* depends on de novo folate synthesis and has a DHPS enzyme, so inhibiting it impairs growth of the organism. This gives a plausible mechanism for both prevention and treatment of PCP. Dapsone's proven antimicrobial use in leprosy rests on the same folate-pathway inhibition, so the new indication is a natural extension of its original anti-infective role.

The clinical picture is also consistent. A review of dapsone notes its use for PCP prophylaxis in HIV disease, and trials have tested it against trimethoprim-sulfamethoxazole, atovaquone and pentamidine, mainly in patients who cannot tolerate trimethoprim-sulfamethoxazole. The very high TxGNN score fits this picture.

## Clinical Trial Evidence

| Trial Number | Phase | Status | Enrollment | Key Findings |
|---------|------|------|------|---------|
| [NCT00000802](https://clinicaltrials.gov/study/NCT00000802) | Phase 3 | Completed | 700 | Daily dapsone vs daily atovaquone for PCP prophylaxis in HIV patients intolerant of trimethoprim/sulfonamides |
| [NCT00001028](https://clinicaltrials.gov/study/NCT00001028) | Phase 3 | Completed | 400 | Monthly aerosolized pentamidine vs thrice-weekly dapsone for PCP prophylaxis in HIV patients intolerant of trimethoprim/sulfonamides |
| [NCT00000991](https://clinicaltrials.gov/study/NCT00000991) | Phase 3 | Completed | 600 | Three anti-Pneumocystis regimens (dapsone among them) plus zidovudine for primary prevention in advanced HIV |
| [NCT00000640](https://clinicaltrials.gov/study/NCT00000640) | Phase 3 | Completed | 290 | Dapsone/trimethoprim and clindamycin/primaquine vs trimethoprim-sulfamethoxazole for mild-to-moderate PCP |
| [NCT00000739](https://clinicaltrials.gov/study/NCT00000739) | Phase 1 | Completed | 96 | Daily vs weekly oral dapsone for PCP prophylaxis in HIV-infected children; toxicity and pharmacokinetics |
| [NCT00002120](https://clinicaltrials.gov/study/NCT00002120) | Phase 1 | Completed | 20 | Trimetrexate with leucovorin plus dapsone vs trimethoprim-sulfamethoxazole for moderately severe PCP; dapsone's own contribution is hard to isolate |
| [NCT00002043](https://clinicaltrials.gov/study/NCT00002043) | Not specified | Completed | Not reported | Dapsone 100 mg vs 50 mg for primary PCP prophylaxis |
| [NCT00002283](https://clinicaltrials.gov/study/NCT00002283) | Not specified | Completed | Not reported | Dapsone plus trimethoprim vs trimethoprim-sulfamethoxazole for first-episode PCP in AIDS patients |

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [38583518](https://pubmed.ncbi.nlm.nih.gov/38583518/) | 2024 | Systematic review / network meta-analysis | Clin Microbiol Infect | Compares PCP prophylaxis regimens in people with HIV, including trimethoprim-sulfamethoxazole, dapsone-based regimens, aerosolized pentamidine and atovaquone |
| [39732393](https://pubmed.ncbi.nlm.nih.gov/39732393/) | 2025 | Systematic review / network meta-analysis | Clin Microbiol Infect | Compares PCP treatment regimens in people with HIV; trimethoprim-sulfamethoxazole remains the primary treatment |
| [27550992](https://pubmed.ncbi.nlm.nih.gov/27550992/) | 2016 | Guideline | J Antimicrob Chemother | ECIL-5 guidelines for PCP prophylaxis in haematological malignancy and stem cell transplant; trimethoprim-sulfamethoxazole is the drug of choice |
| [33870843](https://pubmed.ncbi.nlm.nih.gov/33870843/) | 2021 | Review | Expert Opin Pharmacother | Review of *Pneumocystis jirovecii* with a focus on prevention and treatment |
| [11155588](https://pubmed.ncbi.nlm.nih.gov/11155588/) | 2001 | Review | Dermatol Clin | Dapsone is useful for PCP prophylaxis in HIV disease and is the treatment of choice for dermatitis herpetiformis |
| [18971152](https://pubmed.ncbi.nlm.nih.gov/18971152/) | 2008 | Review | J Formos Med Assoc | Overview of Pneumocystis pneumonia, which remains the leading opportunistic infection in AIDS patients |
| [21246536](https://pubmed.ncbi.nlm.nih.gov/21246536/) | 2011 | Clinical study | Cancer | Dose-related risk factors for dapsone-associated methemoglobinemia in paediatric oncology patients on PCP prophylaxis |
| [8757424](https://pubmed.ncbi.nlm.nih.gov/8757424/) | 1996 | Case series | J Acquir Immune Defic Syndr Hum Retrovirol | Five cases of methemoglobinemia from dapsone and/or primaquine in HIV-infected patients |
| [31631707](https://pubmed.ncbi.nlm.nih.gov/31631707/) | 2021 | Review | Drug Chem Toxicol | Dapsone-induced hepatic complications beyond methemoglobinemia |
| [9606476](https://pubmed.ncbi.nlm.nih.gov/9606476/) | 1998 | Case report | Ann Pharmacother | Dapsone-induced methemoglobinemia during PCP prophylaxis |

<!-- review:begin in-lt-20261225-dapsone-1 -->

## Registered Clinical Trials in India

This table lists interventional clinical trials registered on ClinicalTrials.gov in which Dapsone is an intervention and at least one trial site is in India. It is not the same as the "Clinical Trial Evidence" section on this page, which covers trials of the indications predicted by the model and is not restricted by country; this table answers a different question: has this drug been studied in registered trials in India? Trial titles and site names are copied from the registry record and are not rewritten. Registration of a trial is not evidence of efficacy and does not change the evidence level or the recommendation on this page.

| Registry ID | Trial title | Phase | Status | Enrolment | Trial sites in India | Period |
|------|------|------|------|------|------|------|
| [NCT05984381](https://clinicaltrials.gov/study/NCT05984381) | Efficacy and Safety of add-on Dapsone Versus add-on Methotrexate in Patients With Bullous Pemphigoid | Phase 4 | Completed | 62 | AIIMS Bhubaneswar | 2023-08-01 – 2025-04-01 |

Source: ClinicalTrials.gov (filter AREA[LocationCountry]India AND AREA[StudyType]INTERVENTIONAL) — 1 trials found, 1 shown in the table, ordered by phase and enrolment. Accessed 2026-12-25.

<!-- review:end in-lt-20261225-dapsone-1 -->

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 379 | Acnedap Gel | Tube of 15 gm Gel | Valid |
| 792 | Acnedap Plus Gel | Tube of 15 gm Gel | Valid |
| 1057 | Acnewar Gel | Tube of 15 gm Gel | Valid |
| 1408 | Acnewar Plus Gel | Tube of 15 gm Gel | Valid |
| 58400 | Dapsone Tablet | Bottle of 1000 tablets | Valid |
| 64701 | Dapsib Gel | Tube of 15 gm Gel | Valid |
| 176343 | Pustulex Gel | Tube of 20 gm Gel | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

In the Indian Medicine Dataset, dapsone is recorded as an oral tablet (Dapsone Tablet) and as topical gels; the topical gels are not suitable for treating or preventing PCP. The Quick Overview and the product table under India Market Information show the current number and status of the product records.

<!-- review:begin in-lic-20261201s-dapsone-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Only one of the 7 valid registrations is an oral product (the tablet). The other six are topical gels, which are not suitable for treating or preventing PCP." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201s-dapsone-1 -->

<!-- review:begin in-lf-20261225-dapsone-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Dapsone the data hold 7 product entries; entries not marked as discontinued: 7; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | tube of 15 gm Gel | 5 |
| Pack and dosage form | bottle of 1000 tablets | 1 |
| Pack and dosage form | tube of 20 gm Gel | 1 |
| Strength (first ingredient only, as recorded) | Dapsone (5% w/w) | 6 |
| Strength (first ingredient only, as recorded) | Dapsone (100mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 7 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-dapsone-1 -->

## Safety Considerations

- **Contraindications and risk conditions (not from label text)**: G6PD deficiency, methemoglobinemia due to methemoglobin reductase deficiency, anemia (including macrocytic anemia), liver disease, gallbladder disease, glycogen storage disease, cystinuria, galactosemia, and pyruvate dehydrogenase E3 deficiency.
- **Key adverse effects seen in the literature**: Methemoglobinemia is the most frequently reported, including cases in HIV patients, children, oncology patients and transplant recipients. Hepatic complications, acute pancreatitis and dapsone hypersensitivity syndrome are also reported. A large Phase 4 study (NCT02550080) examined HLA-B*13:01 screening for hypersensitivity risk.
- **Drug interactions**: 350 interactions were identified. Moderate-level ones include aprepitant, metronidazole, picosulfuric acid, nateglinide, nitisinone, rosuvastatin, simvastatin, tinidazole, activated charcoal and troglitazone. Other listed interactions, of unknown severity, include calcitriol, pantoprazole, glimepiride, morphine, metformin, omeprazole, sucralfate, rosiglitazone, lansoprazole and vancomycin.

## Conclusion and Next Steps

**Decision: Proceed with Guardrails**

**Rationale:**
Several completed Phase 3 trials (400 to 700 participants) and recent network meta-analyses support dapsone for PCP prophylaxis, and the folate-pathway mechanism is plausible. However, guidelines still favour trimethoprim-sulfamethoxazole as first-line, so dapsone is best positioned as an alternative for patients who cannot tolerate it. Its methemoglobinemia and hemolysis risks also require guardrails.

**To proceed, the following is needed:**
- Package insert warnings and contraindications for the oral tablet (currently missing, and a blocking gap for safety screening)
- Approved indication text for the Indian registrations, to confirm whether PCP is covered
- Confirmation of the mechanism of action in DrugBank
- G6PD screening and methemoglobin monitoring plan before and during use
- Review of the 10 moderate-level interactions, especially with other agents that can cause methemoglobinemia or hemolysis
- Confirmation that only the oral formulation is used for this indication, since the other six registrations are topical gels

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: dapsone prescribing information, Proficient Rx LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=347c753b-8daa-40f8-9391-0339c9d6679c) |
| 2026-12-01 | "Only one of the 7 valid registrations is an oral product (the tablet). The other six are t" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 7 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registered clinical trials in India: 1 (filtered from ClinicalTrials.gov by trial-site country) | Added a sourced section | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

