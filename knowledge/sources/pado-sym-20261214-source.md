---
type: source
title: "P–ADO 未知误差依赖下的对称凸检验与镨舍入界"
title_original: "Centered tests and the price of rounding for signed mixing ratios with unknown dependence"
aliases: [PADO symmetric core]
created: 2026-12-14
updated: 2026-12-14
status: active
review_status: unreviewed
source_type: reproducible-local-research
reading_depth: read
canonical_source: "Pr 813.2 fixed rectangle limit and comparison of marginal tests, 2026-12-14"
year: 2026
citation_key: PADOMarginalSym20261214
raw_file: "raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/manifest.json"
raw_sha256: "aa431587cfac73c662f3a3fbcf6632229954b27305379cf7eca601a9b1b51ffd"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-split-20261214-source, pado-real-arcs-20261214-source, pado-fixed-sort-precision-20261213-source]
tags: [pado, confidence, correlation, rounding]
---

# P–ADO 未知误差依赖下的对称凸检验与镨舍入界

## Bibliographic Record

[四页附录](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/appendix.pdf) · [原始材料与复算条件](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/README.md) · [Pr 原点输出](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/readout.py)

## Scope and Reading Depth

原 80 个理论中心、14 条名义混合及 6 个门响应对照。另按 [[pado-split-20261214-source]] 中 796.4 门的三维分母拆分候选复核 Pr 813.2。真实取向比 0 至 1，幅比角绝对值不超过 89 度，保留边界。

## Summary

接受域对理论均值中心对称且凸时，正负完全相关的误差线段强制保留半宽 1.000021713 的白化方框。此下限针对逐物理态的接受域，不等同于可移动的置信范围。固定半宽矩形与逐态选向规则对照。对已知读数设计的切换须冻结后单独使用。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| SY-1 | Pr 候选族排除所有等份或 E2 侧状态时，要求轴向矩形本身有最坏边缘覆盖，最大值夹在精确点 71.1898% 至 71.1931%、整格 68.0494% 至 68.0557%。 | mathematical-result | 15001 competing means and Bernstein elimination | [界与内外包](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/split.json) |
| SY-2 | 按理论角比切换半宽，印刷格外包 [−0.77470,−0.21288]。正态边缘任意耦合下逐态覆盖至少 68.3191%，仍达不到原两侧 0.10。 | model-result | interval inversion and sign checks | [存在性与回代](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/audit.json) |
| SY-3 | 在原 80 档理论中心上，若接受域中心对称且凸，统一承受未知相关，逐点单独优化宽度可行 16 档。均分规则实际入窗 3 档，弦向规则 4 档。 | model-result | inner and outer projections | [三核与注入表](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/assessment.json) |

## Competing Interpretations and Limitations

联合律要求和对称性都比原独立高斯验收更受限。不能用 16 对照先前 17 档得出重复成功率下降的结论。弦向规则会让硒与金的部分远端解重新进入。实际分选响应未由本轮确定。

## Extracted Pages

[角比切换](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/split.py) · [方向矩形](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/directed.py) · [图](../../raw/writing/pado/20261201-research/response-profile-study/pado-sym-20261214/comparison.png)
