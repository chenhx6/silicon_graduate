---
type: source
title: "ENSDF 中 ⁷⁹Se Kudoyarov DSA 寿命记录的出处"
aliases: [1988KUZP 79Se, 1991KUZY 79Se]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: evaluated-data-reference-record
reading_depth: read
title_original: "References quoted in the 79Se evaluated dataset"
authors: ["NNDC"]
journal: "ENSDF reference service"
year: 2016
pages: "HTML reference records"
citation_key: ensdf_79se_kudoyarov_dsa_references
canonical_source: "https://www.nndc.bnl.gov/ensdf/getrefs.jsp?recid=79034034"
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "NNDC official reference records for 79Se adopted levels and XUNDL matching dataset."
raw_file: raw/papers/gpt/query/20261219-se79-kudoyarov/references.html
raw_sha256: 37b8dc231a20851d96a504ed3de8e2200900bd728f9f8fa6f616ad0d904bb5d7
manifest_file: raw/papers/gpt/query/20261219-se79-kudoyarov/manifest.json
manifest_sha256: b261690117535f05c620b7cd82bfe409b9eb32eabe0e3403ab3093c3cfcf2b01
raw_storage_status: archived-local
archive_required: true
nuclei: [79Se]
methods: [DSA, recoil-distance]
observables: [level-lifetime]
tags: [79se, ENSDF, Kudoyarov, DSA, lifetime]
---

# ⁷⁹Se 790.38 keV 寿命的独立来源能追到哪里？

## Bibliographic Record

NNDC 官方参考记录将 `1988KUZP` 标为 Kudoyarov 等在 Baku 1988 年会议上的 ⁷⁹Se DSA 测量，页 65。`1991KUZY` 标为 Minsk 1991 年会议/学位记录，涉及 DSA 与 recoil-distance 测量。

## Summary

评价引用链可以确认两个旧寿命来源的身份和方法，但没有提供会议论文全文、逐门谱或拟合输入。2016 ENSDF 采用的 790.38 keV `1.18(+0.35/-0.21) ps` 仍是来源受限的历史 DSA 值，不能与 2021 INGA 的寿命直接当作独立同条件复测。NNDC 的参考记录确认实验条件，但没有暴露原始线形或侧馈输入。

## Scope and Reading Depth

Covered scope 为 NNDC 的 `79034034` references 页面和 adopted dataset reference record。未取得 1988/1991 会议论文或完整原始谱。

## Key Results

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| KU79-1 | bibliographic-fact | direct | NNDC references HTML, 1988KUZP | 1988 Baku entry reports DSA lifetime measurement in 76Ge(alpha,n gamma). |
| KU79-2 | bibliographic-fact | direct | NNDC references HTML, 1991KUZY | 1991 Minsk entry reports DSA and recoil-distance lifetime measurements. |

## Competing Interpretations and Limitations

NNDC reference records are provenance evidence. They do not expose the original line-shape analysis, side-feeding model, stopping powers or uncertainty covariance.

## Knowledge Impact and Learning Decision

[[ensdf-2016-79se-adopted]] 的寿命谱系已补上来源身份。[[se79-e1-shared-moment]] 仍保留条件反证等级，因为旧 DSA 资料没有提供 691/1626 两支的联合原始输入。

## Extracted Pages

NNDC `references.html` 中 `1988KUZP` 和 `1991KUZY` 条目。
