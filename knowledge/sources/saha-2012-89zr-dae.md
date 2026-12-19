---
type: source
title: "Saha 等（2012）⁸⁹Zr 高自旋负宇称态的 1558 keV 门谱与壳模型比较"
aliases: ["Experimental Investigation Shell Model Excitations of 89Zr up to High Spin and its Comparison with 88,90Zr", "Saha 2012 89Zr DAE 57"]
created: 2026-12-19
updated: 2026-12-19
status: active
source_type: conference-paper
reading_depth: deep-read
title_original: "Experimental Investigation Shell Model Excitations of 89Zr up to High Spin and its Comparison with 88,90Zr"
authors: ["S. Saha", "R. Palit", "J. Sethi", "T. Trivedi", "P.C. Srivastava", "S. Kumar", "B.S. Naidu", "R. Donthi", "S. Jadhav", "D.C. Biswas", "U. Garg", "A. Goswami", "H.C. Jain", "P.K. Joshi", "G. Mukherjee", "Z. Naik", "S. Nag", "V. Nanal", "R.G. Pillay", "S. Saha", "A.K. Singh"]
booktitle: "Proceedings of the DAE Symposium on Nuclear Physics"
year: 2012
volume: 57
pages: "360--361"
language: en
edition: published
canonical_source: "S. Saha et al., Proceedings of the DAE Symposium on Nuclear Physics 57 (2012), 360–361."
citation_key: "saha_2012_89zr-shell-excitations"
public: true
identity_verified: true
bibliography_verified: true
bibliography_basis: "印 360 原题、21 项署名和单位，印 360–361 页眉卷年、会议录页脚与清单中 INSPIRE 原件。保留原题 Investigation Shell 和两项 S. Saha。"
raw_file: "raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/saha-89zr-dae-2012.pdf"
raw_sha256: "42c1012d22927ff4bfe762f2b39481fc549ebb58cd47c05571e245b5f13ea3e5"
raw_storage_status: archived-local
archive_required: true
nuclei: ["89Zr", "88Zr", "90Zr"]
reaction: "80Se(13C,xn)88,89,90Zr"
reaction_basis: "印 360 直接给出 13C + 80Se 和三个 Zr 产物。各 xn 道按完全熔合、仅蒸发中子推定。"
beam: "13C"
target: "80Se"
reaction_channels: ["80Se(13C,4n)89Zr", "80Se(13C,5n)88Zr", "80Se(13C,3n)90Zr"]
residual_nuclei: ["89Zr", "88Zr", "90Zr"]
experiments: [TIFR-BARC, INGA]
models: [shell-model, JUN45, jj44b]
observables: ["coincidence spectrum", "angular distribution", "directional correlation", "linear polarization", "excitation energy"]
methods: [gamma-gamma-coincidence, MARCOS, Compton-polarimetry]
tags: [89zr, n49, negative-parity, shell-model, dae]
---

# ⁸⁹Zr 的 1558 keV 门谱与负宇称态

## Summary

Saha 等报告了 ⁸⁹Zr 的在束谱学测量及两套壳模型计算。印 361 图 1 给出 **1558 keV 单门符合谱**，作者据此讨论负宇称态及其与正宇称态的连接。文末预告另行展示 ⁸⁸Zr、⁹⁰Zr 的新增偏振数据和三核高自旋比较。

## Bibliographic Record

S. Saha 等，*Experimental Investigation Shell Model Excitations of 89Zr up to High Spin and its Comparison with 88,90Zr*，DAE 核物理会议录 **57**（2012），360–361。按印 360 原题保留 “Investigation Shell” 的语序。第 1 和第 20 项署名均为 S. Saha，分别标单位 1（TIFR）和 6（SINP）。[会议稿原件](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/raw/saha-89zr-dae-2012.pdf)的 137531 字节和 SHA-256 与[归档清单](../../raw/papers/gpt/query/20261213-pado-se-sort-provenance/manifest.json)相符。

## Scope and Reading Depth

- **Covered scope**　通读印 360–361 引言、第 I–III 节和文献 [1]–[7] 题录，放大核唯一的图 1 及图注。全文无表、能级纲图或逐态计算图。
- **Not covered**　缺时间戳事例、原始矩阵、偏振计数、逐态能量和壳模型输入文件。学位论文、后续讲稿及预告材料均在本次阅读范围外。

## 实验与研究问题

印 360 引言以 $N=49$ 的单中子空穴为起点，考察邻近闭壳的高自旋激发和奇中子与偶偶核芯的耦合。第 I 节记载 Mumbai Pelletron Linac 的 50 MeV ¹³C 束轰击约 800 μg/cm²、蒸镀在 Au 衬底上的 ⁸⁰Se。文中直接给出入射组合和三种产物。若假设完全熔合后仅蒸发中子，复合核质量数为 93，⁸⁹Zr、⁸⁸Zr、⁹⁰Zr 分别对应 4n、5n、3n。页首各道是据守恒关系补出的条件标记。

INGA 的 18 台反康普顿四叶探测器通过 Pixie-16 记录二重及以上符合。MARCOS 按时间戳分选出双 γ 矩阵和三 γ 立方体。作者报告以角分布、方向关联和偏振判别自旋宇称，90° 的 4 台四叶探测器各作康普顿偏振计（印 360 右下至 361 左栏）。

## Key Results

| ID | 可追溯的判断 | claim_kind | evidence_level | locator | source_independence | confidence |
|---|---|---|---|---|---|---|
| Zr1 | 作者报告 ⁸⁹Zr 激发能达约 10 MeV，自旋达约 $37/2\,\hbar$。这是全谱覆盖，文中未列最高负宇称态的逐态指认。 | experimental-fact | direct | 印 361 §II 左栏首段 | single | medium |
| Zr2 | 图 1 将 1558 keV 门内的峰归于负宇称态间跃迁。正文还提及与正宇称态的连接，未逐线指定连接支。 | experimental-fact | direct | 印 361 图 1、图注及 §II 左栏 | single | medium |
| Zr3 | JUN45 和 jj44b 均已用于计算。作者称总体符合，特别指出 JUN45 对 $J>15/2$ 的负宇称态给出小于 100 keV 的能量偏差。 | model-result | indirect | 印 361 §II 右栏，文献 [6,7] | single | low |
| Zr4 | 作者由壳模型式激发延续推测球形结构保持至所见最高自旋，强调 $Z=40$ 之外的价质子激发。 | author-interpretation | indirect | 印 361 §II 跨栏段 | single | low |
| Zr5 | 单门峰标可组成四组精确到整数 keV 的能量和，级联次序仍有多解。 | our-inference | indirect | 印 361 图 1，见下方复算 | single | medium |

**图 1 的可读范围。** 横轴为 γ 能量，纵轴为计数。15 个标峰按能量排序为 177、207、215、270、508、533、589、675、748、807、971、1504、1774、1944、2121 keV。207 的引线指向 215 附近较弱的峰，1504 峰接近基线。1558 是选门能量。图中没有峰面积误差、双门顺序或各线电磁属性。

**模型与预告。** 印 361 右栏列出 28–50 价空间 $1p_{3/2},0f_{5/2},1p_{1/2},0g_{9/2}$。两套相互作用共用该空间和实验谱，文献 [7] 标为未发表。文中没有逐态残差、波函数或跃迁矩阵元。第 I 节已报告同时观测到 ⁸⁸Zr 和 ⁹⁰Zr，第 II 节末的将来时只预告邻核新偏振结果和高自旋比较。

## Analytical Reconstruction

用图 1 的 15 个整数峰标枚举 105 对不同峰，恰有四个和仍在峰标集合中（keV）。

- 177 + 1944 = 2121
- 215 + 533 = 748
- 270 + 1504 = 1774
- 533 + 971 = 1504

这些算术等式允许不同的级联安排或真符合相加解释，整数舍入也可能产生巧合。例如若 177 和 1944 是串联两步、2121 为同初末态的直接支，则在 1558 门上再加 177 门应保留 1944，排斥该 2121 直接支。可再用 1558 与 1944 双门反查 177，并改变晶体相加条件检验求和污染。单门同时见峰无法决定先后或宇称。

## Competing Interpretations and Limitations

同一门下的峰可能来自不同级联。要从共同出现推进到级联次序，需要互门或三重符合，并核对偏振与能级差。

## Knowledge Impact and Learning Decision

[[pado-se-sort-provenance-20261213-source]] 用 Zr 实验核对装置来源。本页补出门谱、角信息的实际披露程度和模型比较范围。⁸⁰Se 在这里是靶核，MARCOS 的使用记录仅适用于该次采集。按 [[gamma-spectroscopy-counting-and-inference]] 的互符合和本底要求，保留为单篇来源。

## Agent self-audit triage

- **P0 · downgraded**　Zr1–Zr2 仅支持作者报告的覆盖范围和门谱。逐线宇称须回查互门、角分布系数、偏振不对称及响应标定。邻核比较需取得 §II 末预告的实际数据，避免把题名当成比较结果。
- **P1 · blocked-needs-source**　Zr3–Zr4 的 100 keV 只属作者对 JUN45 的概述。需逐态对照表检验偏差及选态范围，再用寿命、四极矩或绝对 E2 强度区分近球形组态与形变混合。

## Extracted Pages

印刷第 360 页实验条件、第 361 页图 1 和第 II 节的比较范围。与 [[gamma-gamma-coincidence]] 的选门原则配合使用。
