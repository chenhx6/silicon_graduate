---
type: source
title: "Rouoof et al. 2025：微观 E2 矩阵元网络与形状不变量"
aliases: [Rouoof 2025 E2 matrix elements, microscopic E2 matrix elements TPSM]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
source_type: theoretical-research
reading_depth: read
title_original: "Microscopic investigation of E2 matrix elements in atomic nuclei"
authors: ["S. P. Rouoof", "Nazira Nazir", "S. Jehangir", "G. H. Bhat", "J. A. Sheikh", "S. P. Rouoof et al."]
journal: "Physical Review C"
year: 2025
volume: 111
pages: "054309"
doi: "10.1103/PhysRevC.111.054309"
arxiv: "2502.18076"
canonical_source: "arXiv:2502.18076 / Phys. Rev. C 111, 054309 (2025)"
citation_key: Rouoof2025_E2MatrixElements
citation_key_origin: doi-and-arxiv
raw_file: "raw/papers/gpt/query/20261106-spin-invariant-precedents/rouoof2025-e2-matrix-elements.pdf"
raw_sha256: "58cd93b84996ece2564c3da472f30e64c7403d5e15592bebb7e28459f41a447e"
raw_storage_status: archived-local
archive_required: true
nuclei: [72Ge, 76Ge, 168Er, 186Os, 188Os, 190Os, 192Os, 194Pt]
models: [triaxial-projected-shell-model, quadrupole-shape-invariants]
observables: [E2-reduced-matrix-elements, Q2, cos3delta, shape-dispersion, gamma-band-staggering]
methods: [Coulomb-excitation-comparison, TPSM, invariant-sum-rules]
tags: [E2-matrix-elements, quadrupole-invariants, configuration-mixing, gamma-softness, gamma-rigidity, finite-network]
---

# Rouoof 2025：微观 E2 矩阵元网络与形状不变量

## Bibliographic Record

S. P. Rouoof 等，*Microscopic investigation of E2 matrix elements in atomic nuclei*，*Physical Review C* **111**, 054309 (2025)，DOI `10.1103/PhysRevC.111.054309`，arXiv `2502.18076`。本页使用本地归档的 24 页作者稿 PDF。

## Scope and Reading Depth

- Completed reading_depth: `read`
- Covered scope: 摘要、TPSM 方法、形状不变量求和规则、E2 矩阵元网络、附录 A1–A8 的表结构、图 1–14、Sec. IV C 的实验可达子集比较、组态混合和结论。
- Not covered: 未重跑 TPSM 或 GOSIA，未重新拟合 Coulomb-excitation 原始数据，也未逐篇重读所有被引用实验文献。
- Coverage caveats: 数值结果是模型和实验矩阵元比较，形状软硬判断依赖矩阵元覆盖、符号约定和模型空间。

## Paper Question and Scientific Motivation

作者系统计算 72Ge、76Ge、168Er、186Os、188Os、190Os、192Os 和194Pt 的 E2 约化矩阵元，研究大规模 E2 网络如何约束四极形状不变量、三轴性和 γ 软度，并检验微观组态混合对宏观形状判据的影响。

## Method and Design Logic

作者使用三轴投影壳模型。固定 Nilsson 形变参数和配对设定生成准粒子构型，投影到好角动量后对角化。E2 矩阵元通过 Wigner–Eckart 和中间态求和构造 Kumar–Cline 型形状不变量。

关键的二阶和三阶不变量可概括为

\[
\langle Q^2\rangle=\frac{1}{2S+1}\sum_R|\langle S\Vert E2\Vert R\rangle|^2,
\]

\[
\langle Q^3\cos3\delta\rangle
=\mp\sqrt{\frac{35}{2}}\frac{1}{2S+1}
\sum_{RT}
\begin{Bmatrix}2&2&2\\S&T&R\end{Bmatrix}
\langle S\Vert E2\Vert R\rangle
\langle R\Vert E2\Vert T\rangle
\langle T\Vert E2\Vert S\rangle.
\]

作者为每个核列出到 (I=10) 的 187 个 E2 矩阵元。为了模拟实验覆盖，又只使用已有 Coulomb-excitation 实验实际测得的矩阵元子集重算不变量。

## Summary

Rouoof 2025 的核心结果是，完整 E2 网络与实验可达子集需要分开处理。矩阵元之间强相关，实验只能获得有限子集。对 76Ge，限制到实验可达子集会改变不变量的涨落，并使模型与实验的比较更接近。作者还发现，多准粒子组态混合可以把固定平均场的 γ-rigid 计算结果转化为 γ-soft 的不变量特征。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | confidence |
|---|---|---|---|---|---|
| R25-MOD-01 | TPSM 计算八个核素的 E2 网络，覆盖 yrast、γ、γγ 和激发 0+ 带，表格列出每核到 (I=10) 的 187 个矩阵元。 | model-result | direct-original | PDF pp.2–4, pp.16–24 Appendices A1–A8 | high |
| R25-INV-01 | (langle Q^2\rangle) 不依赖矩阵元符号，三阶 (langle Q^3\cos3\delta\rangle) 依赖带符号矩阵元和 6j 加权的三段路径。 | method-definition | direct-original | PDF pp.4–5, Eqs.(9)–(16) | high |
| R25-COV-01 | 实验可达子集与完整 187 元素网络的比较显示，有限矩阵元覆盖会改变形状不变量的涨落，尤其影响高阶量。 | model-result | direct-original | PDF pp.12–13, Sec.IV C, Fig.13 and conclusion item 2 | high |
| R25-MIX-01 | 多准粒子组态混合可以使固定三轴平均场的 γ-rigid 结果表现出 γ-soft 的形状不变量特征。 | author-interpretation | direct-original | PDF pp.13–17, conclusion items 1–3,7–8 | medium-high |
| R25-SIGN-01 | 非对角 E2 矩阵元的符号受本征矢相位约定影响，需要固定与实验相同的符号合同。 | methodological-boundary | direct-original | PDF pp.8–10 and Tables A1–A8 | high |
| R25-LIM-01 | 76Ge 等核的实验可达矩阵元子集可能低估 (sigma(cos3delta))，有限覆盖不能直接等同于实际 γ 软度。 | limitation | direct-original | PDF pp.13–17, Figs.12–14 and conclusion | high |

## Nuclear Structure Information

- E2 矩阵元网络能同时约束集体形变幅度、三轴性平均值和形状涨落。
- (langle Q^2angle) 与平均形变幅度相关，(langlecos3deltaangle) 近似反映平均三轴性，(sigma(cos3delta)) 反映三轴形状涨落。
- γ-band 能量 staggering 与 E2 不变量的 γ-soft/γ-rigid 解释并不总是对应。作者在 Ge 和 Os/Pt 体系中保留这种差异。

## Authors' Interpretation

作者认为 TPSM 的微观组态混合能够生成实验中表现为 γ-soft 的不变量与涨落，即使输入平均场使用固定三轴形变。作者同时指出，实验矩阵元数量不足时，有限覆盖本身会影响高阶不变量和软度判断。

## Competing Interpretations and Limitations

- 完整 187 元素网络是模型输出，实验子集是受覆盖限制的比较对象。两者不能混合成一个无条件的实验不变量。
- 二阶不变量对符号不敏感，三阶不变量依赖矩阵元符号、相位和 6j 加权路径。符号合同错误会改变三轴性解释。
- q-invariant 这类有限通道平均 (B(E2)) 不能替代完整 (Q^2/Q^3) 网络。它们对态数截断和自旋通道的敏感性不同。
- 固定 Nilsson (gamma) 与由不变量得到的 γ-soft 不能直接视为矛盾。微观组态混合可以改变最终波函数的不变量分布。
- 这些结果主要来自偶偶 Ge、Er、Os、Pt，不能直接迁移到 odd-A Ba 或 A≈130 实验对象。

## Analytical Reconstruction

| ID | 分析项 | Agent 判断 | Evidence / locator | 反证或适用限制 |
|---|---|---|---|---|
| AR-1 | 有限网络与完整网络 | 实验可达子集可以作为条件诊断，但高阶三次/六次不变量必须显式报告覆盖范围和遗漏路径。 | Sec.IV C, Figs.11–14 | 矩阵元缺失不应以零填充或截断后直接当成完整形状证据。 |
| AR-2 | 与 odd-A q-invariant 的关系 | Nomura 的五态平均 B(E2) 与 R25 的完整 6j 加权不变量是不同观测量。二者可比较覆盖敏感性，不能互相替代。 | Nomura Eq.(8); R25 Eqs.(9)–(16) | odd-A 需要重新定义中间自旋集合、方向约定和粒子—芯算符。 |
| AR-3 | 组态混合边界 | 固定平均场 (gamma) 与最终 γ-soft 不变量可同时成立，因而形状判定应以最终波函数的矩阵元网络为准。 | R25 pp.13–17 | 这仍是模型结果，需要独立实验矩阵元网络支持。 |
| AR-4 | 迁移到 A≈130 | 可迁移的是网络覆盖、符号、6j 权重和子集敏感性审计。Ge/Os/Pt 的具体数值和软硬标签不能迁移。 | R25 pp.12–17 | odd-A Ba、135Pr、187Au 的带结构和可测通道不同。 |

## Knowledge Impact and Learning Decision

- Existing Wiki understanding: Nomura 2016 已限定 q-invariant 的有限通道和弱/强耦合依赖。
- Effect of this source: `supports` distinction between finite-channel proxies and full quadrupole invariants, and `limits` direct shape claims under incomplete E2 coverage.
- Persistence decision: source-only plus research-note update.

## Related Knowledge and Project Relations

| Relation type | Target | Specific relation |
|---|---|---|
| `methodological-bridge` | [[nomura-2016-odd-mass-shape-phase-transitions]] | 将五态平均 q-invariant 与完整 E2 网络/6j 不变量区分开。 |
| `limits` | [[odd-ba-quadrupole-closure-and-spin-channel-redistribution]] | 支持 odd-Ba 研究必须报告通道覆盖、符号合同和完整/受限网络差异。 |
| `foundational-background` | [[quadrupole-invariant-spin-channel-precedents]] | 将集合页中的 R25 选段阅读升级为完整独立 source。 |

## Agent self-audit triage

### P0

P0: none identified. 论文身份、原件哈希和关键公式、Sec.IV C、图 11–14 已核对。

### P1

- 1496 矩阵元的“完整”范围限于作者 TPSM 模型空间和 (I\leq10) 表格，不能写成物理完整 Hilbert 空间。
- 实验子集比较依赖 Coulomb-excitation 矩阵元覆盖。对 76Ge 等核，有限覆盖会改变涨落估计。
- 三阶不变量依赖带符号矩阵元，不能只使用 (B(E2)) 的绝对值。

### P2/P3

- 未重跑作者 TPSM/GOSIA 程序，未独立重建全部实验矩阵元。

## Extracted Pages

- PDF pp.3–5：TPSM 方法、形状不变量公式 Eqs.(9)–(16)。
- PDF pp.8–10：矩阵元表格、符号合同与实验比较。
- PDF pp.12–17：实验可达子集、图 11–14、组态混合和结论。
- PDF pp.16–24：附录 A1–A8，187 个矩阵元表。
