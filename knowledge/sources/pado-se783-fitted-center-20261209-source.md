---
type: source
title: "⁸⁰Se 783.5 keV 原单点的逐次拟合中心精度"
title_original: "Se783.5 continuous fitted-center precision under arbitrary normal-marginal dependence"
aliases: [Se783 PADO centered confidence, Se783.5 strict repeat precision]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO mathematical and nominal 80Se 783.5-keV moving report"
year: 2026
citation_key: PADOSe783Centered20261209
raw_file: "raw/writing/pado/20261201-research/se783-fit-study/manifest.json"
raw_sha256: "460103a425d50cff812b1e6bc16eeb238780dc24cffe686cce0c67333916ba9c"
raw_storage_status: archived-local
archive_required: true
precision_extension_file: "raw/writing/pado/20261201-research/se783-fit-study/fifteen-percent/manifest.json"
precision_extension_sha256: "5dcbeb9e9c646d14d963c5abec2d256028cf756f25e130418b7f2f90526e8b26"
evidence_sources: [biswas-2026-o6-like-80se-polarization-mixing, pado-signed-tails-20261209-source, pado-branch-coupling-20261208-source]
tags: [pado, mixing-ratio, nuclear-alignment, arbitrary-dependence]
---

# ⁸⁰Se 783.5 keV 原单点的逐次拟合中心精度

## Summary

名义条件下原 783.5 keV 单点支持负的定量混合比，且重复观测中可以经常同时满足原精度窗、逐次全域拟合中心的两侧宽度和全精确根保留。结果覆盖所有原正态边缘依赖。两项已刊误差保持不变，仪器响应仍以已刊名义输运为条件。

## Bibliographic Record

2026 年 12 月 9 日续研。原刊 Biswas 2026 表 1 和补充表 I，输出包含闭格全部中心的区间外包络、冻结束后单点入口和覆盖、严格功效复算。

## Scope and Reading Depth

只使用同一 2⁺→2⁺ 跃迁的 $P=0.18(3)$ 与 $R_\theta=0.46(3)$，名义偏振角 90°，角比 157°/90°。全离散高斯取向，中心从对角标准化残差全域拟合，误差校准允许任意依赖。功效以该物理模型在原读数的拟合态重复计算，使用先前独立振幅的均值外包络。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PCS-1 | 原点中心 $-1.586446$，条件区间 $[-1.88785,-1.27400]$，两侧宽度约 $0.3014$ 与 $0.3124$。 | model-result | direct | `certificate.json` 的 `original_point_interval`、`reference`，Biswas 2026 表 1 |
| PCS-2 | 68.2882% 全域覆盖下界与 88.6474% 最坏严格重复下界同时成立。功效合取含名义真值、原幅值窗、对逐次全部拟合中心的两侧宽度及逐次保根。 | model-result | direct | `certificate.json` 的 `full_domain_coverage_lower`、`worst_normal_marginal_dependence_power_lower`、`risk_proof_details` |
| PCS-3 | 双图册及取向紧化端均检验。1,836 个闭活动格中的所有全域拟合中心均允许有符号窄报，余区为全物理域。正态边缘用输运对偶的连续积分证明最坏功效，无需输入相关系数。 | model-result | direct | `geometry.json`；整数对偶见 `certificate.json` |
| PCS-4 | 同时收紧预设幅值窗和逐次拟合中心两侧至 15%。重校准的条件覆盖至少 68.2802%，重复严格精度至少 68.5127%。原点区间 $[-1.80852,-1.35333]$。 | model-result | direct | `fifteen-percent/certificate.json` 和单点回放 |

## Competing Interpretations and Limitations

针对这个已知点设计，仍需用真实同门响应、分析本领与事件关联检查物理解释。条件覆盖与重复功效只约束本名义模型，不能转移到其它谱线。旧定向区间的协方差敏感性针对另一构造，此处用已刊边缘进行新校准。斜率与中心以全局对角评分定义，若实际协方差另作新设定，须重新校验相应中心。

## Extracted Pages

[方法和接口](../../raw/writing/pado/20261201-research/se783-fit-study/README.md) · [20% 数值证书](../../raw/writing/pado/20261201-research/se783-fit-study/certificate.json) · [15% 加严复算](../../raw/writing/pado/20261201-research/se783-fit-study/fifteen-percent/README.md)
