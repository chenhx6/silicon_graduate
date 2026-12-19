---
type: research-note
title: "⁷⁹Se 11/2− 两条 E1 支路的共享内禀偶极矩检验"
aliases: [79Se shared E1 moment, 79Se 691 1626 E1 ratio]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [rajbanshi-2021-79se-article]
created_from: "bounded branch-ratio check"
promotion_target: collective-spectroscopy-reading-priorities-20261219
nuclei: [79Se]
observables: [B-E1, branching-ratio, intrinsic-dipole-moment]
tags: [79se, octupole-correlation, e1, shared-moment]
---

# ⁷⁹Se 的 691.0 与 1626.6 keV E1 支路能否共用一个内禀偶极矩？

## Research Trigger

[[rajbanshi-2021-79se-article]] 将 `11/2−` 态的 691.0 和 1626.6 keV 支路用于八极关联与偶极矩讨论。若两支共享同一内禀偶极矩、相同 `K=5/2` 和纯 E1 多极性，则它们的 `B(E1)` 比应主要由能量三次方和角动量系数决定。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| SE79-1 | experimental-fact | direct | 2021 PRC 104, 064316, Table I | 表 I 给 691.0 keV 强度 `1.1(2)`、1626.6 keV 强度 `16.1(1.4)`，同一 `11/2−` 母态。 |
| SE79-2 | model-result | direct | 2021 PRC, pp. 6–7 | 采用相同 `K=5/2` 时，角动量系数平方比约为 `33/26=1.269`。 |
| SE79-3 | our-inference | indirect | `system/scripts/se79_e1_shared_moment_check.py` | 表 I 中心强度和能量给 `B(E1)_691/B(E1)_1626=0.891`，边际误差端点为 `0.671–1.154`。 |

## Provisional Reasoning

在纯 E1、共同寿命和相同内禀矩假设下，光子率关系给 `B(E1)_691/B(E1)_1626 = (I_691/I_1626)(1626.6/691.0)^3`。中心值低于 `33/26`，印刷边际端点上界仍低于该角动量系数中心值。这个差异可以提示共享单一内禀矩近似存在问题，也可能由混合比、内转换、分支协方差、门选择或响应系统误差造成。

## Assumptions

两条线均为纯 E1，共享 `K=5/2`、同一母态寿命和匹配光子响应。边际端点只是敏感性范围，没有把统计和系统误差当作独立高斯量，也没有传播共同门的协方差。

## Competing Explanations

差异可来自动态八极振动、不同组态混合、E1/M2 混合、门选择和共同系统误差。静态反射不对称性不能由这个单一比值独立确定。

## Transfer Conditions

该检验适用于同一母态的两条跨宇称支路，并且需要已知多极性和可比的光子响应。不能把它直接迁移到不同母态或不同采集。

## Failure Conditions

若原始门谱显示两条支路有不同侧馈、内转换或未列弱分支，必须重新构造比值。若联合协方差允许 `1.269`，当前反证消失。

## Falsification or Reverse Tests

以 1114.3 keV 上馈门分别重取 691.0–935.4 和 1626.6–137.1 两条级联，比较单晶与 Clover 加回谱，并用随机窗、效率和真符合求和模型建立联合似然。若共享内禀矩模型在共同协方差下仍被排除，才可把该比值作为反射不对称解释的限制。

## Independent evaluation context

[[ensdf-2016-79se-adopted]] 独立评价将 790.38 keV 态列为 `(7/2−)`，并记录 13(5) ps 与旧 DSA 1.18(+0.35/-0.21) ps 的寿命谱系。该评价支持低态 E1 记录，但不提供 691.0/1626.6 keV 两支的联合误差，因此不改变本页的条件反证等级。

## Open Questions

需要原始逐门峰面积、共同误差矩阵、691.0 支的 E1/M2 混合比和独立 E3 观测，才能区分静态八极形变与动态八极涨落。

## Promotion or Rejection History

2026-12-19，保留为 provisional 条件反证，不提升为静态八极形变的排他判断。
