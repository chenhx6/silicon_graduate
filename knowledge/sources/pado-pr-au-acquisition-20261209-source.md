---
type: source
title: "¹³⁵Pr 与 ¹⁸⁷Au 单点分析的采集谱系、名义端口与公开档案边界"
title_original: "Pr and Au experimental response audit"
aliases: [JR148 candidate, 187Au RIBLL run, Pr Au PADO acquisition]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: skimmed
canonical_source: "JYFL SSNET 2016 + Lv thesis and Pr supplement + IMP RIBLL experiment and operations records"
year: 2026
citation_key: PADOExperimentalAcquisition20261209
raw_file: "raw/papers/gpt/query/20261209-pado-pr-au-acquisition/manifest.json"
raw_sha256: "dbe68819bca021544f4efd5adb695bdfb8c24c54281b181cfb52c8cf19c733cf"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [lv-2022-evidence-against-wobbling-135pr, guo-2022-low-spin-wobbling-187au, pado-fitted-center-20261209-source]
tags: [coincidence-response, pado, geometry, acquisition]
---

# ¹³⁵Pr 与 ¹⁸⁷Au 的原采集记录核查

## Summary

¹³⁵Pr 的 JYFL `JR148` 提案与同采集的 Nd 研究高度相符，是候选档案键。公开的作者论文提供 39 个名义端口。¹⁸⁷Au 的实际终端由实验组公告直接确认为 HIRFL RIBLL。两核的公开搜索均没有取回唯一运行号、原联合矩阵和足以复算有符号混合比的完整逐线响应。

## Bibliographic Record

J. Pakarinen 的 SSNET 2016 公共报告第 10 张幻灯片，吕冰峰学位论文 §4.1–4.2、附录表 A.1，Lv 等 ¹³⁵Pr 补充图 3，IMP 2022 年 4 月 2 日实验报道，HIRFL 2020 运行报告 §7-1。下载版本和具体查询见 [馆藏清单](../../raw/papers/gpt/query/20261209-pado-pr-au-acquisition/manifest.json)。

## Scope and Reading Depth

查验公开提案记录、实际同批谱图、探测器端口表、设备说明和实验终端。读入可用的精确档案检索结果及设备工作文件格式。索引中无匹配的结果限于此次查询与访问范围。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PAA-1 | 计划 `JR148` 列 C. Petrache、¹³⁵,¹³⁶Nd 和七天。它与 Pr 刊文及同采集 Nd 的束流、靶和时长证据相容，仍需提案到运行的联结。 | our-inference | direct | SSNET PDF 10，吕冰峰论文 PDF 66，Lv 2022 刊文 PDF 2 |
| PAA-2 | 名义端口表含 39 个不同角坐标，75.5° 环 Q14 在两个方位重复。450 keV 显示门中的两条纯 E2 控制，在五种本底窗设定下显示正的不对称度。 | model-result | direct | 学位论文表 A.1，Pr 补充图 3，`experiment/pr-response-checks.json` |
| PAA-3 | IMP 直接标识 ¹⁸⁷Au 采集使用的 RIBLL 终端。运行报告的 5.98 MeV/u 氧束记录是可供匹配的候选束流日志项。 | experimental-fact | direct | IMP 报道第一段，运行报告印页 206 表 3 第 16 行 |

## Competing Interpretations and Limitations

提案号、名义端口、设施通用配置和实际分析运行文件分别对应不同证据。波段物理结论及混合比分支不能从这些档案线索单独确定。显示谱图中的控制线主要核对分选方向，真实逐门效率、曝光、分析本领和协方差仍要绑定同一采集及相同门。原读数与误差用于后续条件反演。

## Extracted Pages

[提案定位图](../../raw/papers/gpt/query/20261209-pado-pr-au-acquisition/evidence/pr-jr148-slide10.png) · [IMP 公告本地快照](../../raw/papers/gpt/query/20261209-pado-pr-au-acquisition/evidence/au-imp-experiment-news.html) · [响应复核](../../raw/writing/pado/20261201-research/tail-study/experiment/README.md)
