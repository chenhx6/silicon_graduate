---
type: source
title: "Youngblood et al. 2004 - Isoscalar E0-E3 strength in 116Sn, 144Sm, 154Sm, and 208Pb"
aliases: [Youngblood 2004 ISGMR deformation splitting, ISGMR splitting in 154Sm, YOU04]
created: 2026-10-30
updated: 2026-11-22
status: active
review_status: unreviewed
source_type: journal-article
reading_depth: deep-read
title_original: "Isoscalar E0-E3 strength in 116Sn, 144Sm, 154Sm, and 208Pb"
authors: [D. H. Youngblood, Y.-W. Lui, H. L. Clark, B. John, Y. Tokimoto, X. Chen]
journal: Physical Review C
year: 2004
volume: 69
issue: 3
pages: "034315"
doi: "10.1103/PhysRevC.69.034315"
canonical_source: "https://doi.org/10.1103/PhysRevC.69.034315"
citation_key: youngblood2004isgmr
raw_file: "raw/papers/gpt/learning-daily/20261031-OPEN-RESEARCH-source-recovery/PhysRevC.69.034315.pdf"
raw_sha256: 86875ded113c8f52a0d01635d214dd843f8c8cf8035dfa582cfeeb1845b18042
archive_required: true
nuclei: [144sm, 154sm, 116sn, 208pb]
reactions: ["inelastic alpha scattering @ 240 MeV"]
experiments: [Texas-A-and-M-MDM-spectrometer]
models: [DWBA-multipole-decomposition, RPA-compressional, macroscopic-fluid]
observables: [E0-EWSR-fraction, ISGMR-centroid-energy, ISGMR-splitting, ISGQR-strength]
methods: [small-angle-inelastic-alpha-scattering, multipole-decomposition-analysis]
tags: [giant-monopole-resonance, deformation-splitting, incompressibility, 144Sm, 154Sm, 208Pb, Day27]
---

# Isoscalar E0-E3 strength in `116Sn`, `144Sm`, `154Sm`, and `208Pb`

## Bibliographic Record

PRC 69, 034315 (2004), DOI `10.1103/PhysRevC.69.034315`.

## Scope and Reading Depth

核定 14 页刊版。PDF1–4 为实验和多极分解，PDF5–8 为强度与连续背景比较，PDF9–12 为表列结果和理论比较，PDF13–14 为结论及书目。实验以 240 MeV α 粒子在含 0° 的小角范围发生非弹性散射，覆盖激发能 10–55 MeV。多极强度由按能量切片的角分布和 DWBA 响应导出。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | needs_review |
|---|---|---|---|---|---|
| YOU04-1 | 本文 Table II 的 `144Sm` GMR 得到 \(m_1/m_0=15.40(30)\) MeV，EWSR 为 \(92(12)\%\)。表中其余栏包含旧分析和大阪实验，误差与方法各自保留。 | experiment-derived | source-reported | PDF9，Table II | false |
| YOU04-2 | `154Sm` 的两个 GMR 高斯分量位于 11.05(5)、15.17(5) MeV，分别占 EWSR 的 32(2)% 和 80(5)%。表注说明高斯拟合的这些误差未含系统误差。 | experiment-derived | source-reported | PDF11 Table VI，PDF12 Fig. 13 | false |
| YOU04-3 | Fig. 13 并列分解出的 E0/E2 强度、双高斯拟合和形变相关理论曲线。图中低能 E0 分量和四极响应提供比较形变耦合的依据。 | author-interpretation | source-reported | PDF11–12，Fig. 13 与讨论 | false |
| YOU04-4 | PDF9 对比基于 Gogny 相互作用的核物质不可压缩性推断和相对论模型计算。有限核强度的提取及用其约束核物质参数依赖不同的分析层级。 | evidence-boundary | source-reported | PDF9 Sec. IV | false |

## Summary

本稿将散射截面的多极分解用于比较四种核素的等标强度。`154Sm` 校正后的 E0 分布用两个高斯分量表述。能量、EWSR 份额、形变解释和核物质参数应分别使用各自表项或模型出处。

## Competing Interpretations and Limitations

- 较早的 Sn、Sm、Pb 结果与本文存在采集重合。PDF9 明确指出多数为同数据重分析。
- ISGDR 等标偶极分布对连续背景敏感。形变核能谱向核物质参数的迁移需要明确模型，正文未给固定形变阈值或通用修正量。

## Extracted Pages

- PDF9 Table II：三核的 GMR 力矩、EWSR 与早期结果比较。
- PDF11 Table VI、PDF12 Fig. 13：`154Sm` 拟合、误差及形变计算比较。

## 后续研究笔记（暂定推理）

- [[isgmr-deformation-splitting-and-incompressibility-inapplicability|巨单极共振（ISGMR）形变劈裂与核不可压缩系数提取模型不适用性：长椭核L=0与L=2 K=0强混合机制]]
