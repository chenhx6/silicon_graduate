---
type: research-note
title: "¹⁹⁰Tl 1095.1 keV 连接线的宇称门检验与响应边界"
aliases: [190Tl 1095 parity gates, TL190 parity response]
created: 2026-12-19
updated: 2026-12-20
status: active
reasoning_status: provisional
evidence_sources: [pal-2025-190tl, madiba-2008-190tl-dco-polarization-thesis]
created_from: "bounded conditional response check"
promotion_target: collective-spectroscopy-reading-priorities-20261219
nuclei: [190Tl]
observables: [DCO, linear-polarization, mixing-ratio, gate-response]
tags: [190tl, parity, dco, polarization, magnetic-rotation]
---

# 1095.1 keV 连接线能否单独确定 ¹⁹⁰Tl 的宇称？

## Bibliographic Record

本页回读 [[pal-2025-190tl]] 的 EPJ A 刊版和原图 7–8，并对照 [[madiba-2008-190tl-dco-polarization-thesis]] 的独立采集。两份数据的原始路径、哈希和阅读边界仍以对应 source 页为准。

## Research Trigger

Pal 2025 的 1095.1 keV 宇称指认与独立采集的负宇称路径存在竞争，需要检验当前响应合同是否具备区分力。

## Summary

在 Pal 2025 的 `157°/90°`、`sigma/J=0.3`、相对方位平均和 `delta_272=0.078` 条件下，1095.1 keV 的 `11+` 与 `11-` 候选得到完全相同的局部响应结果。两者均不能拟合刊载偏振中心，因此这个简化响应合同不能裁决宇称。

## Scope and Reading Depth

- Covered scope 为 Pal 2025 表 1、图 7–8、1095.1/272.1/943.3 门关系，及 Madiba 2008 表 6.3 的独立负宇称对照。
- Not covered 为事件级门谱、逐探测器响应矩阵、共同取向分布、完整协方差、原始 PDM 输入和新实验拟合。

## New direct source comparison

Madiba 2008 Table 6.3 directly reports 1095.0 keV as $12^-\to11^-$, M1/E2, with $R_{\mathrm{DCO}}(D)=1.01(6)$ and $A_P=-0.03(2)$. Pal 2025 Table 1 reports 1095.1(5) keV as $11^+\to11^-$, E1, with $R_{\mathrm{DCO}}=1.39(12)$ and $\Delta_{\mathrm{IPDCO}}=-0.05(1)$. These are independent reaction and array lineages.

The energy agreement and opposite parity/multipolarity assignments make Madiba a direct counter-source. The two analyses use different gate geometries, orientation assumptions, and polarization contracts. Madiba lacks a quadrupole-gate DCO for 1095, while Pal's assignment depends on the 272.1-keV mixed gate and a response curve with unresolved competing branches. The current state is therefore an unresolved two-source conflict.

## 1095 keV 对象身份闭合

Madiba Fig. 6.1/Table 6.3 与 Pal Fig. 2/Table 1 的级联端点可以对齐到同一 B1 末态。Pal 将母态列为 1667.0(5) keV、$11^+$，末态约 572.1 keV、$11^-$，因此 1667.0−572.1≈1094.9 keV。Madiba 的 1095.0 keV 线同样接入 Band 1 的 $11^-$ 节点，区别在于把母态标为 $12^-$。两篇的能量与末态闭合支持“同一候选节点”的映射，不能把差异解释成两条相邻但无关的 1095 keV 线。

Madiba 的 944.4 keV 线接在同一 Band 2 负宇称序列的 $13^-	o12^-$ 路径上，Pal 的 943.3 keV 线则接到正宇称 B2 的 $12^+	o12^-$ 路径。944/943 的近能双线和带内 750/272/280 级联仍需逐门峰形与共同响应核验，但 1095 的主要争议对象已闭合。

## Cross-nucleus response calibration control from 135Pr

[[garg-2015-135pr-magnetic-rotation]] 与 [[garg-2019-135pr-polarization-erratum]] 提供同一类 Clover 偏振响应的直接警示。原始 2015 表将 813.3 keV 的不对称度列为 $-0.20(8)$，2019 勘误在能量相关几何不对称校正后改为 $+0.04(3)$，747.5 keV 也由 $-0.05(3)$ 改为 $+0.03(3)$。两条线仍标为 M1+E2。

这项反例说明，1095 keV 的负偏振或正负号不能脱离 $a(E_\gamma)$、Compton 灵敏度 $Q$、门纯度、取向和混合多极性解释。它没有替代 Madiba/Pal 的直接证据，也没有给出 ¹⁹⁰Tl 的新计数或协方差。它把下一步最小响应合同具体化为：同时保留无偏振源的能量相关几何校正、目标线与参考线的逐门净计数、混合门的共同 nuisance，以及每条线的电/磁多极性分支。

## ¹³⁵Pr 偏振勘误作为响应层反例

[[garg-2015-135pr-magnetic-rotation]] 与 [[garg-2019-135pr-polarization-erratum]] 对同一 INGA 采集提供了一个校准控制。Garg 2015 原表给 813.3 keV 的偏振不对称度 $-0.20(8)$，2019 勘误使用能量相关几何校正后改为 $+0.04(3)$；747.5 keV 从 $-0.05(3)$ 改为 $+0.03(3)$。两条线仍列为 M1+E2，勘误没有给出数值混合比、原始平行/垂直计数或联合协方差。

勘误脚注给出 $a(E_\gamma)=1.01229+1.17083\times10^{-6}E_\gamma$，并说明标定来自三个 90° Clover。固定旧中心值和旧计数比的简单代入不能复现勘误的新中心，说明修正至少涉及底层计数重取、校准输入、舍入前数值或具体响应处理，不能被简化为一条代数替换。

这项跨核控制改变了 1095 keV 的最小分析合同。必须把无偏振源得到的 $a(E_\gamma)$、Compton 灵敏度 $Q(E_\gamma)$、逐门计数、门纯度、取向分布和混合多极性作为共同响应层处理。Garg 的 $a(E)$、DCO 角组和偏振不对称度不能移植到 Pal 或 Madiba，¹³⁵Pr 的修正也不能直接改写 ¹⁹⁰Tl 的数据。

## 逐线对象映射：同一峰区还是两条近邻线？

Madiba Fig. 6.1/Table 6.3 与 Pal Fig. 2/Table 1 的共同 B1 锚点是 272.1/272.1 与 280.2/280.1 keV，分别对应 $11^-\to10^-$ 和 $12^-\to11^-$. 在这个共同节点下，1095 keV 的两种赋值都能闭合到同一末态。

| 能区 | Madiba 2008 | Pal 2025 | 当前边界 |
|---:|---|---|---|
| 943/944 | $13^-\to12^-$，M1/E2 | $12^+\to12^-$，E1 | 同一峰候选，母态和多极性冲突 |
| 127/128 | $13^-\to12^-$ | $12^+\to11^+$ | 同一能区竞争赋值 |
| 165 | $15^-\to14^-$ | $13^+\to12^+$ | 能量重合，级联归属冲突 |
| 189 | $14^-\to13^-$ | $14^+\to13^+$ | 能量重合，宇称冲突 |
| 279 | $16^-\to15^-$ | $15^+\to14^+$ | 同一峰候选 |
| 305 | $17^-\to16^-$ | $16^+\to15^+$ | 能量几乎完全相同，结构赋值冲突 |
| 353/355 | Band 2 负宇称线 / Band 4 旁带候选 | 353.3 为 B2，355 属未画出的旁带 | 不能合并成一条 B2 线 |

Madiba 的 750.1 keV 连接线在 Pal 表中没有对应线，Pal 的 756.6 keV 属已知负宇称 E2。两者不能按近能量合并。Madiba 的 1095 上方负宇称链由 305.4、279.1、165.3、189.2/174.4、127.3/143.7 等线组成。Pal 的正宇称链由 305.4、279.4、189.4、165.4、128.3 和 1095.1 组成。

能量网络支持“同一观测峰被不同版本重定母态”的可能性，也保留“近邻未分辨线叠加”的可能性。公开材料没有逐探测器谱、峰拟合协方差、门宽或响应，因此不估计两种可能性的概率。

## Grounded Evidence

本页证据来自 Pal 2025 和 Madiba 2008 原件，计算输入固定于 Pal PDF 与 Fig. 7–8 的哈希。

## Provisional Reasoning

本轮把 1095 的候选宇称、272 门混合比和取向参数作为条件输入，检验响应模型能否形成稳定排序。

## Assumptions

假设 `sigma/J=0.3`、157°/90° 几何、相对方位平均，以及局部 PDM 的 M1/E2 振幅约定。

## Key Results

| ID | claim_kind | evidence_level | locator | direct result |
| --- | --- | --- | --- | --- |
| TL190-1 | experimental-fact | direct | Pal 2025 表 1、图 7–8 | 1095.1 keV `R_DCO=1.39(12)`, `P=-0.395(73)`，272.1 keV 门为 `R_DCO=0.59(3)`, `P=-0.35(4)`。 |
| TL190-2 | experimental-fact | direct | Madiba 2008 表 6.3、图 6.1 | 1095.0 与 944.4 keV 在另一采集中的负宇称指认可作为竞争谱系，不能直接合并响应。 |
| TL190-3 | our-inference | indirect | `system/scripts/tl190_parity_gates.py`、L4 JSON | 当前响应合同下，11+ 与 11− 的最佳局部解相同，均不能拟合 1095 偏振中心。 |

## Conditional Calculation

固定 Pal 论文和 Fig. 7–8 的 SHA-256，复用本轮已完成的局部 PDM response scan。1095 的两个候选均得到 `delta=-2.778`、`R_DCO=1.793`、模型 `P=-0.697`，相对观测的平方根残差约 `5.33`。改变 272 门混合比从 `-0.078` 到 `0.13` 后，两个宇称候选仍保持相同的响应值和排序。

943 keV 的正负候选也共享约 `4.84` 的条件残差。12− 备选连接线约为 `4.70`。这些数字只衡量本轮简化响应合同，不能作为实验显著性或新的宇称指定。

## Competing Explanations

Pal 的正宇称路径、Madiba 的负宇称路径以及响应合同失配是三条竞争解释。

## Transfer Conditions

结果只可迁移到使用同一几何、门混合比和响应约定的局部分析。

## Failure Conditions

缺少事件级响应、逐探测器门谱和联合协方差时，不能把条件残差当作实验显著性。

## Competing Interpretations and Limitations

- Pal 的正宇称路径仍有作者给出的级联闭合、表格和模型背景支持。
- Madiba 的负宇称路径属于独立采集和不同门合同，不能直接作为同一态的独立确认。
- 本轮没有逐事件数据、完整响应矩阵、共同取向分布、`delta_272` 的联合误差或 1095 的原始门谱，因此没有执行实验级联合拟合。
- 负偏振本身不能在当前约定下裁决宇称。模型对相位、E1/M1 符号和几何权重敏感。

## Open Questions

需要同一批事件的逐探测器、逐角组门谱和完整 nuisance profile。

## Falsification or Reverse Tests

最小区分检验是用同一批事件分别取 272、1095、943 的单门和双门谱，保存逐探测器、逐角组净峰及随机窗，联合拟合 `sigma/J`、`delta_272`、方位平均和电磁振幅相位。若两种宇称在共同 nuisance profile 下仍有显著不同的最小似然，才可把 1095 宇称排序提升到实验判断。

## Promotion or Rejection History

2026-12-19，保留为 provisional。当前响应合同未能裁决 1095.1 keV 宇称。

## Reproducibility

从仓库根目录运行 `python3 -B system/scripts/tl190_parity_gates.py`，脚本校验 Pal 原件和 Fig. 7–8 哈希，并回放 `outputs/l4/20261219-tl190-parity-gates.json` 中的固定响应扫描结果。该入口明确标记为 `event_level_refit=false`。

2026-12-20 重新回放并建立[响应合同审计回执](../../outputs/l4/20261220-tl190-1095-response-contract-audit.json)。在
`\sigma/J=0.3`、157°/90°、相对方位平均和 `\delta_{272}=0.078` 条件下，
`11+` 与 `11−` 候选的 `sqrt_chi2`、混合比、DCO 和模型偏振逐项相同。将混合门
混合比扫描到 `-0.078, 0, 0.03, 0.06, 0.078, 0.10, 0.13` 仍保持相同响应。
这验证了当前简化合同的条件退化，不能作为两种宇称的实验级联合似然。

## Agent Self-Audit Triage

P0，响应合同不足以裁决 1095 宇称。独立 Madiba 原始表格已把负宇称/M1-E2路径从推测性替代解释提升为直接报告的竞争指认。当前结果排除了“只把负偏振代入简化模型就能完成宇称判定”的做法。下一步应取得事件级响应或至少逐角、逐探测器门谱。
