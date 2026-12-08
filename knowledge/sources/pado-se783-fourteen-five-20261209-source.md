---
type: source
title: "⁸⁰Se 783.5 keV 原输入的 14.5% 逐次幅值精度"
title_original: "Se 783.5 14.5% strict nominal fitted-width certificate"
aliases: [Se 783.5 14.5 percent, PADO Se half-width continuation]
created: 2026-12-09
updated: 2026-12-09
status: active
review_status: unreviewed
source_type: research-code-and-data
reading_depth: read
canonical_source: "P–ADO original 80Se nominal precision continuation"
year: 2026
citation_key: PADOSe783FourteenFive20261209
raw_file: "raw/writing/pado/20261201-research/se783-14p5-extension/manifest.json"
raw_sha256: "0ca5eeaf1b98f537b264e4aa6ec6f36f97c09be1c765330a66f230d70ac8fd5d"
raw_storage_status: archived-local
archive_required: true
evidence_sources: [pado-continuous-profile-20261209-source, pado-se783-fitted-center-20261209-source]
tags: [pado, mixing-ratio, confidence-set]
---

# ⁸⁰Se 783.5 keV 原输入的 14.5% 逐次幅值精度

## Summary

保持原 $P=0.18(3)$、$R_{\mathrm{ADO}}=0.46(3)$ 和原角组，逐次重新拟合的全局中心两侧与预定名义真值窗同时收紧至 14.5%。对任意正态边缘依赖仍得到约 68.27% 的覆盖和超过门槛的严格重复概率。这是单条名义线的设计。

## Bibliographic Record

2026 年 12 月 9 日的分支继续计算。与已审报告中的 14.6% 规则存在继承关系，校准与重复积分重新做了连续验证。原观测输入来自 Biswas 等表 1 和补充表 I。

## Scope and Reading Depth

名义角比及偏振同分母响应，保留全离散高斯取向域、抗任意正态边缘依赖及两幅值参数图。名义中心采用对角标准化最小二乘。覆盖为全取向，重复率只针对该名义拟合态。

## Key Results

| ID | 内容 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- | --- |
| PCP-145 | 原中心 $-1.58645$，原点窄报概率为 1，区间 $[-1.80059,-1.36126]$。覆盖下界 68.2711%，严格重复下界 68.7190%。两端保留全部精确根及逐次全域拟合宽度限制。 | model-result | direct | `results.json` 的 `rule`，`verify.py` |

## Competing Interpretations and Limitations

更窄的有限提案未获得通过，原 12.86% 的上界证据仍排除该相对半宽和以下。专题使用已知原点设计，未替代三核真实逐线响应及完整注入要求。实际应用仍取决于同门矩阵、校准及原误差解释。

## Extracted Pages

[精度算例与复算入口](../../raw/writing/pado/20261201-research/se783-14p5-extension/README.md) · [连续证书](../../raw/writing/pado/20261201-research/se783-14p5-extension/results.json)
