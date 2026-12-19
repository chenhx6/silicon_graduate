---
type: source
title: "Pibida 等 2009 年 ⁸²Sr 半衰期测量中的 HPGe 776.517 keV 监测"
aliases: [Pibida 2009 Sr-82 half-life, 82Sr HPGe monitoring]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: journal-article
reading_depth: read
title_original: "Measurements of the 82Sr half-life"
authors: ["L. S. Pibida", "R. Fitzgerald", "M. Unterweger", "M. M. Hammond", "D. Golas"]
journal: "Applied Radiation and Isotopes"
year: 2009
volume: 67
pages: "636–640"
doi: "10.1016/j.apradiso.2008.11.017"
canonical_source: "doi:10.1016/j.apradiso.2008.11.017"
citation_key: pibida_2009_sr82_half_life
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "NIST 正式托管 PDF 首页题名、五位作者、期刊、卷页和 DOI。"
raw_file: raw/papers/gpt/query/20261219-kr82-698-check/pibida-2009-sr82-half-life.pdf
raw_sha256: 8e1231525786be0029d5a003c24b3a0c792f3a0f60a2e79f9f741b149d29c727
manifest_file: raw/papers/gpt/query/20261219-kr82-698-check/manifest.json
manifest_sha256: 483ef294bf6a75db815e4ef081dab6aaa7be5be5eb4d8ec5fb42fc3143f47559
raw_storage_status: archived-local
archive_required: true
nuclei: [82Sr, 82Rb]
experiments: [NIST]
methods: [gamma spectroscopy, pressurized ionization chamber]
observables: [half-life, absolute gamma monitoring]
tags: [82sr, 82rb, nist, hpge, normalization]
---

## Bibliographic Record

Pibida 等 2009 年 ⁸²Sr 半衰期测量中的 HPGe 776.517 keV 监测。原件与书目信息见 frontmatter 和清单。

## Summary

本页记录原件中可直接核对的评价结果、范围和证据边界。

# Pibida 的 NIST 测量能补上 697/698 keV 峰表吗？

不能。Pibida 2009 论文测量的是 ⁸²Sr 半衰期，使用 776.517 keV 光子作持续监测线。它确认 NIST 的 HPGe 活度测量和 776 keV 绝对标尺路线，未提供 697/698 keV 局部峰表或 Hoppes 表 6 的原始峰拟合。

## Scope and Reading Depth

Covered scope 为摘要、实验装置、HPGe 监测和半衰期结果。未覆盖 Pibida 的 `Summary of Gamma-ray Spectrometry Measurements` 会议幻灯片，原文件仍未取得。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Abstract and Section 3.2 |


- 论文给出 ⁸²Sr 半衰期的 γ 谱学结果为 25.367(3) d，4πγ 电离室结果为 25.347(2) d。
- §3.2 以 776.517 keV 线和 ¹³⁷Cs 参照持续监测源强度变化。
- 正文没有 696.86、698.37 或 1395.14 keV 的局部峰拟合参数，不能用它替代 Hoppes 1985 年通道谱。

## Knowledge Impact and Learning Decision

[[hoppes-1987-82rb-photon-window]] 的获取边界得到收紧。2009 年正式发表版是 NIST 标定方法的关联证据，不能作为 697/698 分峰的独立证据。

## Competing Interpretations and Limitations

The evaluation fixes the table identity but does not provide the original peak-fit inputs required to reconstruct the measurement.

## Extracted Pages

The relevant PDF pages are listed in the scope and locator fields.
