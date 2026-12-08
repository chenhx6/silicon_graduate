---
type: source
title: "单点 P–ADO 的连续剖面校准与原谱线精度界"
title_original: "Continuous P–ADO test inversion and original-line precision limits"
aliases: [PADO certified profile belt, Se 783.5 14.6 percent, Au 462 gate monitor]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO original-input response compilation, independent precision bounds and gate diagnostics"
year: 2026
citation_key: PADOContinuousProfile20261209
raw_file: "raw/writing/pado/20261201-research/profile-cert-study/manifest.json"
raw_sha256: "989138c1dfd8ce4b0852eb83d9a5310fdf87387cdf02f9f9526126d9909e4026"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-signed-tails-20261209-source, pado-se783-fitted-center-20261209-source, biswas-2026-o6-like-80se-polarization-mixing, pado-pr-au-acquisition-20261209-source, pado-uniform-rule-20261209-source]
tags: [pado, response-certification, confidence-set, nuclear-alignment]
---

# 单点 P–ADO 的连续剖面校准与原谱线精度界

## Summary

冻结原观测、角组、误差后，将近似剖面排序与面积校准分开。36 张接受表覆盖全部物理混合比和离散高斯取向。原 40 注入与三核 14 条名义混合输入全部回放，另记录 11 条缺项或纯多极角色。Se 783.5 在既知原点的校准规则中达到 14.6% 半宽，12.86% 半窗有独立功效反例。原全套尚未通过。

## Bibliographic Record

2026 年 12 月 9 日研究续轮。包括冻结原输入、发布前试验、对假设点连续区间校准、四种观测误差耦合重放、独立竞争态证明及原谱图响应核验。

## Scope and Reading Depth

只用同一线原 $P$ 与 $R_{\mathrm{ADO}}$。构造各自已知零相关和任意两条正态边缘依赖的逐幅值检验；均纳入自由取向、原几何和纯 E2。实验行以名义已刊模型为条件。Se 和 Au 校准灵敏度用途为检验实际响应，控制线与门对比不进入混合比点估计。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PCC-1 | 36 张表先由自旋、角组和原误差冻结。两种误差口径的 68.27% 一维覆盖由连续域和原误差概率控制。闭观测格保留全部可认证精确原像。 | model-result | direct | `belt.py` 风险校准、`accepted/lock.json`、`summary.json` |
| PCC-2 | 统一剖面表在已知零相关时原点宽度通过 5 行，任意正态边缘依赖版为 0 行。N06 两档的零相关严格重复为 1591/2048 与 930/2048。Se 783.5 keV 为 1487/2048，名义精度。 | model-result | direct | `accepted/replay.json`，原方案锁定后数值重拟合 |
| PCC-3 | Se 783.5 以 14.6% 同时限制预设窗、逐次全域拟合中心两侧时，随机化窄报的全域覆盖下界 68.2749%，最坏联合重复下界 69.7655%。原点确定报 $[-1.80218,-1.35967]$。 | model-result | direct | `attainability/results.json` 的 `rule`，`attainability/optimize.py` |
| PCC-4 | 原 Se 783.5 的 12.86% 半窗在共同完全反相关误差下，单靠全域覆盖就给重复成功概率至多 68.2613%。两竞争态的实际离散高斯取向均有限。 | model-result | direct | `stat/results.json` 中 `.1286`，独立区间对偶证明 |
| PCC-5 | 原 Se 783.5 对偏振不对称归一较敏感，671.8 对环比归一较敏感。对 Au，原 356/400 keV 同角峰比从宽门到窄门的双比，在声明的读图范围内至少达到约 1.355、1.399。 | our-inference | direct | Se 原刊 SI 式 (2)–(6)，`sensitivity/results.json`；Guo 原补充图 1(h,i) 及 `experiment/au-gate-monitor.json` |

## Competing Interpretations and Limitations

通用接受表的保守功效与单线预定动作的局部可达性有不同适用域。完全反相关是允许的最坏共同误差律。非奇异近邻另有验证。原注入 O09 的反号精确同点在共享噪声下不消失。Se 的响应压力测试与 Au 读图双比只核查明确假设。公开来源仍缺真正逐线的共同门响应和协方差。原全套不通过；稿件作者身份、单位、支持与声明由真实作者完成，文稿作为修订版保留。

## Extracted Pages

[中文研究报告](../../raw/writing/pado/20261201-research/profile-cert-study/report.pdf) · [中文期刊稿](../../raw/writing/pado/20261201-research/profile-cert-study/paper.pdf) · [全部逐例回放](../../raw/writing/pado/20261201-research/profile-cert-study/accepted/replay.json)
