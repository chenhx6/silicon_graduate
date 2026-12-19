---
type: source
title: "2016 年 ENSDF 对 ⁷⁹Se 790.38 keV 态及 E1 支路的评价"
aliases: [ENSDF 79Se adopted, 79Se 2016 evaluation]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: evaluated-nuclear-data
reading_depth: read
title_original: "79Se Adopted Levels, Gammas"
authors: ["B. Singh"]
journal: "Nuclear Data Sheets"
year: 2016
volume: 135
pages: "193–334"
doi: "10.1016/j.nds.2016.02.001"
canonical_source: "doi:10.1016/j.nds.2016.02.001"
citation_key: ensdf_2016_79se_adopted
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "NNDC 79Se adopted PDF 首页的评价者、卷页和 NDS 记录。"
raw_file: raw/papers/gpt/query/20261219-se79-ensdf/adopted.pdf
raw_sha256: 8d6535176810ccffaaef7010a951f1755529b0fc4ca857331bc9c180e6b6ba0d
manifest_file: raw/papers/gpt/query/20261219-se79-ensdf/manifest.json
manifest_sha256: f6116bc45b6c5d84e432ca8169166f0638bb0ae67f1b868f10e1baa3f276e2f5
raw_storage_status: archived-local
archive_required: true
nuclei: [79Se]
methods: [evaluated nuclear data]
observables: [level-lifetime, gamma-ray intensity, B-E1]
tags: [79se, ensdf, E1, octupole-correlation, lifetime]
---

# ENSDF 独立评价如何约束 ⁷⁹Se 的 790.38 keV 态？

## Bibliographic Record

B. Singh 的 ⁷⁹Se 评价，*Nuclear Data Sheets* **135**, 193–334（2016）。使用 NNDC adopted PDF，重点为 790.38 keV 能级与 653.4、790.5 keV γ 支路。

## Summary

ENSDF 将 790.38 keV 态列为 `(7/2−)`，给出 `T1/2=13(5) ps`，并注明 1988 年 Kudoyarov 等在 `(α,nγ)` 中通过 DSA 给出 `1.18(+0.35/-0.21) ps`。评价表同时把 653.4 和 790.5 keV 支路列为 `[E1]`，但其 `B(E1)` 仅为 `3.1(14)×10^-5` 和 `2.8(11)×10^-5 W.u.`。

## Scope and Reading Depth

Covered scope 为 adopted PDF 第 1 页的 790.38 keV 能级评价，以及第 6 页 653.4、790.5 keV γ 表。未取得 1988 年会议论文全文，评价中的寿命和支路仍按来源依赖处理。

## Key Results

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| ENS79-1 | evaluated-fact | direct | NNDC adopted p. 1 | 790.38 keV `(7/2−)`, lifetime `13(5) ps`; older DSA value `1.18(+0.35/-0.21) ps` noted. |
| ENS79-2 | evaluated-fact | direct | NNDC adopted p. 6 | 653.4 and 790.5 keV branches are listed as `[E1]` with small B(E1) values. |

## Competing Interpretations and Limitations

ENSDF 是评价层证据，不能替代 2021 年 INGA 原始门谱。13(5) ps 与旧 DSA 1.18 ps 的差异需要追到 1988 年原始测量和 DSAM 定义。该评价不提供 691.0/1626.6 keV 两支的联合协方差。

## Knowledge Impact and Learning Decision

[[ensdf-79se-kudoyarov-dsa-references]] 补充了 1988/1991 年旧寿命的来源身份。[[se79-e1-shared-moment]] 的共享偶极矩检验现在有一条独立评价背景，但其关键 11/2− 两支仍来自 2021 年在束实验。ENSDF 的 790.38 keV 低态 E1 记录支持保留 E1 强度谱系，同时不改变 691/1626 条件反证的 provisional 状态。

## Extracted Pages

NNDC adopted PDF 第 1 页和第 6 页。
