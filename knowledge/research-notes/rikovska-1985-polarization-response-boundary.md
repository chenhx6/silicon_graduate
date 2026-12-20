---
type: research-note
title: "Rikovska 1985：线偏振测量的响应分层与混合比迁移边界"
aliases: [Rikovska 1985 polarization response contract, oriented-nuclei Compton polarimeter boundary]
created: 2026-12-20
updated: 2026-12-20
status: active
reasoning_status: provisional
evidence_sources: [rikovska-1985-oriented-nuclei-seven-page-scan]
created_from: "原始偏振实验全文核读与当前 ¹⁹⁰Tl 响应合同对账"
nuclei: [192Pt, 192Os]
observables: [linear-polarization, count-asymmetry, polarimeter-sensitivity, mixing-ratio]
methods: [Compton-polarimetry, gamma-ray-directional-distribution, hyperfine-orientation]
tags: [polarization, response, mixing-ratio, experimental-methods, 190tl-control]
---

# Rikovska 1985：线偏振测量的响应分层与混合比迁移边界

## Research Question

早期取向核线偏振实验能否为当前在束 γ 谱学的偏振响应、混合比和宇称判据提供可迁移的原始约束？

## Research Trigger

¹⁹⁰Tl 1095 keV 的两个独立 campaign 给出竞争的宇称和多极性指认，当前简化响应合同无法裁决。需要补读同类原始偏振实验，核对响应量的定义和迁移条件。

## Grounded Evidence

[[rikovska-1985-oriented-nuclei-seven-page-scan]] 的本地 PDF 共 7 个物理页，印刷页为 355–361。论文使用低温超精细相互作用取向的 $^{192}\mathrm{Ir}/\mathrm{Fe}$ 与 $^{60}\mathrm{Co}/\mathrm{Fe}$，搭建三探测器式、双探测器式和多扇区 Ge(Li) 康普顿偏振计，并以 $^{192}\mathrm{Pt}$、$^{60}\mathrm{Ni}$ 的纯 E2 线进行偏振效率标定（PDF pp.355–360，摘要、第 3 节、第 4.1 节）。

作者将三个量分开定义。取向源计数不对称度为

$$
\Delta=\frac{a(E)N_{\perp}-N_{\parallel}}{a(E)N_{\perp}+N_{\parallel}},
\qquad P_{\mathrm{exp}}=\frac{\Delta}{Q},
$$

其中 $a(E)$ 是随机取向源给出的相对计数效率比，$Q$ 是有效偏振效率。多探测器构型另有符合效率 $\varepsilon_c$，偏振计性能用 $F=Q^2\varepsilon_c$ 表示（PDF pp.357–358，式 (2)–(5)）。

## What the original experiment directly establishes

- 方向分布与线偏振可以联合约束 E2/M1 混合比，尤其能辅助处理仅靠方向分布时留下的两根解（PDF p.355，引言）。
- 偏振计的相对效率、偏振灵敏度和符合效率是不同的响应对象。论文用随机取向源处理相对计数效率，并用已知活度的 $^{152}\mathrm{Eu}$ 源标定效率尺度（PDF pp.357–359）。
- 表 1 报告了 $^{192}\mathrm{Pt}$、$^{192}\mathrm{Os}$ 若干跃迁的混合比。例如 $1.201\to0.416$ MeV 的 $4^+\to4^+$ 跃迁给出 $\delta=+11^{+5}_{-2}$，$0.921\to0.604$ MeV 的 $3^+\to2^+$ 跃迁给出 $\delta=-1.48(2)$，$0.612\to0.296$ MeV 的 $2^+\to2^+$ 跃迁给出 $\delta=+10.4(4)$（PDF p.360，表 1）。这些是本文的一次测量结果与旧数据、模型列的并列比较。

## What changes the current interpretation

这篇原始实验强化了当前 ¹⁹⁰Tl 1095 keV 响应审计中的一条方法约束。偏振符号只有在 $a(E)$、$Q$、计数门、几何和混合多极性均绑定到同一测量合同后才具有可比较意义。它支持保留

1. 计数不对称度层
2. 偏振效率层
3. 线偏振层
4. DCO 或方向分布层
5. 混合比和宇称解释层

的分层结构。

它不提供 ¹⁹⁰Tl 的新谱学证据，也不能把低温取向 Ge(Li) 偏振计的 $Q(E)$ 曲线直接移植到 Clover/IPDCO 或其它在束阵列。当前 ¹⁹⁰Tl 的 Madiba–Pal 冲突仍取决于各自 campaign 的门纯度、几何校正、响应、混合门和联合协方差。

## Provisional Reasoning

Rikovska 的直接贡献是方法学约束。它说明响应层至少包含相对效率、偏振效率、符合效率和计数对象，单一偏振符号不能脱离这些对象完成宇称裁决。这个结论可迁移到响应审计合同，Rikovska 的标定数值和核素级结果不能直接迁移到 Clover/IPDCO。

## Relation to the ¹⁹⁰Tl conflict

[[tl190-1095-parity-gates]] 已显示，固定简化响应合同下 1095.1 keV 的正宇称和负宇称候选可以完全退化。Rikovska 的原始方法链说明，若不显式保留能量相关的相对效率 $a(E)$、有效偏振效率 $Q$ 和门依赖的计数对象，单独使用偏振符号或一个局部响应值不能完成宇称裁决。

这项关系属于方法学迁移和反例控制，不是 ¹⁹⁰Tl 的独立物理证据。Rikovska 的数据来自低温取向源，Madiba/Pal 来自在束重离子实验，三者不能按“偏振实验”标签合并计票。

## Assumptions

- 只把本地 7 个物理页和其中可见的公式、图表、表 1 作为原始证据。
- ¹⁹⁰Tl、Madiba、Pal 与 Rikovska 的反应、装置和响应不视为共享采集。
- 迁移讨论只比较响应对象和证据层，不复用 Rikovska 的 $Q(E)$ 数值。

## Competing Interpretations and Limitations

- 早期论文把表 1 的结果与多个模型列比较。模型列不是新的实验重复，不能替代原始计数或完整拟合似然。
- 图 1–3 给出响应曲线和性能趋势，但没有逐点数值表、事件级谱、峰面积协方差或完整响应矩阵。
- 当前本地 PDF 覆盖印刷页 355–361，印刷页 362 未在文件中出现。本文不把缺失页当成已读内容。
- 论文的低温取向和 Ge(Li) 构型与在束 Clover/IPDCO 几何不同。迁移只能使用其响应分层和误差对象定义，不能复用数值标定。

## Competing Explanations

- 1095 keV 的冲突可能来自真实的不同级联指认。
- 也可能来自门纯度、邻峰、混合比、取向或几何响应差异。
- 当前证据不足以把其中任一项升格为唯一机制。

## Minimum discriminating measurement for future use

若要把该方法学边界用于 ¹⁹⁰Tl 或其它在束数据，至少需要同一 campaign 的目标线与参考线逐门净计数、$a(E)$ 校正、$Q(E)$ 标定、门纯度、取向参数、DCO 角组和混合比分支，并保留它们的共享协方差。只有在共同 nuisance profile 下两种宇称仍产生不同的似然排序时，偏振才可进入实验级宇称判据。

## Transfer Conditions

该方法边界只可迁移到明确记录 $a(E)$、$Q(E)$、$\varepsilon_c$、门选择、几何和多极性约定的实验。跨阵列使用时必须重新建立响应标定和共享协方差。

## Failure Conditions

缺少逐门计数、参考线、门纯度、响应矩阵或协方差时，不能从偏振符号、$Q$ 曲线或模型轨迹得到实验级宇称结论。

## Falsification or Reverse Tests

若 ¹⁹⁰Tl 同一 campaign 的逐探测器、逐角门谱在共同响应和 nuisance profile 下稳定排除一条宇称分支，或获得目标线的独立内转换测量，当前未裁决边界应相应收窄。

## Open Questions

- ¹⁹⁰Tl 1095 keV 是否存在可公开的逐探测器门谱和 producer-level 响应？
- Madiba 的目标线是否能取得四极门 DCO 或内转换系数？
- Pal 的 272 keV 混合门协方差和 1095 keV 图 8 的联合置信域能否恢复？

## Promotion or Rejection History

2026-12-20：以 Rikovska 1985 全部可用物理页为依据建立本页。提升响应分层方法边界，拒绝把该实验作为 ¹⁹⁰Tl 的独立宇称证据。

## Research Status

- 原始来源：`read`，覆盖本地 PDF 全部 7 个物理页。
- 结论类型：方法边界和迁移条件。
- 物理状态：不改变 ¹⁹⁰Tl 的双来源未裁决状态，提升了响应层缺口的可定位性。
- 后续路线：继续等待 ¹⁹⁰Tl 逐探测器/逐角门谱或 producer-level response，再做联合响应拟合。
