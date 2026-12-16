---
type: source
title: ²¹⁰Ra 的 ENSDF α 能量与半衰期评价版本
aliases: [Ra-210 alpha energy, Ra-210 3.9 s]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: evaluated-data
reading_depth: read
title_original: 210 Ra alpha decay and 210 Ra Adopted Levels, Gammas
year: 2025
canonical_source: Kondev, NDS 201, 346 (2025) and Basunia, NDS 121, 561 (2014)
citation_key: Kondev2025NDS206
raw_file: raw/papers/gpt/query/20261203-li-course-ra210/ensdf-a206-ra210-alpha-2025.pdf
raw_sha256: 667ba0c838bcf3b3f058392a1566dd7239cf6fd493cf12652b4a7a795dae3ee7
raw_storage_status: archived-local
archive_required: true
tags: [ra210, ensdf, alpha-decay, half-life]
---

# ²¹⁰Ra 的 ENSDF α 能量与半衰期评价版本

## Bibliographic Record

F. G. Kondev 的 A=206 评价，*Nuclear Data Sheets* **201**, 346 (2025)，[²¹⁰Ra α 衰变记录](../../raw/papers/gpt/query/20261203-li-course-ra210/ensdf-a206-ra210-alpha-2025.pdf)。版本对照为 M. Shamsuzzoha Basunia 的 A=210 评价，*Nuclear Data Sheets* **121**, 561 (2014)，[²¹⁰Ra Adopted Levels, Gammas](../../raw/papers/gpt/query/20261203-li-course-ra210/ensdf-a210-ra210-adopted-2014.pdf)。两原件见[归档清单](../../raw/papers/gpt/query/20261203-li-course-ra210/manifest.json)。

## Scope and Reading Depth

核对评价版本、母核基态半衰期、α 能量与衰变 Q 值、强线和弱支。用于 [[li-zhihuan-ra210-spatial-gates-20261203]] 的能区和模拟真值。

## Summary

2025 年 A=206 评价的母核半衰期为 3.9(1) s，通向 ²⁰⁶Rn 基态的强 α 线为 7014(4) keV，$Q_\alpha$ 为 7151(3) keV。课程的 α 能谱选门用测得的 α 粒子能量。2014 年 A=210 Adopted Levels 表用 3.7(2) s，随引用和评价版本保留。

## Key Results

| 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 3.9(1) s 的 2025 评价合并 2008Ha12、1967Va22、1968Lo15 | evaluated-result | direct | 2025 原件 PDF 第 1 页，Parent 与半衰期注释 |
| 2014 评价为 3.7(2) s，平均 1967Va22 与 1968Lo15 | evaluated-result | direct | 2014 原件 PDF 第 1 页，0.0 keV 行 |
| 基态 α 7014(4) keV，$Q_\alpha=7151(3)$ keV；通向 575.30 keV 态的弱支约 0.03% | evaluated-result | direct | 2025 原件 PDF 第 1 页，Parent、α radiations |

## Extracted Pages

2025 记录第 1 页给出文献截点 2025 年 1 月 21 日、母核行、两条 α 线、对应 ²⁰⁶Rn 能级及原实验方法概述。2014 记录第 1 页的基态行给定旧半衰期及其引用。

## Competing Interpretations and Limitations

两次评价共享 1967Va22 和 1968Lo15 的数据，版本差异不能作为两个独立测量。采用值用于模拟注入和选门定位。课程样本的纯度、伴随核素和实际活时间仍要按该次采集独立核验。弱 α–γ 支可为独立辨识提供思路，但需要另外核对有效效率和统计量。
