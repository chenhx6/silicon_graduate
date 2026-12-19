---
type: source
title: "LNHB 2015 年 ⁸²Rb 光子评价中的 696.86 与 698.37 keV 数据身份"
aliases: [Bé 2015 Rb-82 evaluation, LNHB Rb-82 2015]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: evaluated-nuclear-data
reading_depth: read
title_original: "82Rb Comments on evaluation / Table de Radionucléides 82Rb"
authors: ["M.-M. Bé", "LNE-LNHB"]
journal: "LNE-LNHB Table de Radionucléides"
year: 2015
pages: "comments pp. 2–3; tables pp. 5–6"
canonical_source: "https://www.lnhb.fr/nuclides/Rb-82_com.pdf"
citation_key: lnhb_2015_rb82_evaluation
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "LNHB 官方 comments 与 tables PDF 的标题、日期、章节、表格和原件哈希。"
raw_file: raw/papers/gpt/query/20261219-kr82-698-check/Rb-82_com.pdf
raw_sha256: 9fd3d93df801041a1841c4a1e6e58405cb3f2c32e954c99f6f9ccf613981e783
first_page_file: raw/papers/gpt/query/20261219-kr82-698-check/Rb-82_tables.pdf
first_page_sha256: d60d5f8447cd200e85c81ded72d3f41427bd3da844562e625639dc065b271b3c
manifest_file: raw/papers/gpt/query/20261219-kr82-698-check/manifest.json
manifest_sha256: 483ef294bf6a75db815e4ef081dab6aaa7be5be5eb4d8ec5fb42fc3143f47559
raw_storage_status: archived-local
archive_required: true
nuclei: [82Rb, 82Kr]
methods: [evaluation of photon emission data]
observables: [gamma-ray emission probability, relative intensity]
tags: [82rb, 82kr, evaluation, 696kev, 698kev]
---

## Bibliographic Record

LNHB 2015 年 ⁸²Rb 光子评价中的 696.86 与 698.37 keV 数据身份。原件与书目信息见 frontmatter 和清单。

## Summary

本页记录原件中可直接核对的评价结果、范围和证据边界。

# LNHB 评价如何标识 Hoppes 的 698.37 keV 行？

LNHB 2015 年评价把 Hoppes 1987 的 `1.54(2)` 放在 **698.37 keV** 栏，696.86 keV 栏为空。该行带有 `(o)` 脚注，脚注只说明该值被排除出统计处理，未说明排除原因。LNHB 采纳值为 1.06(7)，合并了其它来源。该评价固定了表格身份，不能恢复 Hoppes 原始积分窗、峰形参数或协方差。

`I(776)=100` 的同一尺度下，Hoppes 698.3、1395.2、1474.8 分别为 1.54、3.52、0.601。用 ⁸²Br 的 698/1475 比作为条件参照时，Hoppes 强线约贡献 1.043，剩余 0.497。这个剩余量与 Meyer 1983 弱支规模相容，不能证明 Hoppes 测量确实分离了该弱峰。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |

## Scope and Reading Depth

Covered scope 为 comments PDF 第 2–3 页和 tables PDF 第 5–6 页。缺失原始通道谱、峰拟合参数、积分窗、协方差及 LNHB 排除技术原因。

## Knowledge Impact and Learning Decision

[[hoppes-1987-82rb-photon-window]] 的结论得到独立评价支持。Nino、Rajbanshi 的弱支差异不能由 LNHB 表格身份单独解释。LNHB 的 `(o)` 只作为评价状态记录，不解释剔除机制。

## Agent self-audit triage

P0，Hoppes 表 6 的峰区定义仍缺。下一步要取得原表影像、通道谱、积分边界和峰形参数。

## Competing Interpretations and Limitations

The evaluation fixes the table identity but does not provide the original peak-fit inputs required to reconstruct the measurement.

## Extracted Pages

The relevant PDF pages are listed in the scope and locator fields.
