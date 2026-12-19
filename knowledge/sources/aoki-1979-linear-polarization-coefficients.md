---
type: source
title: "Aoki 等 1979：线偏振混合系数与角分布的联合反演"
title_original: "Tables of linear-polarization mixing coefficients"
aliases: [Aoki 1979 H2]
created: 2026-12-02
updated: 2026-12-19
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

## 2026-12-19 分支与装置响应复核

**原文范围。** 补读出版商 XML 第 351 页图 1 说明、第 352 页附录式 (A1)–(A7) 及第 353 页制表说明。图 1 以 $19/2\to19/2$ 举例，函数存在奇点和多个零点。第 353 页说明另列奇点附近的密集取值。跨奇点线性插值可能给出伪根。表格主体识别错序，阅读状态保留 skimmed。

**方法校核。** [[aoki-1982-ta177-ge-polarimetry]] 印刷第 429 页式 (15)–(16) 用 $a_2,a_4$ 表示角分布拟合的张量与系数乘积。固定电磁假设的符号 $s$、有效灵敏度 $qQ_0$ 和作者的偏振调制 $B$，线性误差传播中

$$
\left\lvert\frac{\partial H_2}{\partial B}\right\rvert
=\frac{\lvert2-a_2+0.75a_4\rvert}{3\lvert a_2\rvert\,qQ_0}.
$$

当二阶角分布系数接近零时，调制误差会被放大。图 8 的 311 keV 线在 M1+E2 假设下给出约 0.29 与 10.2 两个幅比，内转换约束才选出小解。这里用后文原图确认反演逻辑，旧表 OCR 无法支持精确符号转录。

**适用条件。** 1979 年附录要求角分布与偏振采集保持相同的束流和靶条件。若选门改变了磁子态布居，还需核对逐门张量。[[meyer-1983-82kr-spectroscopy]] 表 VI 的两个取向解和 [[pal-2025-190tl]] 的混合门提醒使用者先查门与实际测量量。单个两角比一般不能独自提供两个角分布系数。P0 为保留所有允许的根，P1 为标定协方差及小分母的非线性处理。

## Not covered

取得的 PDF 仅覆盖首页。未据正文 OCR 逐格确认旋转后的数表，也未由本文断定特殊角组的优先权。
