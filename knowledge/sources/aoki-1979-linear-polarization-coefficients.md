---
type: source
title: "Aoki 等 1979：线偏振混合系数与角分布的联合反演"
title_original: "Tables of linear-polarization mixing coefficients"
aliases: [Aoki 1979 H2]
created: 2026-12-02
updated: 2026-12-02
status: ai-draft
review_status: unreviewed
source_type: journal-article
reading_depth: skimmed
year: 1979
doi: "10.1016/0092-640X(79)90025-1"
canonical_source: "doi:10.1016/0092-640X(79)90025-1"
citation_key: Aoki1979LinearPolarizationCoefficients
raw_file: "raw/papers/gpt/query/20261202-pado-identifiability/aoki-1979-publisher-ocr.xml"
raw_sha256: "55766938cf31a8c926436d9346ec6cbac451876406b6cd096e3af44d364ecaba"
companion_pdf_file: "raw/papers/gpt/query/20261202-pado-identifiability/aoki-1979-p349.pdf"
companion_pdf_sha256: "d51dd0a3550493d72126da315441dadc96bbf72a6cd7fc5853b5152956bf0c43"
raw_storage_status: archived-local
archive_required: true
tags: [linear-polarization, angular-distribution, mixing-ratio]
journal: "Atomic Data and Nuclear Data Tables"
volume: "23"
pages: "349--404"
authors: ["Takayoshi Aoki", "Kohei Furuno", "Yoshihiro Tagishi", "Susumu Ohya", "Jian-Zhi Ruan"]
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "原件或来源页的题名与出版标识相符。作者表和卷页按 Crossref DOI 记录补齐。"
---

# Aoki 等 1979：线偏振混合系数与角分布的联合反演

## Bibliographic Record

T. Aoki、K. Furuno、Y. Tagishi、S. Ohya、J.-Z. Ruan，*Atomic Data and Nuclear Data Tables* **23**, 349–404（1979）。本地存有刊方首页影印件及刊方 XML 的正文识别文本，各自的取得范围见同目录归档清单。

## Scope and Reading Depth

## Covered scope

核对首页（印刷第 349 页）、正文第 350–351 页的式 (1)–(10) 与第 353 页的制表说明。正文定位使用 `originalText/rawtext` 层，并用 [[yamazaki-1967-aligned-angular-coefficients]] 与 [[aoki-1982-ta177-ge-polarimetry]] 核对各量所指。

## Extracted Pages

影印件留档范围为印刷第 349 页。核读的正文及说明定位在刊方 XML 的第 350–351、353 页。

## Summary

作者用 90° 偏振调制及多角角分布系数构成二阶系数比 $H_2$。该组合消去共同的未知取向。

## Key Results

| ID | claim_kind | evidence_level | locator | 内容与适用条件 |
| --- | --- | --- | --- | --- |
| AOK79-1 | model-result | direct | 印刷第 350–351 页式 (1)–(10) | 二阶偏振混合系数 $H_2$ 是偏振与强度系数之比。作者用 90° 偏振调制配合角分布的两个系数求 $H_2$，可消去未知取向。两组测量必须对应同一布居。 |
| AOK79-2 | model-result | direct | 印刷第 353 页 `Explanation of Tables`，`DELTA (SINGULAR)` | 制表说明将 $1\to0$、$5\to4$、$3/2\to3/2$ 列为部分表格省略的例外。精确 $5\to4$ 二阶纯 $E2$ 系数为零的判据来自角动量计算，不能从 OCR 中错序的数表读取。 |

## Competing Interpretations and Limitations

本页涉及的历史先例使用完整角分布系数。本库另行推导一个可用两个强度角和一个同角偏振读出该系数比的几何。适用条件见 [[sigma-over-i-uncertainty-in-pado-mixing-ratio-extraction]]。

## Not covered

取得的 PDF 仅覆盖首页。未据正文 OCR 逐格确认旋转后的数表，也未由本文断定特殊角组的优先权。
