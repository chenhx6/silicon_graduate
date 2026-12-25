---
type: source
title: "下游纯拉伸 E2 门的 P-DCO 与 PDCO 注入及门序对照"
title_original: "Downstream stretched E2 injection and matched polarization comparison"
aliases: [Downstream E2 20261225]
created: 2026-12-25
updated: 2026-12-25
status: active
source_type: reproducible-local-research
reading_depth: read
canonical_source: "MultipolePDM downstream E2 synthetic observations 20261225"
year: 2026
citation_key: DCODownstream20261225
raw_file: "raw/code/PDM/analysis/benchmarks/20261225_likelihood_injection_downstream/manifest.json"
raw_sha256: "ba1123d387b5d76822623f3cb2b004bb99459175c3d78b7d3b5cd0c65ccea05a"
archive_required: true
raw_storage_status: archived-local
evidence_sources: [pdm-upstream-injection-20261225-source, multipolepdm-20261120-v011-validation]
tags: [dco, pdco, mixing-ratio, likelihood]
---

# P-DCO 和 PDCO 的下游门注入

## Bibliographic Record

[门序对照工作簿](../../raw/code/PDM/analysis/benchmarks/20261225_likelihood_injection_downstream/inputs/injection_preview.xlsx)及[计算说明](../../raw/code/PDM/analysis/benchmarks/20261225_likelihood_injection_downstream/README.md)。上游来源为 [[pdm-upstream-injection-20261225-source]]，对照输入哈希见 comparison_sources.json。

## Scope and Reading Depth

目标 M1+E2 在前，纯拉伸 E2 门在后。级联为 5 → 4 → 2 或 11/2 → 9/2 → 5/2。高斯布居宽度除以级联首态自旋，取 0.3、0.6。目标偏振取 90°，PDCO 方向门与角关联比分子中的目标方向同为 125° 或 26°。符合强度先作方位平均，两个独立高斯标准差均为 0.10。

## Summary

同一门序内按自旋、几何、取向和混合比配对。每个门序有 80 对，R_DCO 在两模式间逐对一致。两种门序使用同版正算程序。表中比较条件偏振和单线偏振的差值大小。

## Key Results

| ID | 结果 | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| DOWN1 | 下游门的 125° 组在取向 0.3 和 0.6 时最大绝对差依次为 0.02191 和 0.01541。26° 组依次为 0.02488 和 0.16001。 | model-result | direct | 门序对照第 2 至 81 行，C、D、G 列 |
| DOWN2 | 下游超过 0.10 的四对都在 26°、取向 0.6、混合比 +0.5 或 +1，两种自旋各两对。上游最大绝对差为 0.08266。 | model-result | direct | 门序对照 D037、D038、D077、D078 及对应 PDCO 行 |
| DOWN3 | 5 → 4 → 2，26°、取向 0.6、混合比 +1，单线 P 为 −0.315826，条件 P 为 −0.475838。 | model-result | direct | observations.csv，D038 和 D118 |

## Competing Interpretations and Limitations

0.10 是单个偏振量的设定标准差。差值和这个尺度的比只描述数值大小。两个模式不是独立测量。门序改变时高斯布居的参考自旋也改变，上游为 7 或 7.5，下游为 5 或 5.5。注入点偏振差不足以判定剖面宽度或分支结构。

## Extracted Pages

真值、观测和几何见 inputs 下的两个 CSV 与 jobs.json。8 个网格各有 20 个注入文件，样点核验见 verification.csv，NPZ 导出哈希见 manifest.json 的 grids_hashed_on_export。
