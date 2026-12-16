---
type: model
title: 倾斜轴推转
aliases: [tilted axis cranking, TAC, tilted-axis cranking]
created: 2026-07-01
updated: 2026-10-15
status: active
review_status: unreviewed
model_family: rotating-mean-field
degrees_of_freedom: [intrinsic-shape, rotational-frequency, angular-momentum-orientation]
parameters: [deformation, rotational-frequency]
tags: [high-spin, triaxiality, chirality]
---

# 倾斜轴推转（Tilted Axis Cranking）

## Purpose

自洽或半自洽求解旋转平均场与角动量相对内禀主轴的取向。

## Hamiltonian or Core Formalism

通过最小化 Routhian `H-ω·J` 并要求 ω 与 J 平行确定取向。

Frauendorf 2001 makes the rotating-frame form explicit as `H-prime = H - omega dot J` (and `h-prime = h - omega dot J` for the mean field). A self-consistent solution couples deformation, quasiparticle configuration, rotational frequency and the orientation of `J`.

## Degrees of Freedom

转动频率、形变和角动量方向；可得到 principal-axis、planar 或 aplanar 解。

## Assumptions

平均场近似自发破缺量子对称性；量子隧穿和带间跃迁通常不由单一 TAC 解给出。

## Inputs and Parameters

单粒子场、形变、配对和转动频率。

[[ayangeakaa-2016-133ce-in-beam]] 对 `133Ce` D3 使用 PC-PK1 TAC-CDFT，并在该计算中忽略 pairing。

[[matta-2015-transverse-wobbling-135pr]] 对 `135Pr` 1qp yrast 使用 `Δp=1.1 MeV`、`Δn=1.0 MeV` 并固定 `ε=0.16, γ=26°`；另计算 3qp 和 5qp 组态。

## Predicted Observables

带能量、角动量取向、带内跃迁及 planar/aplanar 几何。

### 2026-09-30 case: 136Pr

Lv et al. 2025 apply PC-PK1 TAC-CDFT to a new JUROGAM II 136Pr dataset and compare calculated energies, alignments and transition-strength ratios. The calculation uses ten harmonic-oscillator shells with Bogoliubov pairing, but does not restore total angular momentum. Pairing collapse produces a jump near rotational frequency 0.35 MeV; particle-number projection is mentioned but not implemented. The D1 and D2 transition-ratio mismatches and the absence of a TAC-CDFT configuration for D5 limit the interpretation ([[lv-2025-136pr-tac-covariant-density-functional]] LV25-4, LV25-6–LV25-8, LV25-13).

### 2007 case: 137Pr magnetic-rotation band crossing

Agarwal et al. compare a 3qp TAC solution, πh11/2⊗ν(h11/2)−2, with a 5qp solution, πh11/2(g7/2)2⊗ν(h11/2)−2, for the 137Pr M1 band. They use a hybrid Woods-Saxon/deformed-oscillator single-particle potential, pairing gaps Δp=1.048 MeV and Δn=0.65 MeV, and magnetic attenuation η=0.6. Both solutions have model gamma≈58°; the 5qp minimum is about 2.2 MeV above 3qp. The crossing explains the broad measured back-bending and B(M1)/B(E2) turnover, but its high-spin energy/spin normalization remains offset ([[agarwal-2007-137pr-magnetic-rotation-bandcrossing]] AG07-5–AG07-9).

## Strengths

直观揭示 [[chiral-doublet-bands]] 的左右手几何来源。

## Known Limitations

[[frauendorf-meng-1997-tilted-rotation-chirality]] 指出 TAC 不能计算带间跃迁，也不恢复左右手态之间的隧穿。

[[meng-2010-open-problems-nuclear-chirality]] 强调常规 cranking/TAC 是半经典 mean-field description：两个 aplanar 左右手解在 TAC 中简并，正是因为半经典平均场不能描述两者之间的量子隧穿；总角动量通常也不是好量子数。当时的 TAC+RPA 又只覆盖近平衡点的小振幅谐振动。该边界同时回链至 [[frauendorf-meng-1997-tilted-rotation-chirality]]。

`133Ce` D3 的 TAC-CDFT 只在中等自旋收敛，且作者没有对全部偶极带实施同等计算。

`135Pr` 的形变与组态来自平均场计算；TAC 可比较能量和取向，但不独立建立 one-phonon wobbling 的量子带间跃迁。

[[peng-chen-2022-chiral-rotation-rhodium-isotopes]] gives a self-consistent `102-107Rh` 3D-TAC CDFT example: the Routhian is minimized in `theta` and scanned in `phi`, with finite `±phi` minima marking aplanar intrinsic solutions. Its five finite `omega_crit` values are model onsets; `102Rh` only supplies an unconverged lower bound. The calculation fixes configurations and omits pairing, chiral vibration and tunnelling, so it cannot produce the partner spectrum or energy splitting.

[[frauendorf-2018-beyond-unified-model]] provides the broad rotating-mean-field bridge: `H' = H−ω·J`, `J∥ω`, principal-axis/planar/aplanar symmetry classes, and the relation of TAC to cranked-shell and quantum triaxial-rotor descriptions. It explicitly keeps angular-momentum conservation, tunnelling and interband amplitudes as limitations of the semiclassical layer.

### 2017年方法校准：阻塞、收敛与磁矩算符

[[wang-2017-109ag-tac-separable-pairing]] W17-1、W17-3–W17-9提供109Ag的TAC-RHB例子：U/V配对场与正常场自洽，λ/ω迭代时追踪并阻塞准粒子；`⟨J⟩²=I(I+1)`是半经典对应，粒子数未恢复。12→14壳在单一ω=.35 MeV的能量/角动量小变化，不能替回弯区或电磁量证明全域收敛；作者在I约7.5–11.5ℏ未取得解。

该文Fig.8同时改变配对和Dirac磁矩项处理。只缩放Dirac项不是整体缩放B(M1)，也不等于新实验对配对的独立确认。l–i/l–s方向和canonical组成为模型输出。所读v2的Eq.(25)、A18/A19另有字面一致性边界，未据此判实际程序错；详见[[configuration-occupation-audit]]。这一方法companion不能替136Pr补blocking/reference/spectator，不新增good-I投影或核素模式结论。

### 2015年上游阻塞方法与平面限制

[[zhao-2015-pairing-spin-orientation-tac]] ZT15-3、ZT15-4明确分别最大化O1/O2：同分量分支继承blocking，U/V交换分支反转标记。它需要实际qp波函数、reference与轨道追踪约定；[[configuration-occupation-audit]]的43-check实简并控制只列出replay所需材料，不代替135Nd或Pr136输入。

ZT15-10的计算仅允许xz平面转轴，其l–i/l–s变化与作者借上游寿命/模型所作chiral-vibration解释分开；本工作未直接给三维aplanar解或partner splitting。ZT15-6的回弯区结果省略，ZT15-9的“无统一.3衰减”也只针对其135Nd算例，不能推广到所有核素/配对/算符。模型复用外部实验点不增加独立采集。

## Related Models

[[particle-rotor-model]]

Use the symmetry labels explicitly: PAC preserves a signature-like operation; planar TAC breaks it in a principal plane; aplanar TAC breaks the relevant planar symmetry and yields opposite-handed intrinsic solutions. These are model classifications, not direct band labels.

## Sources

- [[zhao-2015-pairing-spin-orientation-tac]]
- [[wang-2017-109ag-tac-separable-pairing]]
- [[agarwal-2007-137pr-magnetic-rotation-bandcrossing]]
- [[lv-2025-136pr-tac-covariant-density-functional]]
- [[frauendorf-meng-1997-tilted-rotation-chirality]]
- [[ayangeakaa-2016-133ce-in-beam]]
- [[matta-2015-transverse-wobbling-135pr]]
- [[meng-2010-open-problems-nuclear-chirality]]
- [[frauendorf-2001-spontaneous-symmetry-breaking-rotating-nuclei]]
- [[clark-2000-shears-mechanism]]
- [[kumar-2025-review-magnetic-antimagnetic-rotational-structures]]
- [[peng-chen-2022-chiral-rotation-rhodium-isotopes]]
- [[frauendorf-2018-beyond-unified-model]]

## Evolution Log

- 2026-10-15：补入109Ag可分离配对方法的blocking、number restoration、回弯失效和磁矩算符边界；不增加136Pr实验/投影覆盖。
- 2026-07-01：建立 planar/aplanar 与手征用途。
- 2026-07-01：加入 TAC-CDFT 的 `133Ce` 实例和收敛边界。
- 2026-07-03：加入 Matta 2015 的 `135Pr` 1qp/3qp/5qp TAC 比较。
- 2026-07-13：加入 Meng 2010 的 total-angular-momentum、tunneling 与 RPA 边界。
- 2026-08-11: added Peng-Chen 2022 Rh critical-frequency systematics and the configuration-fixed/no-pairing/mean-field boundary.
- 2026-09-20: added Frauendorf 2018 review bridge across TAC, wobbling, chirality, magnetic rotation and termination.

## 相关研究与核验线索

- **平面转动何时失稳**　三维倾斜轴推转可沿方位角追踪能量极小值。若平面解失稳并分出一对对称的非平面解，还需另行量子化，才能讨论左右手态的隧穿劈裂。 [[3d-tilted-axis-cranking|三维倾斜轴推转模型（3D-TAC）]]、[[three-dimensional-tac-chiral-orientation-energy-surface|Three-dimensional tilted axis cranking (TAC) chiral orientation energy surface and bifurcation]]、[[three-dimensional-tac-chiral-pitchfork-bifurcation|Three-dimensional tilted axis cranking (3D-TAC) chiral pitchfork bifurcation, aplanar orientation energy surface and tunneling barrier]]
- **倾斜角与形变的自洽调整**　多准粒子带的定态解要求角速度与角动量期望值平行。沿倾角改变时再放开 γ 形变，可检查冻结形变近似在哪些振幅下影响摆动谱。 [[doctoral-r1-g30-frauendorf-2000-npa-tilted-axis-cranking|S. Frauendorf（2000）]]、[[doctoral-r1-g37-oi-2001-wobbling-gamma-coupling|Makito Oi（2001）]]
