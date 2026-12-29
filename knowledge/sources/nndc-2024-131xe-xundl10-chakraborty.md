---
type: source
title: "NNDC XUNDL-10 2023Ch27：¹³¹Xe 794.8 keV 编译数据集"
aliases: [131Xe XUNDL-10, NNDC 2023Ch27, 131Xe 794.8 XUNDL]
created: "2026-12-20"
updated: 2026-12-29
status: active
source_type: unevaluated-data-compilation
reading_depth: read
title_original: "130Te(4He,3nγ):XUNDL-10"
authors: ["S. Chakraborty", "S. Bhattacharyya", "R. Banik", "S. Bhattacharya", "G. Mukherjee", "C. Bhattacharya", "S. Biswas", "S. Rajbanshi", "S. Dar", "S. Nandi", "S. Ali", "S. Chatterjee", "S. Das", "S. Das Gupta", "S. S. Ghugre", "A. Goswami", "A. Lemasson", "D. Mondal", "S. Mukhopadhyay", "A. Navin", "H. Pai", "S. Pal", "D. Pandit", "R. Raut", "P. Ray", "M. Rejmund", "S. Samanta"]
journal: "Physical Review C"
year: 2023
volume: "107"
pages: "064318"
doi: "10.1103/PhysRevC.107.064318"
canonical_source: "NNDC:131Xe:XUNDL-10:2023Ch27:2024-02"
doi_scope: parent-research-article
compiler: "J. Wu"
compiled: "2023-07-02"
citation_key: nndc_2024_131xe_xundl10_chakraborty
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "XUNDL PDF p.1 dataset header and keynumber. Journal metadata and DOI identify the parent paper."
raw_file: "raw/papers/gpt/query/20261220-131xe-xundl10-2023ch27/xundl10-2023ch27-131xe.pdf"
raw_sha256: "0a8e94b2cc6da641a745435cbe291db453307917b81800ead0521e3ccb95fb0e"
manifest_file: "raw/papers/gpt/query/20261220-131xe-xundl10-2023ch27/manifest.json"
manifest_sha256: "611dd2a713d9ec8df00aac8983c7fad151186b4e74589be7784f3e2e717c67f9"
raw_storage_status: archived-local
archive_required: true
nuclei: [131Xe]
reaction: "130Te(4He,3nγ)131Xe"
experiments: [INGA-VECC]
methods: [gamma-gamma coincidence, RDCO, linear polarization, angular correlation]
observables: [level-energy, spin-parity, gamma intensity, DCO, polarization asymmetry, mixing ratio]
tags: [131xe, xundl, nndc, 2023ch27, 794-kev, parity, multipolarity]
---

# XUNDL-10 如何记录 ¹³¹Xe 的 794.8 keV 线？

## Summary

NNDC XUNDL-10 是 2023Ch27 的未评价编译数据集。它把 1600.9 keV 态列为 (17/2^-)，把 794.8 keV 跃迁列为 M1，并保留 (R_{DCO}=0.55(1)) 与 (Delta_{mathrm{asym}}=+0.03(1))。这为 2023 版本提供了明确的编译层标签，但 XUNDL 数据来自同一 2023 论文和 VECC INGA 采集，不能计作独立复测。

## Bibliographic Record

NNDC XUNDL-10 `130Te(4He,3nγ):XUNDL-10`，dataset `131054019,131XE`，last revised 2024-02。实际 PDF、ENSDF 文本和清单保存在[本地归档目录](../../raw/papers/gpt/query/20261220-131xe-xundl10-2023ch27/)。

2026-12-29 身份订正。原页曾将论文 DOI 用作编译记录标识。现以 NNDC 的核素、数据集、文献编号和修订期标识编译件，作者、期刊和 DOI 为被引论文信息。按编译件 PDF 第 1 页保留 2023Ch27 关联。编译数据与所引论文共享一次采集。

## Scope and Reading Depth

本轮逐页回读 2 页 XUNDL PDF 和 ENSDF 文本，核对反应、阵列、能级表、794.8 keV 行、766.5 keV 行、881.8 keV 行及其 DCO/偏振/混合比字段。

## Key Results

| ID | claim_kind | evidence_level | locator |
|---|---|---|---|
| XU31-1 | unevaluated-compilation | direct | XUNDL-10 PDF p.1 header and level table |
| XU31-2 | compilation-transcription | direct | XUNDL-10 PDF p.1 gamma table |
| XU31-3 | source-coverage-boundary | direct | XUNDL-10 dataset header |

- XUNDL 记录 1600.9 keV 为 (17/2^-)，794.8 keV 为 (1600.9	o806.0)，多极性 M1，强度 12.6，(R_{DCO}=0.55(1))，(Delta_{mathrm{asym}}=+0.03(1))。
- 766.5 keV 记录为 (1600.9	o834.6)，E2，(R_{DCO}=1.15(20))，没有独立偏振值。
- 881.8 keV 记录为 (1046.0	o163.93)，M1+E2，(delta=0.09(8))，(R_{DCO}=0.64(11))，(Delta_{mathrm{asym}}) 未给出。
- dataset header 确认 38 MeV α 束、2 mg/cm² ¹³⁰Te 靶、600 μg/cm² Mylar、7 台 INGA Clover 和 40°/90°/125° 几何。

## Version-lineage meaning

XUNDL-10 的 794.8 keV M1/17/2− 标签与 Chakraborty 2023 Table I 的版本一致，并把该标签从论文叙述层复制到 NNDC 编译层。它增强了 2023 版本在评价导航中的可见性，但没有增加转换电子、独立角分布或第二次实验。Banik 2020 的 E1/17/2+ 版本仍是同一批 VECC INGA 数据的早期分析版本。

## Competing Interpretations and Limitations

XUNDL 是未评价编译。它没有解释 2020–2023 的指认变化，也没有提供逐探测器计数、峰形、共同响应或电子/γ 联合协方差。不能用 XUNDL 行本身把 M1 标签提升为独立实验测量，也不能由 XUNDL 单独裁决 794.8 keV 的宇称冲突。

## Knowledge Impact and Learning Decision

`supports`: 2023 负宇称/M1 版本已经进入 NNDC XUNDL 编译层，与官方 2006 adopted 的负宇称/M1,E2 版本形成版本谱系连续性。

`limits`: XUNDL 不增加独立实验数，也没有关闭 Banik 2020 的 E1/正宇称版本冲突。

## Extracted Pages

XUNDL-10 PDF p.1，重点为 header、levels table 和 gamma table。ENSDF 文本与 PDF 同步保存。
