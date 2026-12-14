---
layout: default
title: Drug Repurposing Predictions — India
description: "TxGNN drug repurposing reports for 884 medicines in the Indian Medicine Dataset (India), with evidence levels L1–L5 from clinical trials and literature."
last_modified_at: 2026-11-04
nav_order: 1
---

# InTxGNN - India Drug Repurposing Predictions

Welcome to InTxGNN, a drug repurposing prediction system for India using the TxGNN graph neural network.

<!-- local-home:start（母目錄 .claude/gen_local_home_20261029.py 產生，勿手改）-->
## India: what this site covers

This site publishes reports for **{{ site.data.drug_stats.total_drugs }}** medicines listed in the [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset), a public GitHub dataset (India).

Dataset: [Indian Medicine Dataset](https://github.com/junioralive/Indian-Medicine-Dataset), downloaded and compared automatically every week (Mondays). Details: [Data Sources]({{ '/sources/' | relative_url }}).

Reports by evidence level:

| Evidence level | Reports | Share |
|---|---|---|
| L1 | {{ site.data.drug_stats.level_counts.L1 }} | {{ site.data.drug_stats.level_counts.L1 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L2 | {{ site.data.drug_stats.level_counts.L2 }} | {{ site.data.drug_stats.level_counts.L2 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L3 | {{ site.data.drug_stats.level_counts.L3 }} | {{ site.data.drug_stats.level_counts.L3 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L4 | {{ site.data.drug_stats.level_counts.L4 }} | {{ site.data.drug_stats.level_counts.L4 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
| L5 | {{ site.data.drug_stats.level_counts.L5 }} | {{ site.data.drug_stats.level_counts.L5 | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |
{% assign na = site.data.drug_stats.total_drugs | minus: site.data.drug_stats.level_counts.L1 | minus: site.data.drug_stats.level_counts.L2 | minus: site.data.drug_stats.level_counts.L3 | minus: site.data.drug_stats.level_counts.L4 | minus: site.data.drug_stats.level_counts.L5 %}{% if na > 0 %}| N/A | {{ na }} | {{ na | times: 100.0 | divided_by: site.data.drug_stats.total_drugs | round: 1 }}% |{% endif %}

185 predicted drug–disease pairs on this site appear on no other of the 30 TxGNN sites.

### Highest evidence levels on this site

| Medicine | Evidence level |
|---|---|
| [Bendamustine](/drugs/bendamustine/) | L1 |
| [Bromfenac](/drugs/bromfenac/) | L1 |
| [Bupropion](/drugs/bupropion/) | L1 |
| [Busulfan](/drugs/busulfan/) | L1 |
| [Nepafenac](/drugs/nepafenac/) | L1 |
| [Polidocanol](/drugs/polidocanol/) | L1 |
| [Ribavirin](/drugs/ribavirin/) | L1 |
| [Clofarabine](/drugs/clofarabine/) | L1 |
| [Doxorubicin](/drugs/doxorubicin/) | L1 |
| [Potassium](/drugs/potassium/) | L1 |

### Medicines covered only by this site among the 30 TxGNN sites

| Medicine | Evidence level |
|---|---|
| [Amifostine](/drugs/amifostine/) | L4 |
| [Conivaptan](/drugs/conivaptan/) | L4 |
| [Chlormezanone](/drugs/chlormezanone/) | L4 |
| [Enclomiphene](/drugs/enclomiphene/) | L5 |
| [Glycolic Acid](/drugs/glycolic-acid/) | L5 |
| [Levosalbutamol](/drugs/levosalbutamol/) | L5 |
| [Oxaceprol](/drugs/oxaceprol/) | L5 |
| [Rofecoxib](/drugs/rofecoxib/) | L5 |
| [Seratrodast](/drugs/seratrodast/) | L5 |
| [Sparfloxacin](/drugs/sparfloxacin/) | L5 |
| [Amineptine](/drugs/amineptine/) | L5 |
| [Ripasudil](/drugs/ripasudil/) | L5 |
| [Carbenicillin](/drugs/carbenicillin/) | L5 |
| [Minodronic Acid](/drugs/minodronic-acid/) | L5 |
| [Rimonabant](/drugs/rimonabant/) | L5 |

<!-- local-home:end -->

<!-- home-lists:start（母目錄 .claude/gen_home_lists_20261214.py 產生，勿手改；清單內容由 docs/_data/local_facts.json 經 Liquid 帶入，資料檔重算後自動更新）-->
### Medicines with the most listed products in these data

| Medicine | Products not discontinued | Evidence level |
|---|---|---|
{% for d in site.data.local_facts.top_licensed %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.lv }} of {{ d.lt }} | {{ d.l }} |
{% endfor %}
{% if site.data.local_facts.no_current.size > 0 %}
### Medicines whose listed products are all discontinued

These medicines appear in the compiled Indian medicine price dataset, but all of their products are marked discontinued there. CDSCO approval status is not included in these data.

| Medicine | Products in these data | Evidence level |
|---|---|---|
{% for d in site.data.local_facts.no_current %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.lt }} | {{ d.l }} |
{% endfor %}{% if site.data.local_facts.no_current_more > 0 %}
…and {{ site.data.local_facts.no_current_more }} more.
{% endif %}{% endif %}
{% if site.data.local_facts.recent_licence_reviews.size > 0 %}
### Latest corrections in the review logs

Facts on a report page that were checked against the compiled Indian medicine price dataset and corrected; each page lists its corrections in its Review Log.

| Medicine | Corrected on |
|---|---|
{% for d in site.data.local_facts.recent_licence_reviews limit: 8 %}| [{{ d.t }}]({{ d.u | relative_url }}) | {{ d.d }} |
{% endfor %}{% endif %}
<!-- home-lists:end -->

## More about this site

How the predictions are made is on [Methodology]({{ '/methodology/' | relative_url }}); the data behind them on [Data Sources]({{ '/sources/' | relative_url }}); the FHIR R4 API and open data files on [Downloads]({{ '/downloads/' | relative_url }}); the developer and contact details on [About]({{ '/about/' | relative_url }}).

## Important Disclaimer

{: .warning }
> This website is for **research purposes only**. The predictions shown here are computational and have not been clinically validated. They do not constitute medical advice. Always consult healthcare professionals for medical decisions.

---

*Last updated: {{ page.last_modified_at | date: "%Y-%m-%d" }}*
