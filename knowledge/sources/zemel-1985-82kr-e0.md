---
type: source
title: "Zemel 等 1985 年用转换电子确认 ⁸²Kr 的两个激发 0⁺ 态"
aliases: ["Zemel 1985 E0","1985Ze03"]
created: "2026-12-19"
updated: "2026-12-19"
status: active
source_type: journal-article
reading_depth: read
title_original: "E0 transitions in 82Kr"
authors: ["A. Zemel","T. Hageman","J. J. Hamill","J. van Klinken"]
journal: "Physical Review C"
year: 1985
volume: "31"
issue: "4"
pages: "1483–1489"
doi: "10.1103/PhysRevC.31.1483"
canonical_source: "doi:10.1103/PhysRevC.31.1483"
citation_key: zemel_1985_82kr_e0
language: en
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "APS 刊版首尾、摘要及 Crossref 的题名、四位作者、卷页和 DOI 一致。"
raw_file: "raw/papers/gpt/query/20261219-kr82-2172/e0/zemel.pdf"
raw_sha256: d55b9209e22bcba889b364d7bad6b61a387f45d04bad6dceabd14bec04fcc69b
manifest_file: "raw/papers/gpt/query/20261219-kr82-2172/e0/manifest.json"
manifest_sha256: fcd9b21ef716ef1a9872fd5792f4fe5b64255a1cb0c3454b6c30d1a8cfff3e73
raw_storage_status: archived-local
archive_required: true
nuclei: ["82Kr","82Rb"]
methods: ["conversion-electron spectroscopy","mini-orange spectrometer"]
observables: ["E0 strength","K conversion intensity"]
tags: ["82kr","conversion-electron","electric-monopole","spin-assignment"]
---

# 1488 与 2172 keV 的 E0 强度来自哪些计数？

## Summary

mini-orange 电子谱使 1488 和 2172 keV 两个激发态到基态的 E0 分量可辨。作者用此确定两个态的 $0^+$ 指认，尤其加强了对 1488 态的认识。**对 2172 直接量得的是相邻 K 转换电子线之比**，单极强度还要用 γ 标定、电子因子和寿命或 E2 强度。

## Bibliographic Record

A. Zemel 等，*Physical Review C* **31**，1483–1489（1985）。[原刊七页](<../../raw/papers/gpt/query/20261219-kr82-2172/e0/zemel.pdf>)与[书目核对清单](<../../raw/papers/gpt/query/20261219-kr82-2172/e0/manifest.json>)。1985 年 4 月发表，早于 [[brussermann-1985-82kr-coulomb]] 的刊期。第 1488 页致谢和文献 [7] 明确作者已获得其前期结果。

## Scope and Reading Depth

- Covered scope 为引言、制源与谱仪设计、图 1–4、第 1485–1488 页的标定、强度、模型边界及结论。核对第 1488–1489 页的关键引文。
- Not covered 包括原谱逐道拟合、薄源能损的重新模拟及未附的私人通讯。

## Key Results

| ID | claim_kind | evidence_level | locator |
| --- | --- | --- | --- |
| SOURCE-1 | experimental-fact | direct | Covered scope and key result paragraphs in this source page |


| ID | 来源定位 | 直接记录及作者解释 |
|---|---|---|
| Z85-S | 第 1484–1485 页 §II、图 2–4 | 用 ⁸²Sr 供给 ⁸²Rb 基态衰变，同时记录单谱、正电子符合和随机符合。正电子阈值和不同支路的俘获比例改变选择效率。2168 线在符合谱中受抑，因此定量取单谱。 |
| Z85-R | 第 1486 页 §III | $R_2=I_K(1488)/I_K(1475)=0.31(3)$，$R_3=I_K(2172)/I_K(2168)=4.1(1.0)$。后一对未充分分开，拟合对峰心敏感，另用传输曲线和预期 2168 产额交叉核对。 |
| Z85-X | 第 1485–1486 页 | 自测 $I_\gamma(2168)/I_\gamma(776)=2.64(11)\times10^{-3}$，取 $\Omega_K(2172)=1.42\times10^9$ s⁻¹，给 $X_{311}=0.097(24)$，每次 ⁸²Rb 衰变的 2172 K 电子产额为 $1.4(3)\times10^{-7}$。 |
| Z85-M | 第 1487–1488 页 | 作者据 1488 态的弱 E0、E2 和衰变性质讨论非集体成分。激发态的具体波函数和配对振动贡献仍有模型依赖。 |

Z85-S、R 为单次实验的直接记录，Z85-X 为该实验与外加标定共同导出，Z85-M 为作者解释。第 1486 页 $X_{211}=0.0181(21)$ 中 E2 参照线为 711，$X_{311}$ 中为 1395。这里的 $R_3$ 与以 **1395** 的 K 电子作分母的 $q_K^2$ 含义不同。

## Analytical Reconstruction

由第 1486 页的系数，$0.0237\times4.1=0.09717$，$3.34\times10^{-8}\times4.1=1.37\times10^{-7}$。每百次衰变约 $1.4\times10^{-5}$，与 [[tuli-browne-2019-82kr-ensdf]] 的 ⁸²Rb 基态衰变表第 5 页吻合。图 2 的光子布居部分取自文献 [3] 即 [[meyer-1983-82kr-spectroscopy]]，不再计为独立的 697/1395 测定。

第 1488 页末段模型比较写 0.095，本文取第 1483 页摘要和第 1486 页实测换算的一致值 0.097(24)。正文明确 2168 的混合多极性，估算忽略了它的 E0 分量，故对未经复核的校准迁移保留中等置信度。

## Knowledge Impact and Learning Decision

该测量加强 [[rajbanshi-2021-82kr-critical-point]] 的跨版本态匹配约束。[[kr82-2172-lifetime-and-e0]] 对照两个年代的汇编和独立寿命时保留电子谱的共同来源。单见 E0 可以支持 0⁺ 指认，形状混合的定量分解还需电荷半径或独立矩阵元。

## Agent self-audit triage

- P0，Z85-R、X。已核分母、每次与每百次的单位，原刊定位置信度高。重估绝对强度需重新处理 2168 双峰、壳层系数和 1395 标尺。
- P1，Z85-S、M。正电子符合和单谱有不同的选择性。要区分配对振动、组态混合及普通集体振动，需同时解释 1488 和 2172 两态的 E0、E2。

## Extracted Pages

第 1484 页图 2 给部分布居，第 1485 页图 3–4 比较两类谱，第 1486 页两栏列出标定链。

## Competing Interpretations and Limitations

The page records the directly read measurements and the limits of the available original material. Shared experimental lineage, missing peak-fit inputs, evaluation reuse and model-dependent reconstruction are not independent evidence.
