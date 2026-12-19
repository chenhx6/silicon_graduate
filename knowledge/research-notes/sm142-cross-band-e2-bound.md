---
type: research-note
title: "¹⁴²Sm IV 带未观测跨级 E2 的强度上界"
aliases: [142Sm cross-band E2 bound, 142Sm IV band 1121]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [rajbanshi-2014-142sm-article]
created_from: "bounded lifetime-to-strength calculation"
promotion_target: collective-spectroscopy-reading-priorities-20261219
nuclei: [142Sm]
observables: [level-lifetime, B-E2, cross-band-transition]
tags: [142sm, shape-coexistence, e2, lifetime-bound]
---

# ¹⁴²Sm IV 带能否被同样强的四极集体跃迁支撑？

## Research Trigger

[[rajbanshi-2014-142sm-article]] 的 IV 带为磁转动候选。其 `20−` 态与 `18−` 态之间存在约 1121 keV 的两条级联能量闭合路径，但直接跨级 E2 未建立。作者给出的 `20−` 平均寿命为 `1.08(+0.42/-0.26) ps`。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| SM142-1 | experimental-fact | direct | 2014 PRC 89, 014315, Table III, IV band | `20−` lifetime `1.08(+0.42/-0.26) ps`, I-band `20+` `B(E2)=194(+71/-52) W.u.` |
| SM142-2 | our-inference | indirect | Table II–IV and energy closure | An unobserved direct 1121-keV E2 can have at most `9.70 W.u.` at the lifetime center and `12.77 W.u.` at the lower lifetime endpoint, if all decay rate is assigned to this branch. |

## Provisional Reasoning

Using the paper's E2 rate conversion and a branch fraction no greater than one, `B(E2;20−->18−) <= 0.0816/(1.121^5 tau_ps) e2b2`. The corresponding upper bound is `9.70 W.u.` for `tau=1.08 ps` and `12.77 W.u.` at `tau=0.82 ps`. The I-band `20+` in-band transition is `194 W.u.`. The factor-of-about-15 difference limits a direct claim that IV has comparable quadrupole collectivity, while it does not determine shape or wave-function overlap.

## Assumptions

The 1121-keV placement is correct, the transition is E2, internal conversion is nonnegative, and the total decay rate is at least the direct branch rate. The lifetime and B(E2) values share the DSAM stopping-power and side-feeding model.

## Competing Explanations

The IV band can still have a different shape, configuration mixing, weak cross-band overlap, or a strong unobserved branch. A weak cross-E2 is compatible with magnetic rotation and does not by itself prove shape coexistence.

## Transfer Conditions

该界适用于同一母态、已知 E2 线和可比 DSAM 体系，不可直接转移到不同采集或不同侧馈模型。

## Failure Conditions

若 1121 keV 归属、寿命、分支归一或内转换处理发生改变，应重新计算上界。

## Falsification or Reverse Tests

Use 408.0 and 385.2 keV gates to fit the 1121-keV region, include true-coincidence summing and side-feeding, and report a branch upper limit with an explicit coverage convention. A recovered branch exceeding the rate bound would require revising the line placement, lifetime, or intensity normalization.

## Open Questions

The decisive missing input is the original gated spectrum and its detection limit for a direct 1121-keV line.

## Promotion or Rejection History

2026-12-19，保留为 provisional 条件上界，不把它提升为形状共存的独立证明。

## 2026-12-19 继续核对

表 III/IV 的单侧寿命和强度方向已再次核对。该界只使用 `20−` 的寿命，不把未观测 1121 keV 峰当作零强度测量；它是一个总速率上界。最小实验复核仍是 408.0/385.2 双门重取 1121 keV 区域并报告覆盖定义。
