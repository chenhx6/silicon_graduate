---
type: source
title: "P–ADO 低自旋解析消元与窗外距离"
title_original: "P–ADO spin 3/2 analytic inversion"
aliases: [PADO spin 3/2 analytic inversion]
created: 2026-12-16
updated: 2026-12-16
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Spin 3/2, 2026-12-16"
year: 2026
citation_key: PADOMargin20261216
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/manifest.json"
raw_sha256: "faeaf80150992ddf81dfe76507dfad3e75b8e17e1320f37abefbce45b159ca2c"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-alignment-20261215-source, guo-2022-low-spin-wobbling-187au, lv-2022-evidence-against-wobbling-135pr, pado-endcap-20261215-source]
tags: [pado, injection, profile, INGA]
---

# 低自旋解析消元与窗外距离

## Bibliographic Record

[四页报告](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/report.pdf) · [原始样本终版表](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/results.csv) · [复算说明](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/README.md)

## Scope and Reading Depth

承接 [[pado-coupled-20261216-source]]、[[pado-null-20261215-source]] 和 [[pado-bent-20261216-source]]。固定原角组与独立高斯对称误差。对共同分母名义模型同时考虑两种符号与两种主导多极。原始读数见 [[lv-2022-evidence-against-wobbling-135pr]] 和 [[guo-2022-low-spin-wobbling-187au]]。实际门响应的差异见前期核验。

## Summary

初态自旋 3/2 只占据两组绝对磁子态。对共同分母且角对比不退化的几何，取重标度偏振和角比偏差的可逆线性组合，得到与 $1+k\delta^2$ 和 $\delta$ 成同一正比例的两项。比例含取向，二者联立可消去它。系数随末态 1/2、3/2、5/2 分别为负一、零、25/7。升阶两根若同时物理可行，同号且乘积 7/25。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| MA-1 | 符号推导及原 196 个低自旋和新增 192 个升阶中心核验。 | mathematical-result | exact angular reduction | [公式](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/angular.py) · [核查](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/analytic.json) |
| MA-2 | 原注入 330 项单根，其中 220 项距精度窗外响应不足 0.7 个标准误。另有 134 项双根。 | model-result | polynomial enclosure | [全表](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/results.csv) · [全域计算](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/margin.py) |
| MA-3 | 折叠序列采用双侧转角分配后 86/464、24/80、4/14。冻结后升阶 8/192，原为 3/192。六个改善例均负号。 | model-result | separated replay | [新样本](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/fresh.json) · [微扰](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/check.json) |

## Competing Interpretations and Limitations

原始样本参与设计，新样本共用名义响应。原升阶 H203 单点改善不证明通用性。真实角组及门条件仍有限制，十条控制线按原表强度复核。新的解析公式仅适用于初态 3/2。距离不等于覆盖或普适精度上限。尚须解释正号偏弱和高自旋四阶项。

## Extracted Pages

[折叠](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/figure.pdf) · [新样本](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/check.pdf) · [单点入口](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/folded.py) · [纯线](../../raw/writing/pado/20261201-research/response-profile-study/pado-margin-20261216/pure.json)
