---
type: source
title: "Schima、Hoppes 与 Hirshfeld 1979 年的在线 γ 谱峰面积评估方法"
aliases: [CONF-780421 peak-area method, Schima Hoppes Hirshfeld 1979]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: conference-proceedings-catalog-record
reading_depth: skimmed
title_original: "An accurate on-line method for the evaluation of peak areas in pulse-height-analyzer data"
authors: ["F. J. Schima", "D. D. Hoppes", "A. T. Hirshfeld"]
journal: "DOE Symposium Series 49 / CONF-780421"
year: 1979
pages: "177–184"
citation_key: schima_hoppes_1979_peak_area_method
canonical_source: "NBS SP 305 Supplement 12, catalog entry 19132"
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "NBS SP 305 Supplement 12 第 189 页 PDF、印刷第 177 页的 CONF-780421 目录记录。"
raw_file: raw/papers/gpt/query/20261219-kr82-698-check/NBS-SP305-Suppl12-1980.pdf
raw_sha256: f9b9cd2359ba9df4542e99a184793fd62ce600a896aefca95ee9ded7d244bad9
manifest_file: raw/papers/gpt/query/20261219-kr82-698-check/manifest.json
manifest_sha256: 483ef294bf6a75db815e4ef081dab6aaa7be5be5eb4d8ec5fb42fc3143f47559
raw_storage_status: archived-local
archive_required: true
nuclei: [82Rb, 82Kr]
methods: [online peak-area evaluation, pulse-height analysis]
observables: [gamma-ray peak area, peak overlap]
tags: [82rb, 82kr, peak-area, gamma-spectroscopy, method-lineage]
---

# 这篇方法记录能否恢复 Hoppes 的 697–698 keV 峰拟合？

## Bibliographic Record

NBS SP 305 Supplement 12 的目录第 189 页、印刷第 177 页记录了 Schima、Hoppes 和 Hirshfeld 的 CONF-780421 论文，题名为 *An accurate on-line method for the evaluation of peak areas in pulse-height-analyzer data*。

## Summary

该方法论文属于 Hoppes 1987 的方法谱系。目录记录表明其目标是在线脉冲高度分析中的峰面积评估，但当前取得物是 NBS 目录条目，不含 1978 年会议论文全文、697–698 keV 原始通道谱、拟合参数或协方差。

## 2026-12-20 NBS catalog text audit

本地 NBS SP 305 Supplement 12 的条目 19132 不只给出题名和页码，还保存了该会议论文的摘要性方法描述。它直接写明：

- 峰搜索采用二阶差分方法。
- 峰区先做线性本底校正。
- 在近高斯峰区拟合归一高斯函数。
- 用拟合得到的峰位和宽度定义一致的峰面积求和窗。

这些内容来自本地 NBS 目录 PDF 第 189 页、印刷第 177 页。它们收紧了 Hoppes 的方法谱系，说明“积分窗”可能由拟合峰位和宽度共同决定。目录仍没有给出 ⁸²Rb 698 keV 局部谱、实际峰窗、双峰拟合、拟合参数或协方差，也没有说明该方法是否用于 696.9/698.3 keV 区域。

## Scope and Reading Depth

Covered scope 为 NBS SP 305 Supplement 12 PDF 第 189 页、印刷第 177 页的条目 19132，以及其对 CONF-780421、论文题名和页码的记录。未取得会议论文全文。

## Key Results

| ID | claim_kind | evidence_level | locator | direct result |
| --- | --- | --- | --- | --- |
| SCH79-1 | bibliographic-fact | direct | NBS SP 305 Supplement 12 PDF p. 189, printed p. 177, entry 19132 | 该方法论文记录了在线峰面积评估和脉冲高度分析方法。 |
| SCH79-2 | methodological-boundary | indirect | 同一目录条目 | 方法谱系可以解释 Hoppes 采用峰面积处理，但不能证明 1985 年 697–698 keV 区域采用了何种积分窗或双峰模型。 |

## Competing Interpretations and Limitations

Hoppes 1987 表 6 仍可能来自单峰拟合、合峰积分或已分峰的 698.37 keV 分量。方法论文题名本身不能裁决这些具体实现。

## Knowledge Impact and Learning Decision

[[hoppes-1987-82rb-photon-window]] 的访问边界得到收紧。下一步仍需原始会议论文全文、表 6 影像或 1985 年 697–698 keV 通道谱。

## Extracted Pages

NBS SP 305 Supplement 12 PDF p. 189，印刷 p. 177，entry 19132。
