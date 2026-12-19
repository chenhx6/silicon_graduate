---
type: source
title: "Kibédi 与 Spear 2005 年 E0 数据评价中的 ⁸²Kr 半衰期标度"
aliases: ["Kibédi Spear 2005","82Kr 2005 E0 compilation"]
created: "2026-12-19"
updated: "2026-12-19"
status: active
source_type: review
reading_depth: skimmed
title_original: "Electric monopole transitions between 0+ states for nuclei throughout the periodic table"
authors: ["T. Kibédi","R. H. Spear"]
journal: "Atomic Data and Nuclear Data Tables"
year: 2005
volume: "89"
issue: "1"
pages: "77–100"
doi: "10.1016/j.adt.2004.11.002"
canonical_source: "doi:10.1016/j.adt.2004.11.002"
citation_key: kibedi_2005_e0_evaluation
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "出版商 XML 的 coredata、署名、卷期页码、正文公式与表 1。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/e0/kibedi-2005.xml"
raw_sha256: "5fd8cac923a96522b2bc7471ace544277697ecb062a3ef8902a09a12239a6ee0"
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/e0/manifest.json"
manifest_sha256: fcd9b21ef716ef1a9872fd5792f4fe5b64255a1cb0c3454b6c30d1a8cfff3e73
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr"]
observables: ["rho squared E0","half-life"]
tags: ["82kr","electric-monopole","data-evaluation"]
---

# 旧表中 2171.7 keV 的约 2 ps 是哪一种时间？

## Bibliographic Record

T. Kibédi 与 R. H. Spear，*Atomic Data and Nuclear Data Tables* **89**，77–100（2005）。[出版商 XML](<../../raw/papers/gpt/query/20261219-kr82-2172/e0/kibedi-2005.xml>)和[归档清单](<../../raw/papers/gpt/query/20261219-kr82-2172/e0/manifest.json>)。可用 XML 标识 tbl1、bib182、bib339 定位。

## Scope and Reading Depth

- Covered scope 为摘要、式 (1)–(10)、表 1 表头与 ⁸²Kr 两行、表格说明和所引两条文献。
- Not covered 包括其他核素逐行重算和 2003 年整卷期刊影像。2003 年的历史发行数据由 NNDC 原始文件核对。

## Summary

表 1 按初态**半衰期**给出 1487.6 keV 的 10(3) ps 和 2171.7 keV 的约 2 ps。两个值均属汇编。作者由电子强度和辐射跃迁量评价 E0，注明近似值的行不宜赋予额外精度。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


| 初态，keV | E2 参照，keV | $q_K^2$ | $X$ | $10^3\rho^2(E0)$ |
|---|---|---|---|---|
| 1487.6 | 711.2 | 0.087(8) | 0.0174(16) | 7.3(23) |
| 2171.7 | 1395.1 | 0.14(4) | 0.10(3) | 约 7 |

两行同引 [182] [[zemel-1985-82kr-e0]] 与 [339] J. K. Tuli，*Nuclear Data Sheets* **98**，209（2003）。这些是直接核读的汇编结果，来源依赖为 multiple-dependent。式 (4)、(7) 规定 $B(E0)=\rho^2 e^2R^4$ 和 $X=B(E0)/B(E2)$，式 (9) 用 E0 的部分平均寿命，不能将表头半衰期直接代入。

## Knowledge Impact and Learning Decision

[[tuli-2003-82kr-ensdf]] 第 3071 行明确将约 2 ps 归于库仑激发。将 [[brussermann-1985-82kr-coulomb]] 的 1395 keV 支强度及原拟合光子份额代入，得到约 2.08 ps 的半衰期，和表列量级相容。与 [[kibedi-2022-e0-82kr-evaluation]] 并排保留，检验见 [[kr82-2172-lifetime-and-e0]]。

## Agent self-audit triage

P0，表 1 两行与旧评价的寿命来源可直接复核，转录置信度高。精确的分支取舍和电子因子版本仍待追溯。将本表与新版当成两次寿命实验会高估独立性。

## Extracted Pages

结构化 XML 的 tbl1 按 1487.6 后接 2171.7 的顺序定位。列名 $T_{1/2}$，2171.7 的单元格直接写有近似号及 ps。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
