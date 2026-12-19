---
type: source
title: "Judge 等 1987 年的 ⁸²Rb 正电子计数与 776 keV 绝对标尺"
aliases: ["1987Ju01","Judge 1987 Rb-82"]
created: "2026-12-19"
updated: "2026-12-19"
status: active
source_type: journal-article
reading_depth: skimmed
title_original: "A partial decay scheme study of 82Rb and consequences for radiation dose measurements"
authors: ["S. M. Judge","M. J. Woods","S. L. Waters","K. R. Butler"]
journal: "International Journal of Radiation Applications and Instrumentation. Part A. Applied Radiation and Isotopes"
year: 1987
volume: "38"
issue: "3"
pages: "185–190"
doi: "10.1016/0883-2889(87)90085-2"
canonical_source: "doi:10.1016/0883-2889(87)90085-2"
citation_key: judge_1987_82rb_normalization
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "第 185 页扫描件、出版商 XML 核对四位作者、题名、卷页与 DOI，Crossref 首项也列 Waters。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/judge.xml"
raw_sha256: "9bdb42b84e23c419f2d1ca516dbb5d79f3d46c5c10c37cdba715b52b2763f275"
first_page_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/judge.pdf"
first_page_sha256: "51ecf2eb251ddfdbde54aaed48ac7a1521554d419d96d94c5add1f41f6fa79a5"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/decay/manifest.json"
manifest_sha256: c3c33d76b4117b17c91f2c30b1c38087a064f93566b7012e26e2252f101e9af2
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr","82Rb"]
observables: ["absolute photon emission probability"]
tags: ["82rb","gamma-ray-intensity","normalization"]
---

# 776 keV 的绝对发射概率能改变同一母态的分支排序吗？

## Bibliographic Record

S. M. Judge、M. J. Woods、S. L. Waters 和 K. R. Butler，*Applied Radiation and Isotopes* **38**，185–190（1987）。[刊本首页](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/judge.pdf>)、[出版商 OCR 正文](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/judge.xml>)及[数据清单](<../../raw/papers/gpt/query/20261219-kr82-2172/decay/manifest.json>)。Nino 2016 文献 [10] 将第三作者拼作 Walters，按原刊署名取 Waters。

## Scope and Reading Depth

- Covered scope 为摘要、K 特征 X 射线与正电子计数、表 1–2 周边的修正与误差说明、结论。
- Not covered 包括剂量学推算及原刊第 186–190 页的图像。OCR 对分式有损，数值以可核对的摘要和段落为限。

## Summary

作者比较特征 X 射线、776 keV 光子及正电子发射率，推得每次 ⁸²Rb 衰变发出 776 keV 光子的概率为 0.1512(18)。它约束绝对布居，未提供一对新的 697 和 1395 keV 分峰强度。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


- J87-1，experimental-fact，direct，single。第 185 页摘要、表 2 前正文给出光子与正电子之比 0.1578(19)。得到绝对概率还要折入电子俘获途径。两数的分母不同，原刊记录置信度高。
- J87-2，experimental-criterion。表 1 周边说明，K X 射线与 776 对比的真符合求和按估计量级计入误差。两路正电子结果取权重平均时，将飞行中湮没修正视为共同系统项。电子俘获计算略去 L1 以上壳层及内转换对 X 射线率的贡献。

## Knowledge Impact and Learning Decision

[[tuli-browne-2019-82kr-ensdf]] 的 1.2575 min 子表第 4 页与 [[nino-2016-82rb-82kr-angular-correlations]] 引用了本文、[[hoppes-1987-82rb-photon-window]] 和 2012 年数据。若相对光子率为 $I_i$，每次衰变概率为 $p_i=I_i p_{776}/100$。两个同初态分支的 $p_a/p_b$ 中绝对标尺消去。更换 $p_{776}$ 不能解决 KR82-0PLUS 的方向冲突。

## Agent self-audit triage

P1，J87-1、2。使用绝对馈入前要回到表 1 的共同系统误差及电子俘获假设。将 0.1578 当成每次母核衰变的发射概率会引入分母错误。本文按标定资料使用。

## Extracted Pages

第 185 页核对署名及概率。XML 中的分支计算段与表 2、结论段界定适用范围。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
