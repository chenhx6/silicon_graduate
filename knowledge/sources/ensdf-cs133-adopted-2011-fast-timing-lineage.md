---
type: source
title: ¹³³Cs ENSDF 采用寿命与 1989 年快定时参考的来源关系
aliases: [133Cs 2011Kh02 adopted lifetimes, 1989MA38 133Cs, 160.6121 keV adopted half-life]
created: 2026-12-03
updated: 2026-12-03
status: ai-draft
review_status: unreviewed
source_type: evaluated-nuclear-data
reading_depth: read
title_original: 133Cs Adopted Levels, Gammas
authors: [Yu. Khazov, A. Rodionov, F. G. Kondev]
journal: Nuclear Data Sheets
volume: 112
pages: "855"
year: 2011
citation_key: 2011Kh02
canonical_source: ENSDF 133Cs Adopted Levels, Gammas
raw_file: raw/papers/gpt/query/20261203-li-course-fast-timing/manifest.json
raw_sha256: efe7117e879d335706f9bbe8231843a611d102bb89a865afe0af3042a2b7d7d7
raw_storage_status: archived-local
archive_required: true
nuclei: [133Cs]
tags: [ensdf, life-time, fast-timing, provenance]
---

# ¹³³Cs ENSDF 采用寿命与 1989 年快定时参考的来源关系

## Bibliographic Record

Yu. Khazov、A. Rodionov、F. G. Kondev，*Nuclear Data Sheets* **112**, 855 (2011)。NNDC ENSDF 评价的原版页首给定文献截止 2010 年 10 月 31 日。集合另含官方参考条目 `1989MA38`，H. Mach、R. L. Gill、M. Moszyński，*Nuclear Instruments and Methods in Physics Research A* **280**, 49 (1989)，DOI `10.1016/0168-9002(89)91272-2`。

## Scope and Reading Depth

核读 ENSDF PDF 第 1 页的评估历史、80.9979 keV 和 160.6121 keV 两行与半衰期脚注。核对 NNDC 官方参考条目的作者、年卷和 DOI。原 1989 标准快定时文章全文未取得。

## Summary

160.6121 keV 的采用半衰期为 172(4) ps，是多个测量的评价量，含 1989 年的 170(4) ps 输入。该输入与 [[regis-2013-generalized-centroid-difference-arrays]] 引用的 245(6) ps 平均寿命在单位转换后相符，且参考身份一致。[[cs133-icc-branching-direct-inputs-20261203]] 的 DDEP 说明从此 ENSDF 评价取值。

## Key Results

| 结果 | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| 160.6121 keV 的 5/2⁺ 态半衰期 172(4) ps 来自加权平均。注明的输入包括 1991De24 的 180(10) ps、1989Ma38 的 170(4) ps、库仑激发的 167(17) ps 和 1970Va34 的 190(15) ps | evaluated-result | direct | `nndc-cs133-adopted.pdf` PDF 第 1 页，160.6121 keV 行 `T1/2` 注释 |
| NNDC `1989MA38` 与 Régis 2013 参考 [2] 匹配。以 245(6) ps 平均寿命换成半衰期得 169.8(4.2) ps | source-lineage-and-recomputation | direct | `nndc-nsr-1989ma38.html` 参考条目，Régis 2013 PDF 第 11 页 §4.1 与第 12 页参考 [2] |

## Extracted Pages

ENSDF 原始评价 PDF 第 1 页，80.9979、160.6121 keV 两行及该页评价历史。NNDC 条目为参考书目信息。

## Competing Interpretations and Limitations

172(4) ps 的采用结果与 245(6) ps 的旧实验输入存在谱系重合。2013 年的 FATIMA 是另一次采集，出版时间晚于该评估截止。旧实验的 BaF₂ 装置与谱形分析细节仅沿用 Régis 2013 的转述，未直接复算。实验窗及读图结果见 [[li-zhihuan-fast-timing-20261203]]。
