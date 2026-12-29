---
type: source
title: "NNDC XUNDL-9 2026：⁸²Kr 76Ge(9Be,3nγ) 编译数据集"
aliases: [82Kr XUNDL-9 2026RA03, NNDC 2026 82Kr Rahaman dataset]
created: "2026-12-20"
updated: 2026-12-29
status: active
source_type: unevaluated-data-compilation
reading_depth: read
title_original: "76Ge(9Be,3nγ):XUNDL-9"
authors: ["H. Rahaman", "S. Rajbanshi", "A. Bisoi", "G. Manna", "R. Biswas", "S. Sen", "R. Palit", "S. Ali", "F. S. Babra", "R. Banik", "S. Bhattacharya", "S. Bhattacharyya", "P. Dey", "Md. S. R. Laskar", "G. Mukherjee", "S. Nandi", "H. Pai", "R. Santra", "T. Trivedi"]
journal: "Physical Review C"
year: 2026
volume: "113"
pages: "014309"
doi: "10.1103/wwpf-ytv4"
canonical_source: "NNDC:82Kr:XUNDL-9:2026Ra03:2026-12"
doi_scope: parent-research-article
compiler: "E. A. McCutchan"
compiled: "2026-10-27"
citation_key: nndc_2026_82kr_xundl9_rahman
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "XUNDL PDF p.1 dataset header and keynumber. Journal metadata and DOI identify the parent paper."
raw_file: "raw/papers/gpt/query/20261220-kr82-xundl9-2026ra03/xundl9-2026ra03-82kr.pdf"
raw_sha256: "5f4a72eeeaaec58641e260da52c0b92be162babdeb86cf4e8d1559183b4d37fa"
manifest_file: "raw/papers/gpt/query/20261220-kr82-xundl9-2026ra03/manifest.json"
manifest_sha256: "9282204dfc62ab67aa4b583a248756254d296de730e8b8cce0f71d78c7edb7c2"
raw_storage_status: archived-local
archive_required: true
nuclei: [82Kr]
reaction: "76Ge(9Be,3n)82Kr"
experiments: [INGA-TIFR]
methods: [DSAM, gamma-gamma coincidence, angular correlation, DCO, ADO, linear polarization]
observables: [gamma energy, intensity, DCO, polarization, mixing ratio, lifetime]
tags: [82kr, xundl, nndc, rahaman-2026, source-lineage, control-dataset]
---

# XUNDL-9 2026RA03 能为 ⁸²Kr 主线补充什么？

## Summary

NNDC XUNDL-9 是 Rahaman 2026 ⁸²Kr 论文的未评价编译数据集，记录了同一 `76Ge(9Be,3nγ)` 约 31 MeV、14 台 Compton-suppressed HPGe、DCO/ADO、偏振和 DSAM 方法链。它补充了 698.4/1474.8/776.6 keV 下游控制和 2026 论文的逐线转录。该数据集没有列出 2172 keV、TW2 1269/1271 keV 或 QB2 1662.4 keV 目标行，因此主要作用是来源谱系和负覆盖控制。

## Bibliographic Record

NNDC XUNDL-9 `76Ge(9Be,3nγ):XUNDL-9`，keynumber `2026Ra03`，compiled 2026-10-27。实际 PDF 和 ENSDF 文本已保存于[本地归档目录](../../raw/papers/gpt/query/20261220-kr82-xundl9-2026ra03/)。

2026-12-29 身份订正。原页曾将论文 DOI 用作编译记录标识。现以 NNDC 的核素、数据集、文献编号和修订期标识编译件，作者、期刊和 DOI 为被引论文信息。编译件 PDF 第 1 页及 ENSDF 文本第 33 行写作 014039，[[rahaman-2026-82kr-negative-parity-octupole]] 论文首页为 014309。引用论文使用原刊文章号。保留编译件原文差异，按反应和 keynumber 关联两份材料。

## Scope and Reading Depth

本轮逐页回读 8 页 PDF 和 ENSDF 文本，核对 dataset header、level table、gamma table、698.4/1474.8 控制线、DSAM 寿命列及 XUNDL 的未评价性质。XUNDL 不是新实验和正式 adopted evaluation，不能作为独立实验计数。

## Key Results

| ID | claim_kind | evidence_level | locator |
|---|---|---|---|
| X26-1 | unevaluated-compilation | direct | XUNDL-9 PDF p.1 header and dataset notes |
| X26-2 | experimental-fact-transcription | direct | XUNDL-9 PDF pp.1–4, gamma table |
| X26-3 | source-coverage-boundary | direct | XUNDL-9 PDF pp.1–8 |
| X26-4 | derived-control | indirect | 698.4/1474.8 intensities in XUNDL table |

### Directly recorded control lines

- 776.6 keV, (2^+	o0^+), E2, (I=1000.0), (R_{DCO}=1.01(5)), polarization (+0.47(7)).
- 698.4 keV, (1474.9	o776.6), M1+E2, (delta=+0.60(10)), (I=99.4(57)), (R_{DCO}=1.57(14)), polarization (+0.13(4)).
- 1474.8 keV, (1474.9	o0), E2, (I=60.7(35)), (R_{DCO}=1.05(11)), polarization (+0.38(9)).
- The same compiled table lists 6010.2 keV (11^+) and 5993.0 keV (12^+), while no 7532.4 keV TW2 state, 1269/1271 keV lines, or 9066.5 keV QB2 (16^+) line appears in this dataset.

### Conditional lower-cascade ratio

Using the printed marginal intensities only, (I(698.4)/I(1474.8)=1.64) at the center values. This is a same-dataset lower-cascade control with large quoted uncertainties and no joint covariance. It is close in scale to the earlier 698/1475 controls, but it does not constrain the 2172 weak branch or the Hoppes 698.3 peak composition.

## Source-lineage and negative-coverage boundary

The dataset header confirms that the 2026 paper used the same reaction family and INGA facility as the 2024/2025 ⁸²Kr studies. It is therefore dependent support for the apparatus and method lineage. The absence of TW2/QB2 target rows means only that this XUNDL compilation does not cover those states. It cannot be read as a statement that those transitions were absent from the underlying experiment.

## Competing Interpretations and Limitations

XUNDL entries are compiled from the source paper and carry proposed assignments. Their values may be useful for line identity and source navigation, but they do not provide event-level counts, gate widths, random windows, response matrices or covariance. Reusing the 698.4/1474.8 ratio as an independent measurement would double count the INGA source lineage.

## Knowledge Impact and Learning Decision

`supports`: the 698–777 lower cascade and the 2026 paper's same-campaign method lineage are independently machine-readable in the NNDC compilation.

`limits`: the dataset does not add a 2172, TW2 or QB2 observable and does not alter current branch or lifetime rankings.

## Extracted Pages

XUNDL-9 PDF pp.1–8, especially p.1 header and pp.1–4 gamma table. ENSDF text is preserved alongside the PDF for line-based parsing.
