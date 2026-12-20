---
type: source
title: "Nomura et al. 2016：奇质量核形状相变的谱学标志"
aliases: [Nomura 2016 odd-mass shape phase transitions, odd-mass q-invariant]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
source_type: theoretical-research
reading_depth: read
title_original: "Signatures of shape phase transitions in odd-mass nuclei"
authors: ["K. Nomura", "T. Nikšić", "D. Vretenar"]
journal: "Physical Review C"
year: 2016
volume: 94
pages: "064310"
doi: "10.1103/PhysRevC.94.064310"
arxiv: "1610.00469v2"
canonical_source: "arXiv:1610.00469v2 / Phys. Rev. C 94, 064310 (2016)"
citation_key: Nomura2016_OddMassShapePhaseTransitions
citation_key_origin: doi-and-arxiv
raw_file: "raw/papers/gpt/query/20261106-spin-invariant-precedents/nomura2016-arxiv1610-00469.pdf"
raw_sha256: "817ed7f1fcfe43861bff8fe96929eb22536a0dd1833cfcefc08675585edf711f"
raw_storage_status: archived-local
archive_required: true
nuclei: [147Eu, 149Eu, 151Eu, 153Eu, 155Eu, 147Sm, 149Sm, 151Sm, 153Sm, 154Sm, 155Sm]
models: [SCMF, IBFM, particle-core-coupling]
observables: [B(E2), excitation-energy, spectroscopic-quadrupole-deformation, separation-energy]
methods: [odd-mass-IBFM, quadrupole-shape-analysis, differential-observable]
tags: [odd-mass, shape-phase-transition, q-invariant, gamma-softness, finite-spin]
---

# Nomura 2016：奇质量核形状相变的谱学标志

## Bibliographic Record

K. Nomura、T. Nikšić 和 D. Vretenar，*Signatures of shape phase transitions in odd-mass nuclei*，*Physical Review C* **94**, 064310 (2016)，DOI `10.1103/PhysRevC.94.064310`，arXiv `1610.00469v2`。本页使用本地归档的 15 页作者稿 PDF。

## Scope and Reading Depth

- Completed reading_depth: `read`
- Covered scope: 摘要、模型 Hamiltonian、SCMF 到 IBFM 参数映射、E2 算符、奇 Eu/Sm 低能谱、形变与方差、q-invariant 定义、能量和跃迁指标、差分量 Eq.(11)、图 8–13 以及结论。
- Not covered: 未重跑作者 SCMF/IBFM 程序，未重新拟合实验谱和完整引用文献。
- Coverage caveats: 数值和趋势均是作者模型结果，实验比较用于校准与背景，不能直接转换为 odd-Ba 的实验结论。

## Paper Question and Scientific Motivation

作者研究奇质量 Eu 和 Sm 同位素在 (N\approx90) 附近的球形到轴对称形变相变，关注未配对核子对偶偶核芯形变转变位置和谱学信号的影响。研究对象覆盖 (A=147)–155 的奇 Eu/Sm 以及 146–154 的偶 Sm 核芯。

## Method and Design Logic

作者用受约束 SCMF 计算得到偶偶核芯能量面、单粒子能量和占据概率，再映射到粒子—芯耦合 IBFM。奇核 Hamiltonian 由玻色子芯、单费米子和玻色子—费米子相互作用组成。E2 算符写成

\[
T(E2)=e_B Q_B+e_F Q_F,
\]

其中 (e_B) 用偶偶核芯的实验 (B(E2;2_1^+\to0_1^+)) 标定，(e_F=1.0\,eb) 固定。这个设计把形变演化、粒子—芯重耦合和电磁跃迁放在同一模型空间中。

## Summary

Nomura 2016 的核心结果是，奇核的形状相变信号需要结合形变波函数、谱能量、带结构和电磁跃迁共同判断。作者定义的 q-invariant 是带头到最低若干 (J_0+\Delta J) 态的平均 (B(E2))，其中 (\Delta J=1) 或 2，取最低五条跃迁。作者明确指出，q-invariant 的质量数趋势取决于带属于弱耦合还是强耦合系统学，因此它不能脱离带结构直接当作普适的内禀形变坐标。

## Key Results

| ID | 陈述 | claim_kind | evidence_level | locator | confidence |
|---|---|---|---|---|---|
| N16-MOD-01 | 奇核 Hamiltonian 由玻色子芯、单费米子和玻色子—费米子耦合组成，参数由 SCMF 映射并对低能谱作有限调整。 | model-definition | direct-original | PDF pp.3–4, Eqs.(1)–(6) | high |
| N16-E2-01 | E2 算符包含玻色子和费米子两部分，(e_B) 由偶偶芯实验 (B(E2)) 标定，(e_F=1.0,eb)。 | model-definition | direct-original | PDF p.4, E2 operator paragraph | high |
| N16-Q-01 | q-invariant 定义为带头 (J_0) 到最低 (n=5) 个 (J_0+\Delta J) 态的平均 (B(E2))，\(\Delta J=1\) 或 2。 | author-defined-observable | direct-original | PDF p.9, Eq.(8) | high |
| N16-Q-02 | q-invariant 的趋势随弱耦合/强耦合带结构而变。奇 Sm 负宇称带的 \(\Delta J=1\) 与 \(\Delta J=2\) 通道可出现不同质量数趋势。 | model-result-and-author-interpretation | direct-original | PDF pp.10–11, Fig.10 and discussion | high |
| N16-DIFF-01 | 作者用相邻质量数的差分量 \(\delta O\) 识别转变区域，差分对形变、方差、q-invariant、激发能和分支比均可在 A=151 或153附近出现不连续。 | model-result | direct-original | PDF pp.12–13, Eq.(11), Figs.11–13 | medium-high |
| N16-LIM-01 | 形变参数 \(\beta\) 是理论分析量而非直接观测量，q-invariant 仍依赖带选择、\(\Delta J\) 通道和最低五态截断。 | limitation | direct-original | PDF pp.8–13 | high |

## Nuclear Structure Information

- 研究的奇 Eu/Sm 体系从振动样弱耦合谱逐渐过渡到轴对称强耦合谱。
- 153Sm 附近同时出现弱耦合的 \(\Delta J=2\) 序列和强耦合的 \(\Delta J=1\) 序列，说明带结构会影响电磁指标的趋势。
- 形变波动在转变核附近增大，作者用 \(\Delta\beta\) 和能量面软度共同描述这一点。

## Authors' Interpretation

作者把 A=151 或153附近多个谱学量的差分不连续解释为与球形到轴对称形变相变相关的信号。该解释依赖 SCMF 形变面、IBFM 粒子—芯映射和带结构识别。它没有把单个 q-invariant 视为独立的形状相变证明。

## Competing Interpretations and Limitations

- q-invariant 是有限通道平均 (B(E2))，它与完整四极不变量的关系需要额外证明。
- \(\Delta J=1\) 和 \(\Delta J=2\) 通道会对弱耦合/强耦合带产生不同响应，跨核比较时不能混用。
- 取最低五个态是作者的定义和数值选择。通道饱和并不等于完整模型空间覆盖。
- 玻色子有效电荷由偶偶核芯标定，奇核费米子有效电荷固定为 1.0 eb，算符和波函数的系统误差不能由谱能量拟合消除。
- 这些结果来自 Eu/Sm 模型体系，不能直接迁移到 104Pd、Cd 或 A≈130 odd-A 核素。

## Analytical Reconstruction

| ID | 分析项 | Agent 判断 | Evidence / locator | 反证或适用限制 |
|---|---|---|---|---|
| AR-1 | 有限通道判据 | q-invariant 可以作为同一模型合同内的结构指标，但必须与带结构、\(\Delta J\) 和态数截断一起报告。 | Eq.(8), Figs.10–11 | 单个通道的稳定趋势不能等价于完整四极不变量。 |
| AR-2 | 向上/向下 B(E2) | 比较不同方向的 B(E2) 时必须使用 Wigner–Eckart 简并因子，不能直接把反向衰变强度当成激发方向强度。 | E2 transition definition, Eq.(8) | 需要相同初末态和统一方向约定。 |
| AR-3 | 迁移到 odd-Ba | 可迁移的是“通道分层和适用条件审计”方法。Nomura 的 Eu/Sm q-invariant 数值和相变位置不能直接迁移。 | PDF pp.8–13 | odd-Ba 的 (J=11/2) 通道、芯映射和实验覆盖不同。 |
| AR-4 | 反向检验 | 若 q-invariant 被用作形状相变证据，应同时检查 \(\Delta\beta\)、激发能、\(\Delta J\) 两类 B(E2) 和带结构是否在同一质量区间变化。 | Figs.8–13 | 只匹配某个 q-invariant 会留下模型选择和通道重分配替代解释。 |

## Knowledge Impact and Learning Decision

- Existing Wiki understanding: 既有奇 Ba 研究需要区分完整四极不变量、有限通道 q-invariant、静态矩和粒子—芯重耦合。
- Effect of this source: `supports` the finite-channel applicability boundary and `limits` direct use of q-invariant as a universal shape coordinate.
- Persistence decision: source-only plus research-note update.

## Related Knowledge and Project Relations

| Relation type | Target | Specific relation |
|---|---|---|
| `methodological-bridge` | [[quadrupole-invariant-spin-channel-precedents]] | 将集合页中的 N16 选段阅读升级为独立完整 source，补充 q-invariant 的定义和 odd-A 适用条件。 |
| `limits` | [[odd-ba-quadrupole-closure-and-spin-channel-redistribution]] | 支持有限通道与完整四极矩分开记录，不能把五态平均直接升级为内禀形状。 |
| `foundational-background` | [[gamma-soft-deformation]] | 提供奇质量核中软势面、耦合极限和谱学变化的原始理论先例。 |

## Agent self-audit triage

### P0

P0: none identified. 原件身份、版本、关键公式和主要图表已核对。

### P1

- q-invariant 只在作者定义的 Eu/Sm、IBFM 和最低五态合同内使用。迁移到 odd-Ba 之前需要重新核对自旋通道、算符标定和实验覆盖。
- 作者的 QPT 结论是模型结果与已知谱学的综合解释，不能作为独立实验相变定位。

### P2/P3

- 未重跑作者程序，也未逐条重分析其引用的实验原文。

## Extracted Pages

- PDF pp.3–4：IBFM Hamiltonian、SCMF 映射和 E2 算符。
- PDF p.9：Eq.(8) q-invariant 定义。
- PDF pp.10–11：Eu/Sm q-invariant、带结构和激发能趋势。
- PDF pp.12–14：差分量 Eq.(11)、图 11–13 和结论。
