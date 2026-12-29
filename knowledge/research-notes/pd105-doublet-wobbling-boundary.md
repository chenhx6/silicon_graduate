---
type: research-note
title: "¹⁰⁵Pd 双重摆动候选的多声子证据边界"
aliases: [105Pd wobbling evidence boundary, 105Pd doublet transfer to 82Kr]
created: 2026-12-19
updated: 2026-12-29
status: active
reasoning_status: provisional
evidence_sources: [karmakar-2025-doublet-wobbling-105pd]
created_from: "cross-nucleus wobbling transfer audit"
promotion_target: collective-spectroscopy-reading-priorities-20261219
nuclei: [105Pd]
observables: [interband-e2-strengths, DCO, polarization, wobbling]
tags: [105pd, wobbling, doublet, e2, polarization]
---

# ¹⁰⁵Pd 的双重摆动证据能否直接迁移到 ⁸²Kr TW2？

## Research Trigger

[[karmakar-2025-doublet-wobbling-105pd]] 报道两个一声子摆动候选，给出 Band 3→1 和 Band 4→2 的跨带 E2 比。它是 ⁸²Kr TW2 的相邻方法参照，但必须先检查其自身证据是否已闭合。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| PD105-1 | experimental-fact | direct | PRC 112, 034323, Tables I–II | Band 3→1 的 991.1、1033.8、993.8 keV 线给 `B(E2)out/B(E2)in=0.49(15),0.39(10),0.57(17)`。 |
| PD105-2 | experimental-analysis | direct | Table II, Figs. 5–6 | Band 4→2 的 253.6、299.6 keV 线给 `1.23(75),1.45(98)`，但没有独立偏振裁决。 |
| PD105-3 | experimental-fact | direct | PDF pp. 6–7, 12 | Band 2→4 的预测连接仍未观测，作者估计其强度为已观测 1158 或 939 keV 线的 0.10 或 0.22。 |

## Provisional Reasoning

¹⁰⁵Pd 的 Band 3→1 有三条较完整的跨带比，证据链比 ⁸²Kr TW2 的单母态 1271.1 分支更完整。Band 4→2 的低能连接仍缺偏振和绝对寿命，且作者明确说明 Band 2→4 的缺失跃迁需要更高统计。这个案例支持“跨带 E2 比必须配合混合比、响应和缺失支路审计”，不能作为 ⁸²Kr 二声子唯一归属的类比证明。

## Assumptions

表中相对比已经使用作者选定的混合比根和带内参照。低能 253.6、299.6 keV 的 E2 分量敏感于小混合比和门响应。未取得逐事件协方差和绝对寿命。

## Competing Explanations

Band 4→2 的大相对比可以来自能量五次方因子、混合比根、带间组态混合或选择性响应。Band 2→4 的未观测支路可能是统计不足，也可能限制二者的完整多声子网络。

## Transfer Conditions

可迁移到 ⁸²Kr 的只有方法边界：跨带比必须分解能量、分支、混合比、寿命和响应，并把未观测的必要伴随支路列入反证。不能直接迁移 ¹⁰⁵Pd 的相对比值或模型参数。

## Failure Conditions

若取得 ¹⁰⁵Pd 低能连接的偏振、绝对寿命或完整门谱，当前边界需要重算。若 ⁸²Kr 获得 1271.1/1269.0 的分峰和联合强度，应优先使用 ⁸²Kr 原始输入而不是邻核类比。

## Open Questions

⁸²Kr TW2 的三支联合面积、1271.1 混合比、绝对寿命和 1269.0 邻线响应仍是最小必要输入。

## Falsification or Reverse Tests

将 ¹⁰⁵Pd Band 2→4 的预测缺失支路作为方法对照，检查缺失支路是否能在当前统计灵敏度下被发现。对 ⁸²Kr 进行同样的灵敏度计算，避免把“未见”直接当作零强度。

## Promotion or Rejection History

2026-12-19，保留为邻核方法参照，不提升为 ⁸²Kr TW2 的独立证据。

## 2026-12-19 branch-selection correction

原文第 4–5 页并未把线偏振单独作为唯一选根。作者明确指出 991 和 1034 keV 的偏振误差较大，DCO 曲线仍有两个混合比解；随后用 DCO 与偏振的联合 `chi²` 曲线选择较低的联合极小，并指出大根与既有结果相容。该步骤提高了大根的相对可信度，但没有给出足以把小根视为实验上严格排除的联合置信区间。因而跨带 E2 比仍依赖选根和共同响应，不能当作无模型的独立证据。
