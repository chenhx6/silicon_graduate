---
type: source
title: "ENSDF 2007：104Pd adopted levels and gammas 顶端线路"
aliases: [ENSDF 104Pd 12707 1470 topline]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
source_type: evaluated-nuclear-data
reading_depth: read
title_original: "104Pd Adopted Levels, Gammas"
authors: ["ENSDF evaluation"]
journal: "Nuclear Data Sheets / NNDC ENSDF"
year: 2007
canonical_source: "NNDC ENSDF 104Pd adopted levels and gammas, 2007 evaluation cutoff"
citation_key: ENSDF2007_104Pd_AdoptedTopline
citation_key_origin: nndc-evaluated-record
raw_file: "raw/papers/gpt/query/20261220-104pd-ensdf-topline/104pd-adopted-levels-gammas.pdf"
raw_sha256: "abcc7527750b3a08d50e6685d7360a5063aa364e8ff80627d682520c6f29050a"
raw_storage_status: archived-local
archive_required: true
nuclei: [104Pd]
observables: [level-energy, gamma-energy, spin-parity, XREF, multipolarity-field]
methods: [ENSDF-evaluation]
tags: [104Pd, ENSDF, evaluated-data, level-scheme, 1470-keV, source-lineage]
---

# ENSDF 2007：104Pd 顶端线路评价记录

## Bibliographic Record

本页使用 NNDC 保存的 `104Pd Adopted Levels, Gammas` 评价 PDF，16 页，评价 cutoff 为 2007-03-30。它是评价汇编，不是新的独立实验。原件 SHA-256 为 `abcc7527750b3a08d50e6685d7360a5063aa364e8ff80627d682520c6f29050a`。

## Scope and Reading Depth

- Completed reading_depth: `read`
- Covered scope: 104Pd 高自旋 band D 的能级表、XREF、12707/11237 顶端线路、1470 keV γ 表行和 Macchiavelli 1988 的 `M` 数据集映射。
- Not covered: 未把 ENSDF 中其它能级、衰变和反应数据逐条重新评价，也未将 XREF 转录当作原始实验表格。
- Coverage caveats: 评价页保留了多极性空栏和括号自旋，正是本次顶线边界的一部分。

## Summary

ENSDF 2007 评价记录把 12707 keV 顶端列为 `(26+)`，把 1470 keV 线接到 11237 keV `(24+)`，并以 XREF `M` 关联 Macchiavelli 1988。评价没有给出该线多极性，因此它只增强独立线路来源，不改变顶端 E2 未确认边界。

## Key Results


| ID | 陈述 | claim_kind | evidence_level | locator | confidence |
|---|---|---|---|---|---|
| ENS104-01 | 评价表列出 12707 keV 状态为 `(26+)`，11237 keV 状态为 `(24+)`，并将其放入 band D。 | evaluated-level-record | direct-evaluated | PDF p.4, 104Pd Levels | high |
| ENS104-02 | γ 表列出 12707→11237 的 1470 keV 转移，归一强度 100，但多极性栏为空。 | evaluated-gamma-record | direct-evaluated | PDF p.4, γ(104Pd) table | high |
| ENS104-03 | XREF `M` 将 12707/1470 线路关联到 64Ni(48Ca,6n2pγ) 的 Macchiavelli 1988 实验来源。 | source-lineage-record | direct-evaluated | PDF pp.1,4 and XREF legend | high |
| ENS104-04 | 评价表同时保留 8616、9873、11237 和 12707 keV 的正宇称高自旋链，但 20+–26+ 的自旋仍带括号。 | evaluated-level-record | direct-evaluated | PDF p.4 | high |

## Competing Interpretations and Limitations

ENSDF 是评价汇编。XREF 和 adopted 表行不能替代 Macchiavelli 原始实验的门谱、角关联、DCO 或偏振数据。1470 keV 与 Sohler 1468.4(6) keV 的接近支持同一线路候选，但不单凭能量证明字节级同线身份。评价 cutoff 为 2007 年，不能覆盖 Rather 2014、Majumder 2020 或 Droste 2022 的后续结果。

## Interpretation Boundary

该评价增强了 104Pd 顶端线路的来源谱系：Sohler 2012 的 1468.4 keV 线之外，ENSDF 还收录了 Macchiavelli 1988 反应链对应的约 1470 keV 顶端转移。它不能把评价字段升级为 Macchiavelli 原始 DCO、角分布或偏振测量，也不能把 1470 keV 评为 E2。ENSDF 自身保留 `(26+)` 和空多极性栏，因此与 Sohler 的 “1468 keV 多极性未定、(26+) tentative” 边界一致。

## Related Knowledge and Project Relations

| Relation type | Target | Specific relation |
|---|---|---|
| `limits` | [[sohler-2012-104pd-high-spin-structure]] | 评价记录确认独立历史来源链，但不增加顶线多极性证据。 |
| `methodological-bridge` | [[104pd-sohler-rather-band2-identity-audit]] | 将 Macchiavelli 1988 的 XREF 作为外部线路身份控制接入 band 2 审计。 |
| `not-direct-evidence` | [[rather-2014-104pd-antimagnetic-arxiv-full]] | 评价转录不能替代 Rather 2014 的 DSAM 原始线形或独立 E2确认。 |

## Agent self-audit triage

### P0

P0: none identified. 文件身份、哈希和顶端关键表行已核对。

### P1

- `ENS104-02/03` 只提供评价层的 1470 keV 记录和来源映射。Macchiavelli 原始图表、门条件和多极性仍未取得，不能将评价转录写成原始实验量。

### P2/P3

- 2007 cutoff 早于 Rather 2014 和 Majumder 2020，评价版本不能代表后续实验的完整状态。

## Knowledge Impact and Learning Decision

- Existing Wiki understanding: Sohler 2012 固定 14+–24+ 线路，1468 keV 和 26+ 顶端保持条件指认。
- Effect of this source: `supports` independent source lineage and `limits` any upgrade of the top-line multipolarity.
- Persistence decision: source-only plus project/research-note update.

## Extracted Pages

- NNDC adopted PDF p.4：104Pd levels 中的 8616、9873、11237、12707 keV 高自旋链。
- NNDC adopted PDF p.4：12707→11237 的 1470 keV γ 行，强度 100，多极性空栏。
- NNDC adopted PDF pp.1,4：XREF `M` 及其 Macchiavelli 1988 反应说明。
