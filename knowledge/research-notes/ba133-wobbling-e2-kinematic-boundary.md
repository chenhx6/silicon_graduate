---
type: research-note
title: "¹³³Ba 多声子摆动中跨带 B(E2) 比的运动学放大边界"
aliases: [133Ba wobbling E2 kinematic factor, 133Ba multiphonon caution]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [rojeeta-devi-2021-multiphonon-transverse-wobbling-133ba]
created_from: "cross-nucleus transfer audit"
promotion_target: collective-spectroscopy-reading-priorities-20261219
nuclei: [133Ba]
observables: [interband-e2-strengths, wobbling-energy, mixing-ratio]
tags: [133ba, wobbling, multiphonon, e2, kinematic-factor]
---

# ¹³³Ba 的大跨带 E2 比能否直接证明摆动集体性？

## Research Trigger

[[rojeeta-devi-2021-multiphonon-transverse-wobbling-133ba]] 报告 `n_w=0,1,2` 多声子横向摆动，并比较跨带 `B(E2)`。该文自身指出低能 146.3、219.2 keV 连接缺少有效 DCO/偏振。当前问题是，跨带比值中有多少来自光子能量的五次方因子。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| BA133-1 | experimental-fact | direct | 2021 PLB 823, 136756, Tables 1–2 | 若干相邻带连接测得 DCO/偏振和混合比，但低能 146.3、219.2 keV 连接未完成多极性表征。 |
| BA133-2 | our-inference | indirect | `system/scripts/ba133_wobbling_e2_kinematic_factors.py` | 457.6 keV 相对 646.6 keV 的 `E^5` 因子约 `5.63`。其它较高能连接的因子明显不同。 |

## Provisional Reasoning

相对 E2 率包含 `(E_in/E_out)^5`。在该案例中，457.6 keV 跨带线相对 646.6 keV 带内线的纯运动学因子约 5.63。跨带 `B(E2)` 大于带内值不能直接等同于内禀四极矩更大。必须固定能量、分支、混合比、效率和共同寿命后再比较矩阵元。

## Assumptions

这里只计算光子能量五次方因子，未重算作者的 `B(E2)`、响应或 QTR。源页给出的相应能量组合作为输入，未把模型曲线当作实验数据。

## Competing Explanations

跨带强度可以由内禀集体矩、带间混合、声子结构、侧馈和运动学共同产生。低能连接未测多极性会使多声子阶梯不闭合。

## Transfer Conditions

该边界直接适用于 ⁸²Kr TW2 的 `B(E2)_out/B(E2)_in` 解读。任何跨带比必须先给出能量因子分解，不能只比较 W.u. 数值。

## Failure Conditions

如果使用的两条跃迁不是同一母态或没有可比寿命和分支归一，运动学因子不能单独校正。若低能链接存在未识别 M1/E2 混合，必须重做完整传播。

## Open Questions

需要把 ⁸²Kr TW2 三支的逐角分峰、混合比和联合协方差放进同一 E2 率重算。

## Falsification or Reverse Tests

对 ⁸²Kr TW2 1271.1、1522.2 和 1055.9 keV 三支，使用同一母态分支、混合比和寿命的联合协方差重新计算 E2 比。若在拆分 `(E_in/E_out)^5` 后仍有稳定的声子阶梯增强，才可把解释提升到内禀集体性层面。

## Promotion or Rejection History

2026-12-19，建立为跨核方法边界。该结果限制强度解释，不判断 ¹³³Ba 或 ⁸²Kr 的摆动指认本身。
