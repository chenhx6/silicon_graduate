---
type: research-note
title: "187Au 角分布与偏振的分支比较及旧符号判据更正"
aliases: [wobbling-dual-root-degeneracy-and-polarization-disambiguation, wobbling dual root polarization 187Au 135Pr, Day27 wobbling dual root]
created: 2026-10-30
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
evidence_sources: [sensharma-2020-longitudinal-wobbling-187au, guo-2022-low-spin-wobbling-187au, matta-2015-transverse-wobbling-135pr, lv-2022-evidence-against-wobbling-135pr, sensharma-2026-evolution-chirality-transverse-wobbling-135pr, odegard-2001-evidence-wobbling-163lu, jensen-2002-second-phonon-wobbling-163lu]
created_from: Day 27 continuation study; system/scripts/day27_wobbling_dual_root_polarization_study.py
tags: [wobbling-motion, longitudinal-wobbling, signature-partner, multipole-mixing-ratio, dual-root-degeneracy, linear-polarization, 187Au, 135Pr, 133La, 163Lu, Day27]
---

# ¹⁸⁷Au 角分布与偏振的分支比较及旧符号判据更正

## Research Trigger

重查角分布反解和偏振符号之间的关系。此前把不同混合比的 E2 辐射份额直接用于偏振度加权，会丢失 M1 与 E2 的干涉。2026-12-28 依原文数据和 [[gamma-ray-linear-polarization]] 的场强比撤回旧符号判据。

## Grounded Evidence

[[sensharma-2020-longitudinal-wobbling-187au]] 第 4 页图 3(a–d) 比较带间 376.3、461.8、544.3、639.3 keV 的角分布。作者选取的混合比中心值依次为 $-2.67,-2.98,-3.44,-3.72$，未报告这些连接线的独立偏振测量。

[[guo-2022-low-spin-wobbling-187au]] 第 3 页图 3(a,b) 用独立测量的偏振和 $R_{ac}$ 分析前两条，得 $\delta=-0.26^{+0.11}_{-0.15}$ 和 $-0.28^{+0.23}_{-0.69}$。图 3(c,d) 还与既有内转换系数作比较。两篇论文的分支差异需要逐线比较。Guo 等给出的强度估计依赖参考强度，不能视为新增的直接寿命测量。

### 历史算例的输入与错误

`system/scripts/day27_wobbling_dual_root_polarization_study.py` 第 82–85 行以两个常数 $-0.45$ 和 $+0.38$ 按 M1、E2 份额加权。这个假设本身预设了两纯端点的偏振符号。第 135–139 行的 334.8 keV 及寿命、角分布参数是脚本设定，和上述原文图 3 对应的分析线不符。原先据此推导的 55 倍强度差和固定偏振差均撤回。

同一脚本中以 ¹³⁵Pr、¹³³La 和 ¹⁶³Lu 命名的模拟也依赖上述响应。旧文件 `outputs/learning-daily/20261029-DAY27-cross-mass-region-transferability-run-01/continuation-studies/wobbling-polarization-roots/wobbling_polarization_roots_results.json` 仅用于追溯假设。¹³⁵Pr 的原始实验条件见 [[135pr-mixing-branch-input-contract]]。

## Provisional Reasoning

单线 M1+E2 的 E2 份额为 $f_{E2}=\delta^2/(1+\delta^2)$。同一末态的两种多极振幅须先作相干求和。取电场平行减垂直，$90^\circ$ 点探测时

$$
P=\frac{3a_2/2+5a_4/8-4B_2\delta F_2(12)/(1+\delta^2)}
        {1-a_2/2+3a_4/8}.
$$

即使 $\delta$ 只改变符号，$f_{E2}$ 相同，偏振也可能改变。反过来，[[pado-precision-20261203-source]] 第 2 页给出 $1\to1$ 的精确重合例，两个不同份额在所有单线角组上都无法分开。

## Assumptions

1. 上式限于实混合比、轴对称且正负投影等布居的单线。带方向门的偏振需另算符合响应。
2. $B_2$ 和 $B_4$ 应由相应初态及其馈入决定。无偏振源校正和偏振计灵敏度由具体实验标定。

## Competing Explanations

¹⁸⁷Au 的纵向摆动与单粒子激发解释需要分别比较角分布、偏振和内转换数据。不同实验的混合比不能预设为同一次角分布反演的两根。

## Transfer Conditions

1. 适用于通过在束 $\gamma$ 谱学进行 $\Delta I = 1$ 混合跃迁（$M1+E2$）多极性测定的所有原子核体系；
2. 适用于使用 Clover 探测器或 Compton 散射仪进行线偏振不对称度分析的高自旋实验。

## Failure Conditions

1. 若跃迁为纯 $\Delta I = 2$ 伸展跃迁（纯 $E2$），无 $M1$ 混合，二次代数简并自动消除；
2. 若靶箔退定向效应（Recoil-Distance Deorientation）极大且未被校准，可能导致两根解的相对偏振度整体向零点漂移。

## Falsification or Reverse Tests

1. 对 376 和 462 keV 两线分别按各自门、角度和取向模型计算角比和偏振，检查两支的预测区间是否重叠。
2. 把各支 $\delta$ 转换为同一壳层的混合内转换系数，再与独立电子谱的实测值及误差比较。

## Open Questions

1. 在 $^{187}\text{Au}$ 的三轴势能面微观自洽约束中，核芯 $\gamma$ 软度导致的动态涨落会如何改变偏振度的理论预测上限？
2. 现有 Gammasphere 历史原始数据中是否有足够的角分辨事件能够离线重构出高置信度的偏振不对称度？

## Evidence Boundary Addendum

- 本页由 Day 27 continuation study 生成；脚本输出中的数值、阈值、相界、比例和“排他性”判断首先属于模型结果或参数扫描。
- 只有带有明确 `knowledge/sources/` locator 的句子才可作为直接来源证据；benchmark 输入、toy Hamiltonian、解析拟合和由模型反演的量不能冒称实验测量。
- 本页不把任何单一阈值、单调律、临界值或跨核素迁移规则升级为普适定理。不同核素的组态、实验响应、协方差、背景态密度和模型空间必须重新核验。
- `review_status: unreviewed` 与 `reasoning_status: provisional` 保持有效；本附录是自审边界，不是 `human-reviewed` 认证。

## Human Review

- 本研究基于角分布多极混合反演与线偏振度求解程序（`day27_wobbling_dual_root_polarization_study.py`）及入库文献（Sensharma 2020, Guo 2022, Matta 2015, Lv 2022, Jensen 2002）；
- 结论属于模型推论与系统学综合（`reasoning_status: provisional`），未进行正式人类同行评审。

## Promotion or Rejection History

- 2026-10-30 建立原模拟笔记。
- 2026-12-28 撤回把辐射份额加权当作偏振响应的计算，并依两篇原文图 3 修订实际跃迁身份。
