---
type: source
title: "¹³⁵Pr 的同采集角比分选、效率证据与公开档案检验"
title_original: "135Pr original-campaign angular-normalization evidence and repository lookup"
aliases: [135Pr same campaign ring calibration, JUROGAM II PADO acquisition crosswalk]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: primary-source-and-repository-snapshot-collection
reading_depth: read
canonical_source: "Original JUROGAM II campaign papers, author material and public data catalogues"
year: 2026
citation_key: PADOPr135CampaignGates20261209
raw_file: "raw/papers/gpt/query/20261209-pr135-gate-calibration/manifest.json"
raw_sha256: "63c4bddabb17ca2d928dd3ed02c7533d9792a0b2b92e97cd0b8bca4eb4e87c1e"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [lv-2022-evidence-against-wobbling-135pr, lv-2025-136pr-tac-covariant-density-functional]
tags: [135pr, pado, jurogam-ii, angle-efficiency, gamma-coincidence]
---

# ¹³⁵Pr 的同采集角比分选、效率证据与公开档案检验

## Summary

¹³⁵Pr 主文的采集特征与作者组 ¹³⁵Nd、¹³⁶Pr 后续论文相合。作者会议报告直接将 Pr 与数个 Nd 反应道放在同次采集。¹³⁵Nd 保留原相同门轴和四环分组，学位论文及 ¹³⁷Nd 原文确认了分组效率处理。公开证据支持硬件与分选口径的追溯，未给 ¹³⁵Pr 450.2 或 747.3 keV 逐环效率、门窗、峰面积或联合协方差。

## Bibliographic Record

资料集包含 Liverpool 可读作者稿、Indico 作者报告和会议摘要、公开仓储及 DOI 检索的实际响应。用原始 DOI、页码、采集参数区分同批次证据和不同反应道。2026 年 12 月 9 日留档。论文、报告和目录同源时按一次证据使用。

## Scope and Reading Depth

¹³⁵Pr 2022 主文 PDF 第 2–3 页及补充第 1、3–5 页，¹³⁵Nd 2025 作者稿第 2–3 页，¹³⁶Pr 2025 作者稿第 2 页与比较表，CWAN 2023 作者报告第 9–10、38–39 页。追加核对学位论文第 67–71 页及同批 ¹³⁷Nd 的表 1 和效率段。目录回执范围包括 Crossref、DataCite、HEPData、NNDC、theses.fr、CORDIS 和 Indico。档案未检出的材料可能仍有其它收录方式。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PGATE-1 | 三份论文给出 \(^{100}\mathrm{Mo}+{}^{40}\mathrm{Ar}\)、152 MeV、0.5 mg/cm²、同一 JUROGAM II 组成及约 \(5.1\times10^{10}\) 三重以上符合事例。¹³⁶Pr 作者稿给出后角 10 台和 5 台。CWAN 作者报告直接将 ¹³⁵Pr 与 ¹³⁵˒¹³⁶˒¹³⁷Nd 列在同一运行。 | published-observable-identity | direct | Lv 2022 PDF 2；`lv-2025-nd135-author-manuscript.pdf` p. 2；`lv-2025-pr136-author-manuscript.pdf` p. 2；`lv-cwan23-talk.pdf` pp. 9–10 |
| PGATE-2 | ¹³⁵Nd 作者稿在全角轴施加相同的能量门，分母为 75.5°、104.5°，分子为 133.6°、157.6°。给出拉伸偶极、四极的参照约 0.8、1.4。相对强度列说明有校正，未给 ¹³⁵Pr 目标线逐环权重。 | published-observable-identity | direct | `lv-2025-nd135-author-manuscript.pdf` pp. 2–3，角比公式、Table I；`lv-cwan23-talk.pdf` p. 39 |
| PGATE-3 | 以 ¹³⁵Pr 原 DOI 查 DataCite 返回同文 arXiv 版本，HEPData 返回 0 条，Crossref 未报告关联数据对象。现有可读材料中未定位到逐门计数或校准清单。 | task-inference | direct | `pr135-datacite-linked.json` `data[0]`；`pr135-hepdata-doi.json` `total`；`pr135-crossref-registered.json` `message.relation` |
| PGATE-4 | 学位论文第 67–68 页给整阵 EFFIT 系数，第 71 页写明两组分别归一。¹³⁷Nd 同次原件独立记录后组与近组的分别效率校正。整阵曲线无法拆出后、近、各环各门的数值。 | experimental-method | direct | 吕冰峰学位论文 PDF 67–68、71，式 (4.10)；Petrache 等 ¹³⁷Nd PDF 5，表 1 后 |
| PGATE-5 | 450.2 的 747 门附近有同批 Nd \(436.8\to294.8\to749.3\) keV 的正宇称级联候选，另有独立 749.1 keV 负宇称 E2 线。747.3 的 450 门可用 ¹³⁴Ce 720.9 与同批 ¹³⁶Nd 771.8 两条 E2 控制复核。具体混入率以及目标线实际分组净面积极待原门窗和旁带。 | task-inference | direct | Lv 2022 SI PDF 3–4；Petrache 等 ¹³⁷Nd Table 1；Petrache 等 ¹³⁴Ce Table 1，印页 064305-8；Lv 等 ¹³⁶Nd Table 1 |

## Competing Interpretations and Limitations

同反应条件、事例总量与仪器构型支持同采集谱学分析的关联。角比参照只能对控制解释提供约束。目标峰面积的分环权可随门、有效活时间、相对效率和本底改变，不能从台数或在其它反应道所得的拉伸参照唯一得到。Fig. 2(e) 绿轴更正和多组正权的回代见 [[pado-global-geometry-20261209-source]]。

## Extracted Pages

[外部原件和版本清单](../../raw/papers/gpt/query/20261209-pr135-gate-calibration/manifest.json) · [实际请求回执](../../raw/papers/gpt/query/20261209-pr135-gate-calibration/requests.json) · [本地学位论文](../../raw/theses/degree-dissertation/吕冰峰.pdf#page=68) · [同批 ¹³⁷Nd 期刊原件](<../../raw/papers/2020_Petrache et al_Multiple chiral bands in $$^{137}$$Nd.pdf#page=5>) · [原刊绿轴与响应回代](../../raw/writing/pado/20261201-research/global-geometry-study/experiment/README.md)
