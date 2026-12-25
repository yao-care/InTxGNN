---
layout: default
title: Cimetidine
parent: Model Prediction Only (L5)
nav_order: 183
evidence_level: L5
indication_count: 4
monitor_inn: "Cimetidine"
predicted_indications: ["peptic ulcer perforation", "duodenal obstruction", "acne (disease)", "abnormality of glucagon secretion"]
last_modified_at: 2026-11-24
description: "Cimetidine: predicted new indication peptic ulcer perforation (evidence level L5). In India: 8 listed products (8 not discontinued)"
---

# Cimetidine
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

## Cimetidine: Histamine H2-receptor antagonist → peptic ulcer perforation
{: .text-alpha }

## One-Sentence Summary

Cimetidine is a histamine H2-receptor antagonist that reduces stomach acid. The TxGNN model predicts it may be relevant for **peptic ulcer perforation**, but no clinical trials are registered and the 20 publications compiled for this report are mostly case reports, reviews and observational analyses. Several of them describe perforation occurring while patients were taking cimetidine.

## Quick Overview

| Item | Content |
|------|------|
| Original Indication | Not recorded in the local data |
| Predicted New Indication | peptic ulcer perforation |
| TxGNN Prediction Score | 0.9977 |
| Evidence Level | L5 |
| India Market Status | Listed in a compiled Indian medicine price dataset (8 of 8) – CDSCO approval status is not included in this data |
| Number of Listed Products | 8 (valid: 8) |
| Recommended Decision | Hold |

## Why is This Prediction Reasonable?

According to the Clinical Pharmacology section of the US FDA-approved prescribing information for cimetidine: "Cimetidine tablets competitively inhibits the action of histamine at the histamine H 2 receptors of the parietal cells and thus is a histamine H 2 -receptor antagonist. Cimetidine is not an anticholinergic agent. Studies have shown that cimetidine tablets inhibit both daytime and nocturnal basal gastric acid secretion." ([DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43), label version 2026-07-15; accessed 2026-11-19.) Cimetidine belongs to the H2-receptor antagonist class, which lowers gastric acid secretion. In principle, acid suppression could support healing of the ulcer that underlies a perforation.

However, perforation is an acute surgical emergency, and acid suppression is not a treatment for it. Several reports in the literature describe perforation occurring while patients were already on cimetidine (PMIDs 3967139, 6743974, 7082957). This argues against efficacy in preventing or treating this complication. The high model score most likely reflects the general association between cimetidine and peptic ulcer disease rather than a true therapeutic signal.

No cited study tests cimetidine as a treatment for peptic ulcer perforation. The evidence level is therefore L5.

## Clinical Trial Evidence

Currently no related clinical trials registered.

## Literature Evidence

| PMID | Year | Type | Journal | Key Findings |
|------|-----|------|------|---------|
| [8364140](https://pubmed.ncbi.nlm.nih.gov/8364140/) | 1993 | Review of controlled trials | Aliment Pharmacol Ther | Continuous H2-antagonist therapy reduces ulcer recurrence; relapse rates vary with study design |
| [6113521](https://pubmed.ncbi.nlm.nih.gov/6113521/) | 1981 | Review | Lancet | Overview of cimetidine and peptic ulcer |
| [3967139](https://pubmed.ncbi.nlm.nih.gov/3967139/) | 1985 | Case report | Br J Surg | Perforation occurring while on cimetidine |
| [6743974](https://pubmed.ncbi.nlm.nih.gov/6743974/) | 1984 | Case report | Br J Surg | Nine duodenal ulcer perforations on cimetidine; all eventually needed truncal vagotomy and drainage |
| [7082957](https://pubmed.ncbi.nlm.nih.gov/7082957/) | 1982 | Hospital review/letter | Br J Surg | After cimetidine became available, elective ulcer operations fell 45%, perforations only about 10% |
| [6649737](https://pubmed.ncbi.nlm.nih.gov/6649737/) | 1983 | Observational analysis | Z Gastroenterol | Operations for ulcer fell 35% after cimetidine; fewer elective cases, with a smaller decrease in complicated ulcers |
| [6861858](https://pubmed.ncbi.nlm.nih.gov/6861858/) | 1983 | Observational analysis | Eur J Clin Pharmacol | Peptic-ulcer-related discharges were about 10% lower once cimetidine was widely available |
| [1975090](https://pubmed.ncbi.nlm.nih.gov/1975090/) | 1990 | Review | Minerva Chir | Ulcer therapy before and after cimetidine; surgical outcomes |
| [6150640](https://pubmed.ncbi.nlm.nih.gov/6150640/) | 1984 | Review | Am J Med | Hospitalizations for duodenal ulcer fell, but perforation incidence did not change significantly |
| [922364](https://pubmed.ncbi.nlm.nih.gov/922364/) | 1977 | Report | Br Med J | Perforation of peptic ulcer after withdrawal of cimetidine |

## India Market Information

<!-- licenses:begin -->

| Dataset ID | Product Name | Pack Size | Status |
|------|------|------|------|
| 39565 | C Met 400mg Tablet | Strip of 10 tablets | Valid |
| 39684 | Cimetiget 400mg Tablet | Strip of 10 tablets | Valid |
| 42593 | Cimetin 200mg Tablet | Strip of 10 tablets | Valid |
| 43394 | Cimetiget 200mg Tablet | Strip of 10 tablets | Valid |
| 155392 | Neotid 400mg Tablet | Strip of 10 tablets | Valid |
| 223407 | Tagasec 200mg Tablet | Strip of 10 tablets | Valid |
| 231297 | Ulciban 400mg Tablet | Strip of 10 tablets | Valid |
| 231300 | Ulciban 200mg Tablet | Strip of 10 tablets | Valid |

Source: Indian Medicine Dataset (junioralive/Indian-Medicine-Dataset on GitHub), a third-party compilation of Indian medicine prices; dataset ID, product name and pack size as recorded in the dataset. CDSCO approval status is not included in this data.

<!-- licenses:end -->

<!-- review:begin in-lf-20261225-cimetidine-1 -->

## India Registration Facts

This table is generated by programme from the Indian medicine data used in this report (a third-party compilation of Indian medicine prices, not a CDSCO register). For Cimetidine the data hold 8 product entries; entries not marked as discontinued: 8; marked as discontinued: 0. The counts below cover the entries that are not discontinued, and the text in the Item column is copied from the source data without rewriting; for combination products the data record only the first ingredient and its strength.

| Category | Item (as recorded in the data) | Products |
|------|------|------|
| Pack and dosage form | strip of 10 tablets | 8 |
| Strength (first ingredient only, as recorded) | Cimetidine (400mg) | 4 |
| Strength (first ingredient only, as recorded) | Cimetidine (200mg) | 4 |

Source: the Indian medicine data used in this report (Indian Medicine Dataset), counted over 8 product entries. The programme recounts this table whenever the data change. Accessed 2026-12-25.

<!-- review:end in-lf-20261225-cimetidine-1 -->

## Safety Considerations

- **Disease-related cautions (not label text):** The data compiled for this report flag liver disease, gallbladder disease, impaired renal function and gastric cancers (including gastric carcinoma and gastric neoplasm) as conditions of concern.
- **Drug Interactions:** 551 interactions are recorded. Examples at moderate level include paclitaxel, fentanyl, acalabrutinib, lidocaine, acebutolol, dihydrocodeine, codeine, tramadol, nifedipine and alfentanil. Minor-level examples include dolutegravir, zidovudine, acetaminophen, ibuprofen and ethanol.

Please refer to the package insert for warnings and contraindications.

## Conclusion and Next Steps

**Decision: Hold**

**Rationale:**
No clinical trial or study directly supports cimetidine for peptic ulcer perforation. Case reports show perforation occurring during cimetidine therapy, so the prediction looks like an artifact of the drug's link to ulcer disease.

**To proceed, the following is needed:**
- Direct clinical evidence in perforated ulcer, such as controlled studies of post-operative or conservative management
- Mechanism of action data
- Package insert warnings and contraindications from the Indian regulatory source
- A review of the interaction profile for likely co-medications

<!-- review:begin log -->

## Review Log

Below is the review log for this page: statements checked against the Indian medicine data used by this site (the Indian Medicine Dataset, a third-party compilation of Indian medicine prices). Corrections are limited to basic factual statements; model predictions, evidence levels, and conclusions were not rewritten. A statement that mechanism-of-action data were not available was replaced with an excerpt from the cited official prescribing information or database.

| Review date | Item | Action | Source |
|------|------|------|------|
| 2026-11-19 | "Detailed mechanism of action data is not available in the data compiled for this report" replaced with a sourced mechanism-of-action statement | Statement that mechanism-of-action data were not available replaced with a sourced excerpt | [DailyMed: cimetidine prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=06c0a509-026f-44e0-9975-a94a8de51d43) |
| 2026-12-25 | Registration facts for India (counted over 8 product entries) | Added a sourced section | [Indian Medicine Dataset (third-party compilation of Indian medicine prices)](https://github.com/junioralive/Indian-Medicine-Dataset) |

<!-- review:end log -->

## Disclaimer

This content is for research purposes only and does not constitute medical advice.
Clinical validation is required before any clinical application.

---

