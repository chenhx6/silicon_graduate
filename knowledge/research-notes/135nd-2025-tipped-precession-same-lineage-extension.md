---
type: research-note
title: "`135Nd` 2025 TiP 扩展：新 `17/2−` 态与同谱系边界"
aliases: [135Nd 2025 tilted precession extension, same-lineage TiP extension]
created: 2026-10-31
updated: 2026-12-19
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
evidence_sources: [lv-2025-135nd, lv-2021-tilted-precession-135nd, book-casten-nuclear-structure-simple-perspective, 135nd-134pr-transition-identity-ledger-20261031, partner-em-interval-loso-audit]
created_from: "2026-10-31 primary discovery and full-text reading"
promotion_target: "post-30-day-nuclear-structure-paper-prospectus"
scope: 135nd/tilted-precession/same-lineage/transition-identity
nuclei: [135nd]
observables: [transition-energy, b-e2-ratio, multipolarity, triaxiality, band-lineage]
tags: [135nd, tilted-precession, same-lineage, jurogam2, b-e2, p3]
---

# `135Nd` 2025 TiP 扩展：新 `17/2−` 态与同谱系边界

## Research Trigger

Lv et al. 2025 扩展了 `135Nd` 的低到高自旋谱学，报告新 `17/2−_3` 态和高自旋
band T。该来源对 P3 有价值，但其反应、阵列和事件谱系与 Lv 2021 TiP 论文相同，
必须作为同一实验谱系的 extension 处理。

## Grounded Evidence

| Claim | Locator | Evidence layer | Boundary |
|---|---|---|---|
| New `17/2−_3` state at about `1468 keV` is fixed by two E2-character transitions | PDF pp.1, 3–5; extracted text lines 67–77, 593–610 | experimental spectroscopy | no lifetime; apparent lifetime is not a new DSAM/RDDS measurement |
| The state decays through `752` and `908 keV` E2 branches to the two `13/2−` states | PDF pp.3–5; Table I; extracted lines 748–758 | transition identity and relative EM | absolute matrix elements and joint covariance are not supplied |
| `B(E2,752)/B(E2,908)=2.0(5)` | PDF p.5; extracted text lines 748–765 | derived relative transition-probability ratio | not an absolute `B(E2)` and not an independent lifetime measurement |
| High-spin band T contains seven E2 in-band transitions and is compared with CNS | PDF pp.3–6; extracted lines 470–490, 798–830 | experiment plus model interpretation | configuration/large-triaxiality conclusion is model-assisted |
| Experiment uses `100Mo(40Ar,5n)` at `152 MeV`, JUROGAM II, 39 detectors and `5.1×10^10` coincidence events | PDF p.2; extracted lines 130–140 | source-lineage and setup | same reaction/array/event family as Lv 2021; exact event overlap and covariance unavailable |

The primary identity is B. F. Lv et al., “Triaxiality and confirmation of low-spin tilted
precession in `135Nd`,” *Physical Review C* **111**, 054304 (2025), DOI
`10.1103/PhysRevC.111.054304`. The [accepted manuscript](../../raw/papers/gpt/query/20261219-nd135-versions/lv-2025-nd135-jyvaskyla-accepted.pdf) is archived with [[lv-2025-135nd]]. Its SHA-256 matches the 2026-10-31 copy,
`d1cfd0c1336f19b8ff18161be0ba6ff123fcb1c273b2dc780bb38ee0d0012dec`.

## Provisional Reasoning

The `2.0(5)` ratio supports the paper's TiP1 interpretation: the `752-keV` branch to the
`13/2−` TiP1 state is stronger than the `908-keV` branch to the D1 `13/2−` state, consistent
with the authors' `ΔK=2` versus `ΔK=4` explanation. This is a conditional transition-network
argument. It does not identify a static shape, prove a unique tilted-precession geometry,
or replace a lifetime-resolved absolute EM matrix.

The new `17/2−_3` state's apparent decay speed is explained in the paper through the
non-K-forbidden `752-keV` path; it must not be recorded as a newly measured lifetime. Band T's
CNS comparison adds a high-spin shape/configuration model layer, not an experimental
measurement of `γ` or a new independent band structure.

### ND135-E2 两支 E2 能否单独确定投影权重？

**本库推断，2026-12-19。** [[lv-2025-135nd]] 作者稿第 4 页表 I、图 4 和第 5 页 §III.A，接受稿第 5–6 页。新态向 TiP1 与 D1 的光子强度为 1.2(1)、1.5(2)。采用两支均为纯 E2 的假设，得 $R=(1.2/1.5)(907.9/751.8)^5=2.0548$。在两个强度和两个能量的印刷误差相反端点得 1.656–2.578。作者给 2.0(5)。前者仅为敏感性计算，不能替代原误差。751.8 keV 表中缺单列角比和多极性。

用 [[book-casten-nuclear-structure-simple-perspective]] 第一版印刷第 18 页图 1.6 和第 26 页式 (1.15)–(1.17) 的正交混合与幅度相加方法，构造只有两个末态的检验。将到两个基矢的实约化振幅记为 $a,b$，取 $c=\cos\theta,\ s=\sin\theta$，定义 $T=ca-sb$、$D=sa+cb$，依次表示到 TiP1 和 D1 的振幅。两个末态同自旋、同宇称，且来自同一初态。这里的基矢只定义了代数检验，没有按 QTR 逐组态拟合。

取 $D=1$ 作单位，$T=\pm\sqrt R$。由逆变换 $a=cT+sD$、$b=-sT+cD$，任给混合角都会得到两套候选振幅。固定同一基矢相位和旋转矩阵时，不同的相对符号会给出不同的内禀强度分配。

| 假定 $s^2$ | $T/D$ 符号 | 恢复的 $b/a$ | $a^2/(a^2+b^2)$ |
|---|---|---:|---:|
| 0.20 | 正 | 0.147 | 0.979 |
| 0.20 | 负 | −1.839 | 0.228 |
| 0.30 | 正 | 0.029 | 0.999 |
| 0.30 | 负 | −2.489 | 0.139 |

四组都恢复原比值且保持 $T^2+D^2=a^2+b^2$。只有另加 $b=0$，才得到 $s^2=1/(1+R)=0.327$。这些是反例中的假设量。[[lv-2021-tilted-precession-135nd]] 第 10 页图 9–10 具有多个投影分量，不能把上述 $s^2$ 当成实验测得的组态概率。单测母态寿命可恢复绝对尺度，仍不能从强度平方得到相对相位。

**可证伪检验。** 先用相同上馈门重取两个分支与协方差，并验证 751.8 keV 的多极性。再从独立观测约束混合角，检验单振幅假设的 $R=\cot^2\theta$。若第二个母态也只耦合同一基矢，两母态修正后的比值必须相同。差异超出联合误差时，该共同选择规则失效。若只给相符的第二个比值，仍需相敏的多步跃迁或独立模型矩阵元来约束相对符号。

[复算脚本](../../system/scripts/nd135_e2_projection_check.py)校验两个版本的原件、刊载比值、回代值及振幅平方和。[计算记录](../../outputs/l4/20261219-nd135-e2-projection.json)保留输入版本和四组条件算例。作者稿与接受稿按一次实验计。

## Assumptions

The `752/908` ratio is kept as the paper's reduced-transition-probability ratio under its
branch and state assignments. No absolute `B(E2)` is reconstructed from the printed ratio,
and no covariance is invented.

## Competing Explanations

The relative branch ratio can be affected by state identity, feeding, branch normalization
and configuration mixing. The `17/2−_3` energy displacement may involve shape differences,
core coupling or quasineutron configuration mixing. The high-spin band T may be described by
alternative cranked configurations if a common producer and full transition matrix are supplied.

## Transfer Conditions

This note can extend the P3 ledger to other same-campaign spectroscopy only when reaction,
array, state identity, branch definition and source lineage are explicitly matched. The
2025 ratio cannot be transferred to `135Pr`, `134Pr` or a different `135Nd` campaign.

## Failure Conditions

Stop a combined P3 fit if the 2025 and 2021 event overlap, branch normalization, or model
state mapping cannot be quantified. Stop any absolute-strength claim if no lifetime producer,
feeding correction and joint covariance are available.

## Falsification or Reverse Tests

A future common-response analysis should test whether the `752/908` ratio remains stable under
alternative state mappings, feeding nuisance and shared-lineage correlation. A lifetime or
absolute `B(E2)` measurement inconsistent with the ratio under the declared mapping would
lower the TiP1 interpretation, while agreement would still be conditional on the same state
identity and would not prove wobbling exclusion in every band.

## Open Questions

- Can the 2025 paper's line producer and response be aligned with the 2021 TiP1/TiP2 ledger?
- Is a lifetime or absolute transition matrix for the new `17/2−_3` state available elsewhere?
- Can the seven band-T E2 lines be mapped to an independent configuration-sensitive holdout?
- What shared nuisance and event-overlap covariance is required before comparing 2019, 2021 and
  2025 `135Nd` results?

## Knowledge Impact and Learning Decision

`supports`: P3 now includes a recent full-text same-lineage primary that adds transition
identity and relative E2 information for `135Nd`.

`limits`: it does not add a new independent experiment, absolute lifetime, full `B(E2)` matrix,
or unique static-chirality/wobbling verdict.

`revises`: future P3 writing must distinguish “same-lineage spectroscopy extension” from
“independent confirmation” and keep the `752/908` ratio separate from MU07 state-level `B` rows.

## Promotion or Rejection History

| Date | event | previous state | new state | reason / triggering evidence | target or successor |
|---|---|---|---|---|---|
| 2026-10-31 | Lv 2025 primary extension audit | none | provisional same-lineage extension | full institutional PDF read; same JUROGAM II reaction/array as 2021, no new lifetime/Cov | [[post-30-day-nuclear-structure-paper-prospectus]] |
| 2026-12-19 | 分支与投影反演复核 | provisional | provisional | 两版表 I 及四个条件算例支持衰变偏好，投影权重仍依赖附加假设 | [[lv-2025-135nd]] |

## Codex Self-Audit

P0 为同一母态和 751.8 keV 的 E2 假设。P1 为相位、上门和共同归一的误差。旧记录采用含机构封面的接受稿，正文页码比该 PDF 物理页少 1。查新范围为本库、APS 题录及两版作者稿，未以相同数据验证唯一的微观机制。
