---
type: research-note
title: "⁸²Kr 716 keV E1 偶极矩的 K 投影敏感性"
aliases: [82Kr RH26 D0 K sensitivity, 82Kr 716 E1 dipole]
created: 2026-12-19
updated: 2026-12-19
status: active
reasoning_status: provisional
evidence_sources: [rahaman-2026-82kr-negative-parity-octupole]
created_from: "bounded projection sensitivity calculation"
promotion_target: kr82-critical-point-antimagnetic-rotation-and-wobbling
nuclei: [82Kr]
observables: [B-E1, D0, K-projection]
tags: [82kr, octupole-correlation, E1, intrinsic-dipole]
---

# 716 keV E1 强度能否直接给出 ⁸²Kr 的内禀偶极矩？

## Research Trigger

[[rahaman-2026-82kr-negative-parity-octupole]] 用 10− → 10+ 的 716.0 keV E1 支路给出 `B(E1)=1.33(20)×10^-4 W.u.` 和 `|D0|=0.068(10) e fm`，并与八极关联核比较。这个换算依赖固定 `K=4` 和角动量投影。

## Grounded Evidence

| ID | claim_kind | evidence_level | locator | result |
| --- | --- | --- | --- | --- |
| RH26-D0-1 | experimental-fact | direct | RH26 Table III, 716.0-keV row | `B(E1)=1.33(20)×10^-4 W.u.` and `D0=0.068(10) e fm`. |
| RH26-D0-2 | model/geometry-result | direct | RH26 Eq. (10), p. 16 | Conversion uses `I=10`, `K=4`, and a Clebsch–Gordan factor. |
| RH26-D0-3 | our-inference | indirect | `system/scripts/kr82_rh26_d0_k_sensitivity.py` | Holding B(E1) fixed, K=3,4,5 gives D0≈0.091,0.068,0.055 e fm. |

## Provisional Reasoning

The measured E1 rate is the more direct observable. The quoted intrinsic dipole moment changes by about 33% across K=3–5 under the simplified proportional sensitivity used here. Therefore D0 comparisons across nuclei should retain the K assignment and projection convention explicitly. The E1 strength remains supportive of octupole correlation under the paper's assignment, while the absolute D0 is more model-dependent.

## Assumptions

The published B(E1), I=10 and K projection convention are held fixed. K=3 and K=5 are sensitivity examples, not alternative assignments.

## Competing Explanations

Dynamic octupole correlations, particle-core polarization and configuration mixing can all enhance E1.

Dynamic octupole correlations, particle-core polarization and configuration mixing can all enhance E1. The paper does not provide an independent E3 matrix element or a full K-mixing covariance. This note does not change the author's 10− assignment or recompute the Clebsch–Gordan coefficient from a new wave function.

## Transfer Conditions

The sensitivity applies only to the same E1 rate and projection convention. It cannot be used as an independent cross-nucleus D0 comparison without matching K and transition geometry.

## Failure Conditions

If the K assignment, E1 multipolarity, or B(E1) input changes, the sensitivity values must be recomputed.

## Open Questions

An independent E3 transition and a K-mixing analysis are the most valuable missing constraints.

## Falsification or Reverse Tests

An independent E3 transition, K-mixing analysis, or a response-constrained fit of the 716-keV line would test the static-dipole interpretation. Cross-nucleus D0 comparisons should use the same K convention and quote the projection uncertainty.

## Promotion or Rejection History

2026-12-19，保留为 provisional projection sensitivity.

## Reproducibility

Run `python3 -B system/scripts/kr82_rh26_d0_k_sensitivity.py`. The receipt is `outputs/l4/20261219-kr82-rh26-d0-k.json`.
