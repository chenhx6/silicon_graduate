---
type: research-note
title: "¹⁴³Eu 43/2 两带磁强度差的条件上界"
aliases: [143Eu same-spin magnetic bound, 143Eu DBI DBII]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [rajbanshi-2014-143eu-article]
created_from: "bounded L4 table reconstruction"
promotion_target: collective-spectroscopy-reading-priorities-20261219
nuclei: [143Eu]
observables: [B-M1, lifetime, side-feeding]
tags: [143eu, magnetic-rotation, same-spin, conditional-bound]
---

# ¹⁴³Eu 两条磁转动带在 43/2 的强度差能确定吗？

## Research Trigger

[[rajbanshi-2014-143eu-article]] 表 II 中两条带唯一共同的初态自旋是 `43/2`。DB I 的 459.6 keV 线只有 `tau <= 1.22 ps`、`B(M1) >= 0.48 mu_N^2`，DB II 的 228.3 keV 线给 `B(M1)=2.93(+0.52/-0.45) mu_N^2`。作者把差异联系到额外质子顺排，但单侧限值不能直接给出中心差。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| EU143-1 | experimental-fact | direct | 2014 PRC 90, 024318, Table II | DB I `43/2+` has `tau <= 1.22 ps`, `B(M1) >= 0.48`. DB II `43/2-` has `B(M1)=2.93(+0.52/-0.45)`. |
| EU143-2 | our-inference | indirect | `system/scripts/eu143_same_spin_bound.py` | With the printed limit, `Delta B <= 2.45 mu_N^2`. |

## Provisional Reasoning

Under the paper's fixed branch and side-feeding contract, `B(M1) * tau` for DB I is bounded below by `0.48 * 1.22 = 0.5856 mu_N^2 ps`. A positive difference of 2 mu_N² would require `tau(43/2+)` to exceed about `0.63 ps`. The published limit alone cannot determine whether the difference is positive, zero, or smaller than the claimed enhancement.

## Assumptions

The table's M1 assignments, branching ratios, side-feeding model and common stopping-power treatment are held fixed. The calculation does not treat the upper limit as a central measurement and does not infer an absolute band-to-band difference.

## Competing Explanations

The observed contrast can arise from proton re-alignment, side-feeding differences, configuration mixing, or a change in the effective magnetic operator. A common-spin comparison requires matched gate and lifetime treatment.

## Transfer Conditions

The bound is useful as a cross-nucleus control for magnetic-rotation claims that rely on a same-spin comparison. It should not be transferred to ⁸²Kr QB2 without matching the lifetime and branch contracts.

## Failure Conditions

The bound fails if the 459.6 keV line has unresolved feeding, the M1 fraction changes, the stopping-power systematic differs between bands, or the printed upper limit is not based on the same side-feeding model.

## Open Questions

The decisive next measurement is a 459.6 keV line-shape fit with the 649.8 keV feeding gate, explicit side-feeding nuisance parameters and the same stopping-power uncertainty used for DB II.

## Falsification or Reverse Tests

A new DSAM/RDM line-shape fit of 459.6 keV under matched feeding and stopping-power nuisance parameters would falsify the bound if it yields a lifetime below the threshold required for the claimed enhancement.

## Reproducibility

Run `python3 -B system/scripts/eu143_same_spin_bound.py`. The JSON receipt is `outputs/l4/20261219-eu143-same-spin-bound.json`.

## Promotion or Rejection History

2026-12-19，保留为 provisional 条件界，不提升为独立的质子顺排证明。
