---
layout: default
title: Piroxicam
parent: Model Prediction Only (L5)
nav_order: 680
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-24
description: "Piroxicam: predicted new indication Colobomatous microphthalmia-rhizomelic dysplasia syndrome (evidence level L5). Approved use: Rheumatoid arthritis, osteoarthritis"
monitor_inn: "Piroxicam"
predicted_indications: ["colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "pseudoachondroplasia", "WHIM syndrome", "rheumatoid nodulosis", "juvenile idiopathic arthritis"]
---

# Piroxicam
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

## Piroxicam: From Rheumatoid Arthritis to Colobomatous Microphthalmia-Rhizomelic Dysplasia Syndrome
{: .text-alpha }

## One-Sentence Summary

Piroxicam is a non-steroidal anti-inflammatory drug (NSAID) originally used for rheumatoid arthritis and osteoarthritis.
The TxGNN model's top-ranked prediction is **colobomatous microphthalmia-rhizomelic dysplasia syndrome**, a rare developmental syndrome, but **no clinical trials and no publications** support it, and no plausible mechanistic link has been identified. The best-supported alternative among the model's predictions is **juvenile idiopathic arthritis (JIA)**, which has 10 publications but no registered clinical trials.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Rheumatoid arthritis, osteoarthritis (the data compiled for this report contain no approved-indication text from the India licences) |
| Predicted New Indication | Colobomatous microphthalmia-rhizomelic dysplasia syndrome (top-ranked prediction) |
| TxGNN Prediction Score | 1.0000 |
| Evidence Level | L5 (model prediction only) |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for piroxicam: "Piroxicam has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of Piroxicam Capsules, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)." ([DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4), label version 2026-09-29; accessed 2026-11-19.) Piroxicam is generally known as a non-selective COX-1/COX-2 inhibitor that reduces prostaglandin-mediated inflammation and pain. This is consistent with its use in rheumatoid arthritis and osteoarthritis.

For the top-ranked prediction, **no mechanistic link is identified**. Colobomatous microphthalmia-rhizomelic dysplasia syndrome is a rare developmental skeletal and ocular syndrome, and COX inhibition has no known role in its underlying biology. The very high score comes from the TxGNN model (deep learning) and may reflect similarities the model learned between related diseases, not biological evidence. The other top-ranked predictions (brachydactyly-syndactyly syndrome, Hunter-Thompson acromesomelic dysplasia, brachyolmia-amelogenesis imperfecta syndrome, myosclerosis, brachyolmia, WHIM syndrome) show the same pattern: very high scores, no trials, no literature, and no plausible mechanism.

Two lower-ranked predictions are somewhat more plausible:
- **Juvenile idiopathic arthritis (score 0.9993)**: NSAID symptom control is mechanistically consistent with piroxicam's known action. Its long half-life allows once-daily dosing, and paediatric pharmacokinetic data exist. However, the evidence is largely historical (1980s–1990s) and symptomatic rather than disease-modifying, and JIA management has since shifted to DMARDs and biologics.
- **Rheumatoid nodulosis and pseudoachondroplasia**: these are only indirectly plausible (related to rheumatoid arthritis, or general analgesic use for joint pain), with no specific supporting studies.

## Clinical Trial Evidence

Currently no related clinical trials registered for the top-ranked prediction, or for any of the ten predicted indications evaluated.

## Literature Evidence

No literature is available for the top-ranked prediction. The most relevant literature, for the best-supported alternative (juvenile idiopathic arthritis), is shown below.

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [3510686](https://pubmed.ncbi.nlm.nih.gov/3510686/) | 1986 | RCT | British Journal of Rheumatology | 8-week double-blind crossover study of piroxicam vs naproxen in 47 children with seronegative juvenile chronic arthritis; no significant difference between treatments |
| [2957205](https://pubmed.ncbi.nlm.nih.gov/2957205/) | 1987 | Clinical study | European Journal of Rheumatology and Inflammation | 26 patients with juvenile rheumatoid arthritis randomised to piroxicam or naproxen; painful and swollen joint counts decreased significantly |
| [38680254](https://pubmed.ncbi.nlm.nih.gov/38680254/) | 2024 | Systematic review / network meta-analysis | World Journal of Clinical Cases | Compares different NSAIDs for JIA (the available abstract does not state the conclusions) |
| [33632948](https://pubmed.ncbi.nlm.nih.gov/33632948/) | 2021 | Systematic review / network meta-analysis | Indian Pediatrics | Compares the efficacy and safety of nine NSAIDs in JIA |
| [1782984](https://pubmed.ncbi.nlm.nih.gov/1782984/) | 1991 | Pharmacokinetic study | European Journal of Clinical Pharmacology | Ten children aged 7–16 on once-daily piroxicam; mean half-life about 32.6 hours |
| [2185374](https://pubmed.ncbi.nlm.nih.gov/2185374/) | 1990 | Review | Kinderarztliche Praxis | Overview of drug therapy for juvenile chronic arthritis, including piroxicam |
| [9890680](https://pubmed.ncbi.nlm.nih.gov/9890680/) | 1998 | Long-term follow-up | Clinical Rheumatology | Long-term toxicity of antirheumatic and anti-inflammatory drugs in 117 children from a paediatric rheumatology clinic |

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The data compiled for this report contain no approved-indication text for any of them.

<!-- review:begin in-lic-20261201p-piroxicam-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Piroxicam has 20 valid single-ingredient registrations in India and none cancelled." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-piroxicam-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 29607 | Brexic 20mg Tablet DT | Strip of 10 tablet dt | Valid |
| 33245 | Brexic 20mg Injection | Vial of 2 ml Injection | Valid |
| 49608 | Cesic-MD Tablet | Strip of 10 tablet md | Valid |
| 61054 | Dupox 40mg Injection | Vial of 2 ml Injection | Valid |
| 68794 | Doloage 20mg Injection | Vial of 2 ml Injection | Valid |
| 81511 | Ericam 20mg Injection | Vial of 2 ml Injection | Valid |
| 112407 | Inflavan 20mg Tablet | Strip of 10 tablets | Valid |
| 114857 | Jetcam Tablet DT | Strip of 10 tablet dt | Valid |
| 120097 | Kemonex 20mg Tablet DT | Strip of 10 tablet dt | Valid |
| 125369 | Lonex 8mg Tablet DT | Strip of 10 tablet dt | Valid |
| 164619 | Oxi DT 20mg Tablet | Strip of 10 tablet dt | Valid |
| 169832 | Opiram 20mg Injection | Vial of 2 ml Injection | Valid |
| 175670 | Pixi 20mg Tablet DT | Strip of 10 tablet dt | Valid |
| 176193 | Pironex 20mg Tablet DT | Strip of 10 tablet dt | Valid |
| 178051 | Plux 20mg Tablet DT | Strip of 10 tablet dt | Valid |
| 182621 | Pirospey 40 Injection | Ampoule of 2 ml Injection | Valid |
| 187487 | Roxicam 20mg Injection | Vial of 2 ml Injection | Valid |
| 188504 | Ripio 20mg Tablet | Strip of 10 tablets | Valid |
| 196970 | Roxpie 20mg Injection | Vial of 1 Injection | Valid |
| 203376 | Siscam Tablet DT | Strip of 10 tablet dt | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

Available forms include oral dispersible tablets, standard tablets, and orally disintegrating (MD) tablets, as well as injectables (vials and ampoules).

<!-- review:begin in-lf-20261225-piroxicam-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Piroxicam the data hold 20 product entries; entries not marked as discontinued: 20; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablet dt | 9 |
| Pack and dosage form | vial of 2 ml Injection | 6 |
| Pack and dosage form | strip of 10 tablets | 2 |
| Pack and dosage form | strip of 10 tablet md | 1 |
| Pack and dosage form | vial of 1 Injection | 1 |
| Pack and dosage form | ampoule of 2 ml Injection | 1 |
| Strength (first ingredient only, as recorded) | Piroxicam (20mg) | 18 |
| Strength (first ingredient only, as recorded) | Piroxicam (8mg) | 1 |
| Strength (first ingredient only, as recorded) | Piroxicam (40mg) | 1 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 20 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-piroxicam-1 -->

## Safety Considerations

- **Contraindications (from the knowledge graph, not label text)**: hypertension, kidney disease, liver disease (including acute liver failure, hepatitis and drug-induced liver injury), gallbladder disease, congestive heart failure, myocardial infarction and other cardiovascular or heart disease, stroke and cerebrovascular disorders, thrombotic disease, blood coagulation disease, active peptic ulcer disease, anaemia and haemoglobinopathy, substance abuse/dependence, and vision disorders.
- **Drug Interactions**: 216 interactions were recorded. Examples at Moderate level include acetylsalicylic acid, corticosteroids (hydrocortisone, dexamethasone, betamethasone, triamcinolone, budesonide), metformin, sulfonylureas (chlorpropamide, glimepiride), mesalazine, balsalazide, aprepitant, and potassium salts. Minor-level examples include famotidine, ranitidine, cimetidine, and linaclotide.

Package insert warnings and contraindications were not available; please refer to the package insert for label safety information.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The top-ranked prediction has a very high model score but no clinical trials, no literature, and no plausible mechanism, so it is most likely a TxGNN model (deep learning) artifact. The best-supported alternative, juvenile idiopathic arthritis, has some historical evidence (L3) but is not a new, disease-modifying use, since NSAID symptom control is already established and care has moved to DMARDs and biologics.

**To proceed, the following is needed:**
- Package insert warnings and contraindications from the India licences (currently blocking safety screening)
- Detailed mechanism of action data from DrugBank
- For JIA: a focused review of current NSAID positioning against DMARDs and biologics, and the conclusions of the 2021 and 2024 network meta-analyses
- Approved-indication text for the India registrations

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: piroxicam prescribing information, Sportpharm LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=41425352-2a59-43ef-bccc-f8cc69e72be4) |
| 2026-12-01 | "Piroxicam has 20 valid single-ingredient registrations in India and none cancelled." → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |
| 2026-12-25 | Registration facts for India (counted over 20 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

