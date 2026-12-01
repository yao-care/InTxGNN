---
layout: default
title: Gefitinib
parent: Model Prediction Only (L5)
nav_order: 387
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-24
monitor_inn: "Gefitinib"
predicted_indications: ["fibromatosis, gingival", "fibroma of lung", "inclusion body myopathy with early-onset Paget disease with or without frontotemporal dementia", "hamartoma of lung", "lung benign neoplasm", "Leukomelanoderma-infantilism-intellectual disability-hypodontia-hypotrichosis syndrome", "lung germ cell tumor", "pulmonary sulcus neoplasm", "junctional epidermolysis bullosa"]
description: "Gefitinib: predicted new indication Fibromatosis, gingival (evidence level L5). In India: at least 20 listed products"
---

# Gefitinib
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

## Gefitinib: Fibromatosis, gingival
{: .text-alpha }

## One-Sentence Summary

Gefitinib is an EGFR tyrosine kinase inhibitor originally used to treat non-small cell lung cancer (NSCLC).
The TxGNN model predicts it may be effective for **gingival fibromatosis**, but this is a computational prediction only,
with **0 clinical trials** and **0 publications** currently supporting this direction.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | Fibromatosis, gingival |
| TxGNN Prediction Score | 0.9989 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (at least 20) – CDSCO approval status is not included in this data |
| Number of Listed Products | at least 20 |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Mechanism of Action section of the US FDA-approved prescribing information for gefitinib: "The epidermal growth factor receptor (EGFR) is expressed on the cell surface of both normal and cancer cells and plays a role in the processes of cell growth and proliferation. Some EGFR activating mutations (exon 19 deletion or exon 21 point mutation L858R) within NSCLC cells have been identified as contributing to the promotion of tumor cell growth, blocking of apoptosis, increasing the production of angiogenic factors and facilitating the processes of metastasis. […] Gefitinib reversibly inhibits the kinase activity of wild-type and certain activating mutations of EGFR, preventing autophosphorylation of tyrosine residues associated with the receptor, thereby inhibiting further downstream signaling and blocking EGFR-dependent proliferation." ([DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41), label version 2023-02-28; accessed 2026-11-19.) Based on known information, gefitinib is an oral EGFR tyrosine kinase inhibitor, its efficacy in EGFR-mutated non-small cell lung cancer is well established, and mechanistically it might be applicable to conditions driven by EGFR-mediated cell proliferation.

Gingival fibromatosis is a fibrotic overgrowth of gum tissue and is very different from lung cancer. The only link suggested is that EGFR signalling could contribute to fibroblast proliferation. This is speculative: no trial or publication in the data supports it, and the high TxGNN score is a model output alone.

Among the other top-ranked predictions, only a few have any literature, and that literature mostly concerns gefitinib's existing use in lung cancer, resistance mechanisms or adverse effects. It does not show a new therapeutic use. For example, the lung hilum carcinoma and pulmonary sulcus neoplasm predictions largely restate the approved NSCLC use, and some matches are plainly spurious (a formulation paper matched to "lung germ cell tumor" because of the word "germ").

## Clinical Trial Evidence

Currently no related clinical trials registered for gingival fibromatosis.

## Literature Evidence

Currently no related literature available for gingival fibromatosis.

## India Market Information

The Quick Overview and the product table under India Market Information show the current number and status of the product records. The records contain no approved-indication text.

<!-- review:begin in-lic-20261201p-gefitinib-1 -->

> **Review correction (2026-12-01)**: Originally stated: "Gefitinib has 20 valid single-ingredient registrations in India and no combination or cancelled registrations." Fixed licence counts and status removed (review 2026-12-01) because they change with the weekly updates of the Indian medicine data (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices); the Quick Overview and the product table under India Market Information show the current number and status of the product records. Source: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset).

<!-- review:end in-lic-20261201p-gefitinib-1 -->

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 11950 | Adgef 250 Tablet | Bottle of 15 tablets | Valid |
| 33308 | Bingeff 250 Tablet | Strip of 10 tablets | Valid |
| 39563 | Chemofit 250mg Tablet | Strip of 1 Tablet | Valid |
| 66935 | Denrit 250mg Tablet | Strip of 10 tablets | Valid |
| 80053 | Emfib 250mg Tablet | Strip of 10 tablets | Valid |
| 88297 | Fitnib 250mg Tablet | Strip of 10 tablets | Valid |
| 94402 | Geftinat 250mg Tablet | Bottle of 30 tablets | Valid |
| 94713 | Gefticip Tablet | Strip of 30 tablets | Valid |
| 94924 | Gefitero Tablet | Strip of 10 tablets | Valid |
| 95429 | Geffy 250mg Tablet | Strip of 10 tablets | Valid |
| 96572 | Gefifect 250mg Tablet | Bottle of 30 tablets | Valid |
| 97541 | Gefshil 250mg Tablet | Strip of 10 tablets | Valid |
| 97555 | Geftin 250mg Tablet | Strip of 10 tablets | Valid |
| 98332 | Geftinix 250mg Tablet | Bottle of 30 tablets | Valid |
| 99608 | Grexam 250mg Tablet | Strip of 30 tablets | Valid |
| 100119 | Geftiglob 250mg Tablet | Bottle of 30 tablets | Valid |
| 109077 | Iressa 250mg Tablet | Box of 30 tablets | Valid |
| 118509 | Kabigef 250mg Tablet | Strip of 10 tablets | Valid |
| 142604 | Medigef Tablet | Bottle of 10 tablets | Valid |
| 171201 | O Gnat 250mg Tablet | Strip of 30 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

Only part of the licence list is held in the data; the list may be incomplete.

<!-- licenses:end -->

## Cytotoxicity

| Item | Content |
|------|------|
| Cytotoxicity Classification | Targeted therapy (EGFR tyrosine kinase inhibitor) |
| Myelosuppression Risk | Please refer to the package insert warnings and precautions |
| Emetogenicity Classification | Please refer to the package insert warnings and precautions |
| Monitoring Items | Liver function and respiratory symptoms (suggested by the contraindication-related disease associations and the case literature on pneumonitis); please also refer to the package insert |
| Handling Protection | Please refer to the package insert warnings and precautions |

## Safety Considerations

- **Disease associations flagged in the knowledge graph (not label text)**: liver disease, gallbladder disease, interstitial lung disease, pulmonary fibrosis, postinflammatory pulmonary fibrosis. Published case reports describe gefitinib-induced acute pneumonitis and interstitial lung disease, including a fatal case.
- **Other safety signals in the literature**: cutaneous toxicity (acneiform eruption, paronychia, xerosis), experimental evidence of QT prolongation, and a case report of recurrent myocardial infarction. The cutaneous toxicity is particularly relevant to any use in skin or mucosal disorders.
- **Drug Interactions**: 349 interactions were identified. The main moderate-level ones are:
  - Acid-suppressing drugs: famotidine, ranitidine, cimetidine, nizatidine, and the proton pump inhibitors omeprazole, esomeprazole, lansoprazole, dexlansoprazole, pantoprazole and rabeprazole
  - Clarithromycin
  - Aprepitant
  - Dexamethasone
  - Naltrexone
  - Azole antifungals (miconazole, clotrimazole)
  - Troglitazone

Package-insert warnings and contraindications were not available for this report; please refer to the package insert.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
The prediction rests on a model score alone (Evidence Level L5), with no clinical trials or literature and only a speculative mechanistic link. Gefitinib also carries known pulmonary, skin and liver safety concerns that would need to be weighed against any benefit in a non-malignant condition.

**To proceed, the following is needed:**
- Mechanism of action data (from DrugBank)
- Package insert warnings and contraindications (from the Indian regulatory source), which are required before safety screening can proceed
- Preclinical or mechanistic evidence that EGFR inhibition affects gingival fibroblast proliferation
- Review of the other top-ranked predictions: lung hilum carcinoma and pulmonary sulcus neoplasm have some indirect literature (Evidence Level L4) but mainly reflect the existing NSCLC use rather than a new indication

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Currently, detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: Iressa (gefitinib) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=827d60e8-7e07-41b7-c28b-49ef1c4a5a41) |
| 2026-12-01 | "Gefitinib has 20 valid single-ingredient registrations in India and no combination or canc" → no fixed status/count; points to the overview and the table | Corrected | [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

