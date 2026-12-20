---
type: research-note
title: "E2矩阵元网络覆盖与有限通道形状判据边界"
aliases: [quadrupole invariant network coverage boundary]
created: 2026-12-20
updated: 2026-12-20
status: ai-draft
reasoning_status: provisional
created_from: "自主续研：完整回读 Rouoof 2025 并对照 Nomura 2016 奇核 q-invariant"
evidence_sources: [rouoof-2025-e2-matrix-elements, nomura-2016-odd-mass-shape-phase-transitions, quadrupole-invariant-spin-channel-precedents]
promotion_target: quadrupole-invariant-spin-channel-precedents
tags: [E2-matrix-elements, quadrupole-invariants, finite-channel, configuration-mixing, gamma-softness, odd-mass]
---

# E2矩阵元网络覆盖与有限通道形状判据边界

## Research Trigger

Nomura 2016 用最低五条 (J_0+\Delta J) 跃迁的平均 (B(E2)) 定义奇质量核 q-invariant。Rouoof 2025 则用完整或实验可达的 E2 矩阵元网络构造 Kumar–Cline 型二阶、三阶不变量。需要明确这两类量能否互相替代，以及有限矩阵元覆盖和组态混合如何改变 γ-soft/γ-rigid 判断。

## Grounded Evidence

Rouoof 2025 对八个核素计算每核到 (I=10) 的 187 个 E2 矩阵元，并用实验可达子集重复计算形状不变量。二阶不变量依赖矩阵元绝对值，三阶不变量依赖带符号矩阵元和 6j 加权的三段路径。作者指出，实验子集会改变高阶不变量的涨落，尤其影响 (sigma(\cos3\delta))。

作者还显示，固定平均场三轴参数并不阻止最终不变量呈现 γ-soft 特征。多准粒子组态混合会改变最终波函数的矩阵元网络，从而改变平均三轴性和涨落。

Nomura 2016 的 q-invariant 只对最低五个 (J_0+\Delta J) 跃迁取平均，且 (\Delta J=1) 或2。作者明确指出其质量数趋势依赖弱耦合/强耦合带结构。

## Provisional Reasoning

有限通道 q-invariant、完整 (Q^2/Q^3) 不变量和静态四极矩是不同层次的观测量。有限通道强度饱和只能说明选定通道在该模型或数据范围内占主导，不能证明所有允许中间态已经覆盖。三阶不变量还需要符号和相位合同，不能从无符号 (B(E2)) 直接重建。

组态混合可以在固定输入 (gamma) 的模型中产生 γ-soft 的最终矩阵元分布。因此“固定平均场 γ-rigid”与“输出不变量 γ-soft”可以同时成立，二者比较对象不同。

## Assumptions

- Rouoof 的 187 元素网络限于作者的 TPSM 模型空间和 (I\leq10) 表格，不代表完整物理 Hilbert 空间。
- 实验可达子集来自已有 Coulomb-excitation 矩阵元覆盖，缺失项不能默认等于零。
- Nomura 的五态平均是作者定义的有限通道指标，不能改写成完整四极不变量。
- odd-A Ba 或 A≈130 迁移时需要重新确定中间自旋集合、方向约定、有效电荷和粒子—芯耦合。

## Competing Explanations

1. 有限通道的稳定变化可能来自粒子—芯重耦合，而不是整体内禀形状变化。
2. 完整三阶不变量的抵消可能来自符号和组态混合，而不是 γ 角本身越过某个临界值。
3. 实验子集造成的低涨落可能是覆盖截断，也可能反映真实集体简化，需要用完整网络或独立观测区分。
4. γ-band staggering 与 E2 不变量可以给出不同软硬标签，不能强行统一。

## Transfer Conditions

可迁移的是审计流程。任何有限通道形状指标都应同时报告通道定义、态数截断、方向约定、符号合同、完整网络对照和模型空间。对 odd-Ba，应把最低五态 q-invariant 与完整允许 (J_a,J_b) 的 6j 求和并列计算。

不能迁移 Rouoof 的具体核素数值、\(gamma\) 标签或 187 元素覆盖比例。偶偶 Ge/Os/Pt 的网络也不能直接替代 odd-A Ba 的粒子—芯电磁算符。

## Failure Conditions

若把五态平均 (B(E2)) 直接称为完整形状不变量，或用有限实验子集的低涨落宣称 γ-rigid/γ-soft 已被唯一确定，结论超出原始文献支持范围。若忽略三阶矩的带符号路径和本征矢相位，也不能进行可靠的三轴性比较。

## Falsification or Reverse Tests

1. 对同一 odd-A Hamiltonian 同时计算五态 q-invariant、完整 (Q^2/Q^3) 和逐通道覆盖比例，检查它们是否给出相同的质量趋势。
2. 随机或定向删去实验可达矩阵元，观察 (sigma(\cos3\delta)) 和平均三轴性对覆盖的敏感度。
3. 固定平均场 (gamma)，逐步关闭多准粒子混合，检验 γ-soft 不变量是否随混合强度改变。
4. 将 E2 不变量与 gamma-band staggering、静态四极矩和绝对寿命并列，检验单一指标能否被竞争机制同样重现。

## Open Questions

- odd-Ba 的最低五态 q-invariant 在补齐所有允许中间自旋后是否保持趋势？
- 135Ba/137Ba 的静态矩分支和第一 (15/2) 态 E2 网络能否形成实际联合检验？
- A≈130 的 wobbling、TiP 和 signature-partner 争议中，E2 网络覆盖是否足以区分模式？

## Research Decision

Rouoof 2025 提供了对当前 odd-Ba 有限通道研究最直接的限制。后续计算和写作必须把有限 q-invariant、完整四极不变量、实验子集和组态混合明确分层，不能把它们合并成一个形状坐标。

## Promotion or Rejection History

2026-12-20：接受“实验可达矩阵元子集会改变高阶不变量和形状涨落判断”的原始文献结论。拒绝“有限五态 q-invariant 已等价于完整内禀形状不变量”的表述。
