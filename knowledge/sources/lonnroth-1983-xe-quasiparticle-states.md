---
type: source
title: "Lönnroth 1983 Xe quasiparticle states and conversion-electron scope"
aliases: [Lönnroth 1983 Xe, 1983Lo08, Xe conversion-electron spectroscopy]
created: 2026-11-01
archive_required: true
updated: 2026-12-20
status: active
review_status: unreviewed
source_type: journal-article-experimental
reading_depth: read
title_original: "One- and Three-Quasiparticle States in 127,129,131,133Xe and Their Coexistence With Band Structures"
authors: ["T. Lönnroth", "J. Kumpulainen", "C. Tuokko"]
year: 1983
pages: "Physica Scripta 27, 228–240"
language: en
canonical_source: "https://doi.org/10.1088/0031-8949/27/4/002"
source_url: "https://doi.org/10.1088/0031-8949/27/4/002"
citation_key: lonnroth_1983_xe_quasiparticle_states
raw_file: "raw/papers/gpt/query/20261220-131xe-source-recovery/lonnroth/paper.pdf"
raw_sha256: "3ddaf0516782447ada426b999e4706a94643f691a77c13a32d7853b4318d016e"
raw_storage_status: archived-local
nuclei: [127xe, 129xe, 131xe, 133xe]
experiments: [conversion-electron-spectroscopy, in-beam-gamma-spectroscopy]
observables: [conversion-electron, spin, parity, level-energy, band-structure]
methods: [conversion-electron-spectroscopy, quasiparticle-interpretation]
tags: [131xe, source-access-boundary, conversion-electron, conversion-coefficient, in-beam-spectroscopy]
---

# Lönnroth 1983 Xe quasiparticle-state scope

## Bibliographic Record

Crossref identifies T. Lönnroth, J. Kumpulainen and C. Tuokko,
*One- and Three-Quasiparticle States in 127,129,131,133Xe and Their Coexistence
With Band Structures*, Physica Scripta 27, 228–240 (1983), DOI
`10.1088/0031-8949/27/4/002`.

## Scope and Reading Depth

本轮取得并逐表核读出版商 PDF，共 14 页。覆盖实验方法、表 IV、图 4、图 8 以及 ¹³¹Xe 能级讨论。原文说明 ¹³¹Xe 采用 ¹²⁸Te(α,n) 反应，记录 singles γ、转换电子谱、γ 角分布和 γγ 符合。表 IV 的 794.6 keV 行及图 8 的 1600.6 keV 节点是本轮核验重点。

## Summary

This primary 1983 experiment provides direct conversion-electron and angular-distribution evidence for the 794.6-keV transition in 131Xe. It assigns the line as M1 and places it on the 1600.6-keV 17/2− to 806.0-keV 15/2− link.

## Key Results

| ID | Statement | claim_kind | evidence_level | locator |
|---|---|---|---|---|
| LO83-1 | 表 IV 将 794.6 keV 线列为强度 14，角分布系数为 $A_2/A_0=-0.71(2)$、$A_4/A_0=-0.09(4)$，并列出 $\alpha_K\times10^3=1.7(7)$，多极性标为 M1。 | experimental-fact | direct | PDF p.233, Table IV |
| LO83-2 | 图 8 把 794.6 keV 线放在 1600.6 keV 的 $17/2^-$ 节点到 806.0 keV 的 $15/2^-$ 节点之间。 | level-identity | direct | PDF p.236, Fig. 8 |
| LO83-3 | 作者说明 ¹³¹Xe 的能级图由 γγ 符合、激发函数、角分布、转换系数和跃迁几率共同构成。 | experimental-criterion | direct | PDF pp.232–236, Table IV and Sec. 3.3 |

## Evidence Boundary

这是一条独立于 2020/2023 VECC INGA 重分析的历史实验谱系，直接提供转换系数和角分布信息。表 IV 没有给出完整电子/γ联合协方差，也没有逐探测器门谱，因此本页不把它转换成新的统计似然。794.6 keV 的 M1 标签和 1600.6 keV 的负宇称指认属于原作者的综合判断，仍需与 ENSDF 评价、2020 E1 版本和 2023 重标版本逐项对账。

## Competing Interpretations and Limitations

The table reports marginal conversion and angular-distribution quantities without an event-level joint covariance. The M1 label is the original author assignment and must be compared with later E1 and M1/E2 versions without treating the evaluation or this table as a complete likelihood.

## Knowledge Impact and Learning Decision

`supports`: 794.6 keV 的负宇称/M1 解释早于 2020 版本，并有原始转换电子与角分布表支撑。

`limits`: 不能仅凭表 IV 的边际转换系数和角分布系数恢复原始联合拟合，也不能把同一实验中的多个表格行当作独立测量。

## Extracted Pages

- PDF p.229，¹³¹Xe 反应方法与转换电子谱说明
- PDF p.233，Table IV 的 794.6 keV 行
- PDF p.236，Fig. 8 的 1600.6 keV 能级节点
- PDF pp.236–237，¹³¹Xe 高自旋结构讨论

## Human Review

This page is a Codex self-audit and remains `unreviewed`; it does not set
`human-reviewed`.
