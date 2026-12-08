---
type: source
title: "单点 P–ADO 的纯 E2 尾部、局部定量反演与共用规则"
title_original: "一个 P–ADO 点能把混合比定到多准"
aliases: [PADO signed confidence tails, pure E2 precision bounds]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "Wiki P–ADO signed-tail precision and original observations, 2026-12-09"
year: 2026
citation_key: PADOSignedTails20261209
raw_file: "raw/writing/pado/20261201-research/tail-study/manifest.json"
raw_sha256: "32645ad21caad94d3c0fd4d906900a134fb0d5efcbb5788aa915de8ab9cedd36"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-uniform-rule-20261209-source, pado-fitted-center-20261209-source, pado-single-point-20261202-source, dufour-1997-impossibility-unbounded-confidence-sets, biswas-2026-o6-like-80se-polarization-mixing, pado-pr-au-acquisition-20261209-source]
tags: [pado, signed-mixing-ratio, confidence-set, identifiability]
---

# 单点 P–ADO 的纯 E2 尾部、局部定量反演与共用规则

## Summary

原角组 $125^\circ/90^\circ$ 有局部正则的有限反号同点，也存在有限混合态与纯 E2 的精确同点。一维全域覆盖本身可强迫带符号的半轴出现无限集合长度。基于全取向响应的定向矩形及对角条件在固定原数据上实际求得若干窄区间。原点能窄报、全域覆盖和原误差下重复精度分别核验。原全套仍未通过。

## Bibliographic Record

2026 年 12 月 9 日工作档，含每条跃迁的原观测和误差身份、LaTeX 中文报告及期刊稿、独立光子螺旋度与矩分解复算、定向构造及连续覆盖证书。

## Scope and Reading Depth

仅用原 $P,R_{\mathrm{ADO}}$ 和原单线响应，完整轴对称离散高斯取向域。冻结 40 个注入、三核 14 条名义混合拟合及 11 条纯多极或缺项。独立复核确认原 O09 和 O10 的每对有限反号根。实验数据的相关性和逐门响应有明确证据缺口。

## Key Results

| ID | 证据 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PST-1 | 原 $+5$ 与约 $-0.464358$ 的两根同观测，在共同误差律下同时覆盖两数的概率下界为 36.5378%。另一有限负态 $(-3.196256565,0.30)$ 与纯 E2 精确同点。有限支非奇异，因而可延拓到与任意大有限正比值的等观测，单值估计的最坏绝对误差风险无穷。 | model-result | direct | `independent-audit/results.json` 的 `finite_aliases`、`pole_crossings_at_original_geometries`，`independent-audit/review.md` |
| PST-2 | 统一一维覆盖且共用零相关高斯时，原 $125^\circ/90^\circ$ 高误差 $-5$ 注入的任一指定符号半轴无限长度概率至少 66.7795%，两侧同时至少 34.9927%。若同一规则对所有正态边缘耦合覆盖，则任一原联合律的对应下界为 66.5829% 和 34.8518%。 | model-result | direct | `pure-limit/limits.json` 的 `O02_P20`，报告纯 E2 极限节 |
| PST-3 | 定向矩形对角投影的固定规则在已知零相关高斯模型下有至少 68.2736% 的一维覆盖。原点有三项注入及 Se 783.5、671.8 keV 的两项名义实验拟合满足宽度。原 N06/P20 给 $[0.04854,0.12943]$，这条定向规则的严格重复精度上界为 57.0559%。 | model-result | direct | `rectangle/results.json`、`rectangle/union-witness.json` |
| PST-4 | 每组共用一条确定性规则并对全域校准，在已知零相关时 N06/P10、N06/P20 的严格重复概率分别至少为 86.5773%、75.7671%。规则开发读取该组注入表，冻结运行只读取一个原点。 | model-result | direct | `common-rule/N_P10-lower.json`、`common-rule/N_P20-lower.json` |
| PST-5 | 以全部原边缘标准差不变重算，Se 671.8 的右幅值误差在 $\rho=+0.25$ 达 0.10628，Se 783.5 在测试的 $\rho=+0.75$ 也失去严格精度。实测条目的精度与真实联合误差和门下响应有关。 | model-result | direct | `rectangle/results.json` 中两线的 `known_correlation_sensitivity_same_frozen_marginals`，Biswas 2026 补充表 I |

| PST-6 | 既有 O09 合成计数机制允许支间共享份额不同。原高误差一阶目标下，任意合法分流的等权两态正确率上界为 64.7521%，具有竞争态覆盖时固定窄窗上界为 61.2352%。 | model-result | direct | `count-law/README.md`、`count-law/results.json` 的 P20 |

## Competing Interpretations and Limitations

带符号实数轴上的尾部证明只用有限比值的覆盖。普遍无界的风险结论以共用采样律为条件。有限最大幅值、改报 $\arctan\delta$ 或额外采样信息会改变问题。定向规则对角约束在本轮开发回放中加入，原点结果是条件区间。逐次达标证书与原点宽度各自核验。共同规则的可达证书采用注入设计，不能视为盲编译或实验验证。实际测量外推仍要核对同门响应与联合误差。

## Extracted Pages

[研究报告](../../raw/writing/pado/20261201-research/tail-study/report.pdf) · [中文期刊稿](../../raw/writing/pado/20261201-research/tail-study/paper.pdf) · [逐例验收](../../raw/writing/pado/20261201-research/tail-study/acceptance-matrix.json) · [输入与复算](../../raw/writing/pado/20261201-research/tail-study/README.md)
