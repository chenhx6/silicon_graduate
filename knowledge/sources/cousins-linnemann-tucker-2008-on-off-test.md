---
type: source
title: Cousins、Linnemann 与 Tucker 的 on/off 条件二项检验
aliases: [Cousins exact on-off test, conditional binomial]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: journal-article
reading_depth: read
title_original: Evaluation of three methods for calculating statistical significance when incorporating a systematic uncertainty into a test of the background-only hypothesis for a Poisson process
year: 2008
canonical_source: Cousins et al., Nuclear Instruments and Methods in Physics Research A 595, 480–501 (2008)
citation_key: CousinsLinnemannTucker2008
doi: 10.1016/j.nima.2008.07.086
raw_file: raw/papers/gpt/query/20261203-li-course-sparse-inference/cousins-linnemann-tucker-on-off.pdf
raw_sha256: a5b51117114b5dbd68a8d06f93d0223730c9fbcb2de84505e45b6500a3b741db
raw_storage_status: archived-local
archive_required: true
tags: [poisson, conditional-binomial, sideband, hypothesis-test]
journal: "Nuclear Instruments and Methods in Physics Research Section A: Accelerators, Spectrometers, Detectors and Associated Equipment"
volume: "595"
pages: "480--501"
authors: ["Robert D. Cousins", "James T. Linnemann", "Jordan Tucker"]
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "原件或来源页的题名与出版标识相符。作者表和卷页按 Crossref DOI 记录补齐。"
---

# Cousins、Linnemann 与 Tucker 的 on/off 条件二项检验

## Bibliographic Record

R. D. Cousins、J. T. Linnemann、J. Tucker，*Nuclear Instruments and Methods in Physics Research A* **595**, 480–501 (2008)，DOI `10.1016/j.nima.2008.07.086`。核读 [arXiv `physics/0702156v4` 原件](../../raw/papers/gpt/query/20261203-li-course-sparse-inference/cousins-linnemann-tucker-on-off.pdf)。

## Scope and Reading Depth

从原文 §2.1、§3 到 §5、§10，核对零信号假设、条件概率和多方法适用范围。与 [[li-zhihuan-sparse-count-inference-20261203]] 的发现检验对照。

## Summary

独立 on/off 计数在零信号下给定总计数后，on 的条件概率为二项分布，成功率由已知背景曝光比确定。用单侧尾确定发现检验的假阳性率。

## Key Results

| 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 双泊松的联合概率可分解为总数的泊松项和 on 计数的条件二项项 | model-derivation | direct | PDF 第 6 页，式 (9)–(12) |
| 单侧零信号检验对 $p=1/(1+\tau)$ 的二项分布取从实测 on 到总数的尾部 | statistical-method | direct | PDF 第 7 页，式 (13)–(14) |
| 离散计数造成保守性。作者另比较剖面方法及配置变化 | model-validation | direct | PDF 第 11 页起 §5，第 21 页 §10 |

## Extracted Pages

第 4–5 页描述 on/off 及其假设。第 6–7 页推导条件分布和尾概率。第 11 页起讨论剖面，第 21 页为结论。

## Competing Interpretations and Limitations

条件化消去整体未知本底率，仍需已知相对曝光和独立计数。条件尾回答给定总数的零信号检验。绝对信号产额区间需要保有总计数对规模的信息。滑窗择优、侧窗率漂移或共享事例可改变假阳性，需按完整流程查验。
