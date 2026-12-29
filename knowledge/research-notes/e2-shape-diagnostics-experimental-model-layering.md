---
type: research-note
title: "E2形状判据的实验矩阵元层与模型诊断层"
aliases: [E2 shape diagnostics experimental model layering]
created: 2026-12-20
updated: 2026-12-29
status: ai-draft
reasoning_status: provisional
created_from: "自主续研：对照 Ayangeakaa 2023 直接 Coulomb-excitation 矩阵元与四篇形状判据来源"
evidence_sources: [ayangeakaa-2019-rigid-triaxial-ge76, ayangeakaa-2023-ge76-coulomb-excitation-full, henderson-2019-triaxiality-selenium76, henderson-2020-quadrupole-invariant-convergence, nomura-2016-odd-mass-shape-phase-transitions, rouoof-2025-e2-matrix-elements, frauendorf-2026-tpsm-e2-matrix-elements, lawrie-orce-2025-simple-e2-ratios, poves-2020-limits-assigning-nuclear-shape]
promotion_target: quadrupole-invariant-spin-channel-precedents
tags: [E2-matrix-elements, Coulomb-excitation, GOSIA, quadrupole-invariants, gamma-softness, gamma-rigidity, model-boundary]
---

# E2形状判据的实验矩阵元层与模型诊断层

## Research Trigger

当前库内同时存在四类形状判据。Ayangeakaa 2023 提供直接 Coulomb-excitation 矩阵元，Nomura 2016 使用奇核有限通道 q-invariant，Rouoof 2025 和 Frauendorf 2026 使用 TPSM 矩阵元网络与组态混合，Lawrie–Orce 2025 使用两个 E2 比值提取偶偶核三轴性。需要把实验直接事实、作者解释、模型输出和迁移条件分开，避免把某一层的形状标签当作另一层的测量结果。

## Grounded Evidence

### 直接实验矩阵元

Ayangeakaa 2023 的 76Ge 后续实验使用 208Pb(76Ge,76Ge*)，GRETINA 与 CHICO2，在三束能量和 21 个角区数据上用 GOSIA 拟合。Table III 给出 81 个 E1/E2/E3/M1 reduced matrix elements，另有约 118 个效率校正 γ 强度和外部寿命、分支、混合比约束。实验矩阵元包含符号和不对称误差，作者说明逐元素误差含统计、系统和 cross-correlation 贡献，但完整 joint covariance、原始 GOSIA job 和 producer 文件未公开。

作者由实验矩阵元构造 Fig.10(a) 的形状不变量，并报告实验平均三轴角约 29°、宽度约 2°。这些是拟合矩阵元的派生量与作者解释，不能写成直接测得的内禀 γ 角。

Ayangeakaa 2019 短文报告 103 个 E2/M1 矩阵元的口径，Ayangeakaa 2023 长文报告 81 个 E1/E2/E3/M1 矩阵元。两者是同一实验谱系的不同发表口径，不能把 103 和 81 相加或视为两次独立测量。

### 形状判据方法层

- Nomura 2016 的 q-invariant 是奇核带头到最低五个 (J_0+\Delta J) 态的平均 (B(E2))，受弱耦合/强耦合带结构影响。
- Rouoof 2025 的 TPSM 研究给出完整模型网络和实验可达子集。二阶不变量对符号不敏感，三阶不变量依赖带符号矩阵元和 6j 路径。有限实验覆盖会改变高阶涨落。
- Frauendorf 2026 与 Rouoof 属同一 TPSM 研究链。它明确指出固定平均场 γ-rigid 输入、组态混合后的 γ-soft E2 不变量和 γ-band staggering 可以给出不同标签。
- Lawrie–Orce 2025 用两个 E2 比值提取偶偶转动核三轴性，要求相关 (2^+) 态具有转动性质并满足 (R_{4/2}>2.4)。该方法不能直接迁移到 odd-A 粒子—芯混合体系。

## Provisional Reasoning

同一作者稿的来源和逐项定位见 [[poves-2020-limits-assigning-nuclear-shape]]，对比路径见 [[poves-2020-shape-fluctuation-limits]]，按同一理论工作计。

76Ge 案例说明，直接实验矩阵元网络可以支持低自旋三轴性与形状涨落的定量比较，但“rigid triaxial”仍是作者基于有限不变量、耦合方案和模型比较作出的解释。Poves 2020 的竞争模型表明，同一类实验矩阵元可在不同壳模型空间和形状自由度下得到不同软度解释。 Poves 2020 进一步指出，高阶不变量需要 CI 价空间和 doorway 求和，β/γ 的有效值必须与涨落一起报告。

实验层的稳固结论是矩阵元、符号、拟合输入、外部约束和逐元素不确定度。形状角、γ-soft/γ-rigid 和“刚性”属于由这些量进一步构造的诊断层。odd-Ba 的有限 q-invariant 和 A≈130 的形状/摆动判断都应保留这一层级区分。

## Assumptions

- Ayangeakaa 2023 的 81 个矩阵元是公开表格范围，不等于完整物理 Hilbert 空间。
- GOSIA 逐元素误差包含作者报告的统计、系统和 cross-correlation，但本库没有完整 joint covariance。
- 实验不变量图与 TPSM/CI 计算不具相同输入。Fig.10(a) 是实验矩阵元导出，Fig.10(b,c) 是 jj44b/JUN45 模型结果。
- 同一采集的 2019 短文和 2023 长文按同一 source lineage 处理。

## Competing Explanations

1. 低自旋实验不变量支持真实三轴集体性，但高阶涨落可能受到矩阵元覆盖、符号和协方差影响。
2. γ-band staggering 的 γ-soft/γ-rigid 标签可能由能级排斥和激发 0+ 结构控制，与 E2 不变量标签不同。
3. 壳模型或 TPSM 的组态混合可以改变输出形状诊断，即使平均场形变固定。
4. 形状共存或带混合会使简单 E2 比值和有限 q-invariant 失去唯一解释力。
5. odd-A 粒子—芯重耦合可使有限通道强度变化与整体内禀形状变化脱钩。

## Transfer Conditions

可迁移的是证据分层流程。对于新核素，应依次固定原始矩阵元及其来源、符号合同、拟合误差、矩阵元覆盖、完整/受限不变量、模型输入和竞争解释。

不能直接迁移 76Ge 的实验数值、Lawrie–Orce 的偶偶比值公式、Nomura 的 Eu/Sm 五态平均或 Rouoof/Frauendorf 的偶偶 TPSM 标签到 odd-Ba、135Pr、187Au 或104Pd。

## Failure Conditions

以下情况不能支撑“刚性三轴”或“γ-soft”唯一结论。只使用一个 E2 比值，忽略 (R_{4/2}) 和转动性质。只使用有限五态 q-invariant，忽略完整中间态。只引用 TPSM 形变输入，忽略组态混合输出。把同一实验的短文和长文重复计数。把实验不变量图的宽度当作 joint confidence region。

## Falsification or Reverse Tests

1. 对直接实验矩阵元重建 GOSIA 参数、逐元素协方差和高阶不变量，检验 Fig.10 的形状宽度是否稳定。
2. 对完整与实验可达矩阵元子集分别计算 (Q^2)、(Q^3) 和高阶涨落，报告覆盖敏感性。
3. 对同一 TPSM 波函数关闭准粒子组态混合，检验 γ-rigid 输入到 γ-soft 输出的变化。
4. 对 odd-A Ba 同时计算五态 q-invariant、完整 6j 网络、静态矩和粒子—芯耦合敏感性。
5. 将形状判据与绝对寿命、DCO/偏振、能级连接和带混合一起使用，检验模式标签是否仍具有区分力。

## Open Questions

- 76Ge 长文的完整 GOSIA job 和 joint covariance 能否公开取得？
- odd-Ba 实验矩阵元是否足以支持完整 (Q^3) 网络，而不依赖大量模型补项？
- A≈130 的 E2 网络是否能够区分 γ-soft、TiP、wobbling 和 signature-partner 解释？

## Research Decision

Ayangeakaa 2023 提供了当前形状判据链中最重要的实验锚点。后续学习和写作必须把直接矩阵元、拟合派生不变量和模型形状解释分开记录。有限通道指标只有在覆盖和竞争解释同时报告时才具有可迁移价值。

## Promotion or Rejection History

2026-12-20：接受“直接 Coulomb-excitation 矩阵元是形状判据的实验锚点”。拒绝“实验不变量图的角度和宽度自动等同于完整联合置信区间”以及“TPSM/简单比值形状标签可以直接迁移到 odd-A 体系”的表述。
