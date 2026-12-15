---
type: source
title: "P–ADO 相似检验与低自旋方向反演"
title_original: "P–ADO similarity and ray inversion"
aliases: [PADO ray orientation]
created: 2026-12-15
updated: 2026-12-15
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Ray direction, 2026-12-15"
year: 2026
citation_key: PADOSimilar20261215
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/manifest.json"
raw_sha256: "9b1380b2a32800a1af2477ad935b3097212c0300a9fb599b4914a38bb8e453e3"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, pado-neutral-20261215-source, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 相似检验与低自旋方向反演

## Bibliographic Record

[五页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/report.pdf) · [全部延拓核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/atlas.csv) · [七字段入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/observe.py) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/README.md)

## Scope and Reading Depth

采用 [[pado-endcap-20261215-source]] 的七字段与独立正态工作假设。覆盖约束的解析延拓针对 464 个注入和 14 条名义实测输入。低自旋方法只对 196 个初态自旋 3/2 注入和新增 56 个中心回放，取向比仍为 0 至 1，幅比角绝对值至多 89 度。延拓点不作为物理中心。

## Summary

固定候选的保留概率对高斯均值实解析。若在整个物理取向区间严格恒定，解析延拓使它在相同延拓轨迹的其他物理真均值也恒定。等布居极限进一步排除了对全部取向和幅比严格无偏的有限方差单点估计。相同的解析性不要求接近恒定的覆盖也有这些限制。低自旋的有限线段条件检验可保留射线方向。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SI-1 | 464 项有 194 项检测到延拓交点，172 项涉及异号，163 项涉及主导多极互换。 | model-result | interval fixed-point test | [核验](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/verified.json) |
| SI-2 | 降阶 92 个中心都能排除无限直线法保留的反向候选。任意取向理论原始覆盖在 0.6827 与 0.68275 之间。接缝取并和单位剖面保护后只保证下限。 | mathematical-result | conditional Gaussian calculation | [报告第 4 页](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/report.pdf) · [对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/low.csv) |
| SI-3 | 低自旋通过 53/196，新增分散点 7/48，近邻 8/8。 | model-result | direct replay | [结果](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/results.csv) · [直接重算](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/direct.json) |
| SI-4 | 新增 N1 的取向比从生成的 0.094192 经双精度保存变为 0.107196，幅比在六位小数相同。 | model-result | analytic inversion | [精度对照](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/fresh.json) |

## Competing Interpretations and Limitations

严格相似限制重复取样中的候选保留率，不是单次读数的物理解。新增取向盒中点核验曾失败，保留失败脚本和高精度回放。方向修正在看过 H070 后选择，分散样本未显示普遍改善。尚需确定四阶响应对类似近似相似检验的影响。

## Extracted Pages

[延拓](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/shift.png) · [低自旋](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/figure.png) · [截尾限制](../../raw/writing/pado/20261201-research/response-profile-study/pado-similar-20261215/bound.json)
