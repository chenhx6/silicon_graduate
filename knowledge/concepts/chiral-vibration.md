---
type: concept
title: 手征振动
aliases: [chiral vibration, chiral vibrational motion]
created: 2026-07-13
updated: 2026-08-11
status: active
review_status: unreviewed
concept_type: collective-motion
confidence: low
high_confirmed_by:
high_confirmed_date:
tags: [chirality, vibration, symmetry-restoration]
---

# 手征振动（Chiral Vibration）

## Definition

静态手征形成前，体系可在左右手构型之间表现为软振动。[[meng-2010-open-problems-nuclear-chirality]] 将其作为 symmetry breaking 的 precursor，并强调当时 TAC+RPA 只覆盖近平衡点的小振幅谐振动。

## Necessary Assumptions

需要存在连接左右手构型的软集体坐标，并明确所用模型如何处理振动、隧穿和角动量投影。

## Discriminating Observables

候选双带劈裂、电磁跃迁 staggering 和角动量几何随自旋的演化可参与判断，但均依赖模型与组态。

## Supporting Evidence

[[meng-2010-open-problems-nuclear-chirality]] 给出理论综述背景；具体核素仍需原始实验与模型来源。

[[luo-2009-chirality-evolution-ru]] provides an original even-even candidate example: `110,112Ru` composite sequences have similar branching-derived ratios and `S(I)`, while planar TAC plus an RPA orientation phonon motivates zero-/one-phonon language. This is source-specific model support, not a universal fingerprint.

[[musangu-2021-chiral-vibrations-104mo-106mo]] adds `104,106Mo` even-even candidates in an extended TPSM framework. Small nearly constant pair splittings and similar rotational response are experimental/derived inputs, whereas the common quasineutron structure, left/right combinations and strongly collective connecting E2 transitions are model results. The predicted connecting transitions are not clearly observed and several `106Mo` expectations sit above experimental upper limits.

## Counter-evidence and Competing Interpretations

普通 `gamma` vibration、带混合或不同组态伙伴带也可能产生双带与相似能量演化。

## Boundary

手征振动与 [[static-chirality]] 是动力学区域而非仅凭双带能量差即可唯一贴上的标签；需要模型角动量几何和电磁跃迁随自旋演化共同约束。

Luo 2009 sharpens the computational boundary: a planar TAC minimum (`φ=0°`) may support a soft orientation mode without static chirality, harmonic RPA covers only small amplitudes, and a band crossing can enter an instability region where direct RPA comparison is invalid. A large-amplitude treatment is then required.

Musangu 2021 sharpens a complementary TPSM boundary: nonzero calculated components do not become direct geometry evidence, especially when shown only for one nucleus and after a `γ=20°→100°` intrinsic-axis reorder. A predicted collective interband E2 network should be tested experimentally before it is used as evidence for reorientation.

Peng and Chen 2022 treats `102Rh` as a planar mean-field case through `0.75 MeV`: this excludes a calculated static aplanar solution in the observed range but does not exclude oscillation of `J` out of the principal plane. Because the calculation contains neither vibration nor tunnelling, that surviving possibility is a boundary statement rather than a predicted side band.

## Our Current Position

当前将其作为 model-dependent dynamical interpretation，不写成仅由能谱直接观测的事实。

## Sources

- [[meng-2010-open-problems-nuclear-chirality]]
- [[luo-2009-chirality-evolution-ru]]
- [[musangu-2021-chiral-vibrations-104mo-106mo]]
- [[peng-chen-2022-chiral-rotation-rhodium-isotopes]]

## Evolution Log

- 2026-07-13：建立振动前驱与模型限制边界。
- 2026-08-11: added Luo 2009 even-even planar-TAC/RPA example and large-amplitude breakdown boundary.
- 2026-08-11: added Musangu 2021 TPSM candidates, unobserved connecting-E2 discriminator and axis-reordering boundary.
- 2026-08-11: added the `102Rh` planar/no-static result while preserving the uncalculated-vibration caveat.

## 相关研究与核验线索

- **从取向双阱到伙伴带劈裂**　沿极小能量路径量子化时，可用四次双阱的最低两级作参照，考察势垒和集体质量各自如何改变劈裂。冻结准粒子顺排是这类半经典计算的一项近似。 [[chiral-quartic-double-well-schrodinger-diagonalization|Chiral collective motion quartic double-well potential 1D Schrödinger equation diagonalization, tunneling splitting and wavefunctions]]、[[budaca-spin-dynamics-semiclassical-wobbling-chiral-contract|Budaca：基于准粒子对齐三轴核自旋动力学与半经典相空间量化合同]]
