---
type: research-note
title: "`135Nd` 2025 TiP 扩展：新 `17/2−` 态与同谱系边界"
aliases: [135Nd 2025 tilted precession extension, same-lineage TiP extension]
created: 2026-10-31
updated: 2026-12-19
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
evidence_sources: [lv-2025-135nd, lv-2021-tilted-precession-135nd, lv-2019-chirality-135nd-reexamined, lv-bingfeng-2019-chirality-136nd-135nd-thesis, lv-2021-erratum-135nd-second-parent, book-casten-nuclear-structure-simple-perspective, 135nd-134pr-transition-identity-ledger-20261031, partner-em-interval-loso-audit]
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

**本库推断，2026-12-19。** [[lv-2025-135nd]] 作者稿第 4 页表 I、第 5 页图 4 和 §III.A，接受稿第 5–6 页。新态向 TiP1 与 D1 的光子强度为 1.2(1)、1.5(2)。采用两支均为纯 E2 的假设，得 $R=(1.2/1.5)(907.9/751.8)^5=2.0548$。在两个强度和两个能量的印刷误差相反端点得 1.656–2.578。作者给 2.0(5)。前者仅为敏感性计算，不能替代原误差。751.8 keV 表中缺单列角比和多极性。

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

### ND135-E2 第二母态和相位约束（2026-12-19）

[[lv-2021-tilted-precession-135nd]] 第 4 页图 3、第 6–7 页表 I–II 和第 8 页图 6(c,d) 显示 **TiP1 的 1127.1 keV、$15/2^-$ 态通过两条混合线馈入同一对末态**。末态顺序沿用上文的 TiP1、D1，以下用下标 $15,17$ 区分两个母态。表中最后一列是角分布门，光子强度另由总投影与门谱合取，按效率校正并归一到 198.8 keV。

| 末态 | $E_\gamma$（keV） | 由差值所得末态能量（keV） | $I_\gamma$ | $\delta(E2/M1)$ | $R_{\mathrm{DCO}}$（四极门） | $A_P$ | 图 6 的门（keV） |
|---|---:|---:|---:|---:|---:|---:|---:|
| TiP1 $13/2^-_2$ | 410.2(2) | 716.9 | 2.9(3) | −0.21(5) | 0.88(10) | −0.070(18) | 518 |
| D1 $13/2^-_1$ | 566.8(2) | 560.3 | 3.2(5) | −0.48(14) | 0.36(6) | −0.019(6) | 709 |

[[lv-2025-135nd]] 作者稿第 3 页图 1 把 410、567 与 752、908 keV 分别接到同一对末态。后一组相减得 716.6、560.5 keV。两组末态能量分别相差 0.3、0.2 keV，保留各表原数。2021 第 4 页、2025 第 2 页和 [[lv-bingfeng-2019-chirality-136nd-135nd-thesis]] PDF 第 66 页均指向 152 MeV 的同批 JUROGAM II 采集。两母态提供不同的矩阵元，逐门事件重叠及共同效率误差待核。高自旋手征伙伴的寿命无法替代这两行。

#### 逐门核对与可比性

- **518 门。** 2021 图 3–4 和第 7 页正文区分了下游 518.1 和上游 518.3 keV。前者从 716.9 keV 态发出，后者从 1645.4 keV 态馈入 1127.1 keV。图 4(c) 的 518–518 双门可见 410 峰。图 6(d) 的单个 518 门可能同时接受两种方向，直接用它比较两个分支会选择性增强 410 路。
- **709 门。** 2021 表 I 与 [[lv-2019-chirality-135nd-reexamined]] 刊版第 2–3 页图 1、表 I 允许同起点、同终点的两条路径。1836.0 keV 态可经 $708.9\to566.8$ 到 D1，也可经 $566.0\to709.3$ 到 D1，中间态分别为 1127.1、1269.8 keV。门线相距 0.4 keV，目标线相距 0.8 keV，第二路的 566.0 在门前，表 II 给 $\delta=-0.33(9)$。表列能量误差不能代替峰宽。原门窗、响应和分峰权重缺失，无法据此判定实际混入量。2019 学位论文 PDF 第 134 页表 6.1 同列 709.3。复查取得的 [[lv-2021-erratum-135nd-second-parent]] 第 2 页表 I，D1 的 709.3 归入新表，D3 的 566.2 改为 566.0。后者来自正宇称序列，须与此处的 TiP1 负宇称路径分开。
- **原图的限制。** 2021 第 5 页提及 567 的偏振，第 7 页图 5(c) 图题与图注写 618，横轴却在 560–570 keV，故采用表 II 的逐线值。2025 图 4(a) 的 121–613 双门同时标出 752 和 908，图 4(b) 的 362–738 门选中 D1 路。两篇展示谱的峰高都不能直接代入分支比。

#### 分离 E2 和 M1 后能确定什么

用 [[day21-135nd-same-input-falsification-design]] 的同母态光子率关系，在仅有 M1、E2、且角接受度与效率可比的条件下，令 $f(\delta)=\delta^2/(1+\delta^2)$。两支的 E2 份额为 4.224% 和 18.726%，与表 II 的 4.2(19)%、18.7(89)% 相符。每个母态各自消去寿命与公共归一，跨母态只比较无量纲比值。

$$
R_{15}=\frac{2.9}{3.2}\left(\frac{566.8}{410.2}\right)^5
\frac{f(-0.21)}{f(-0.48)}=1.0296,\qquad
M_{15}=\frac{2.9}{3.2}\left(\frac{566.8}{410.2}\right)^3
\frac{1-f(-0.21)}{1-f(-0.48)}=2.8174.
$$

$R$ 指 $B(E2)$ 比，$M$ 指 $B(M1)$ 比。改用表中舍入份额得 $R_{15}=1.0252$。误把两线都作纯 E2 得 4.5648，连相对 $R_{17}=2.0548$ 的高低关系也会反转。这里采用表 II 选定的混合比分支，缺原角分布似然，保留其它解的可能性。

两个 $15/2^-\to13/2^-$ 跃迁共用混合比相位约定。令 $e_T,e_D$ 和 $m_T,m_D$ 为它们到两个末态的实 E2 和 M1 约化矩阵元。双比消去相同的多极转换常数和各态整体相位，得到

$$
q=\frac{e_T m_D}{e_D m_T}
=\frac{\delta_T}{\delta_D}\frac{E_D}{E_T}=+0.6045,\qquad
q^2=R_{15}/M_{15}.
$$

两向量归一化内积平方为 $C_{EM}^2=(1+qx)^2/[(1+q^2x)(1+x)]$，其中 $x=M_{15}>0$。中心值 0.9431，单独翻转一条 $\delta$ 的符号会保留所有强度平方而给出 0.0638。对正 $q$，从 $C_{EM}^2$ 减去 $4q/(1+q)^2$，通分后的分子为 $(q-1)^2(qx-1)^2$。只用两条能量和有符号混合比各自的印刷误差端点得 $q\in[0.35628,1.05754]$，故在此范围内任意正光子强度比都给 $C_{EM}^2\geq 0.7747$。该条件限制了同一母态两种算符的相对方向，仍允许二者一起转动。

#### 两母态对共享混合角的检验

对两个母态的 E2 振幅，定义闭合乘积的符号 $\eta=\operatorname{sgn}(T_{15}D_{15}T_{17}D_{17})$。各态重新定相不改变它。相同的正交变换保留两向量的夹角，因而有

$$
C_{EE}^2=\frac{(1+\eta\sqrt{R_{15}R_{17}})^2}{(1+R_{15})(1+R_{17})}.
$$

按两组线强度复算的中心值，$\eta=+1,-1$ 分别给 0.9717、0.0333。$q$ 中只出现第一个母态，无法决定 $\eta$。即使固定 $\eta$，每个母态都有自己的 $a_i,b_i$，沿上文逆变换用同一个任意 $\theta$ 就可恢复两行。脚本在 $s^2=0.20,0.30$ 对两种符号分别回代。两个母态的自旋和组态不同，单一基矢选择规则属于额外假设。

| 额外假设 | 必要条件 | 保持光子强度、能量及 $R_{17}=2.0548$ 时的条件构造 $(\delta_T,\delta_D)$ | 回代 $R_{15}$ |
|---|---|---|---:|
| 两母态只耦合同一基矢 | $R_{15}=R_{17}$ 且 $\eta=+1$ | $(−0.245396,−0.380000)$ | 2.0548 |
| 两母态各只耦合互相正交的一个基矢 | $R_{15}R_{17}=1$ 且 $\eta=-1$ | $(−0.166063,−0.580000)$ | 0.4867 |

两例的 $\delta$ 都在各自印刷误差内。它们是可解性的反例，联合似然是否允许这两个点仍待查。遍历 $15/2^-$ 两条线的强度、能量、混合比共 64 个端点组合得 $R_{15}=0.317$–$3.663$。与作者给出的 $R_{17}=2.0(5)$ 比较，两种幅值条件都可满足。端点范围仅作灵敏度检验，表 II 已由 $\delta$ 换算的份额和 2025 原线强度各不重复计入误差。

**可证伪的观测条件。** 若中心值保持、上述六项和作者 $R_{17}$ 的半宽均缩至刊值的 40%，即 $\delta_T,\delta_D$ 半宽为 0.020、0.056，光子强度半宽为 0.12、0.20，能量半宽各 0.08 keV，$R_{17}$ 半宽为 0.20，再允许两个 E2 比各自乘以 0.97–1.03 的未知响应因子，最坏端点仍给 $R_{15}/R_{17}\leq0.988$、$R_{15}R_{17}\geq1.087$。此时两种选择规则均失效。放宽到各 4% 时前一上界变为 1.008，同基矢解重新可行。这里给出的是充分条件，实验排除还需有覆盖保证的联合区间，所有可行混合比分支和门系统误差都须进入该区间。

**复测与停止。** 优先用 2021 表 I 的 1051.8(5) keV 上馈线重取两支，核对 $2179.0-1051.8=1127.2$ keV。该线相对强度仅 0.25(3)，可用 284.3 keV 上馈作交叉检查。对照 518、709 原门与侧窗，联合拟合 566.0、566.8，分角组验算效率、取向和邻峰残差。对 1468.4 keV 态用共同上馈门复取并确认 751.8 的多极性。若要测 $\eta$，需能区分经两个 $13/2^-$ 中间态的相干双步 E2 路径干涉，例如约束多步库仑激发中连接两母态的两条路径及其余矩阵元。常规分辨级联的符合计数只给概率。即便测得闭合符号，确定基矢方向仍需一项独立定标的内禀耦合。现有原件缺逐门净峰、响应及联合协方差，本轮止于条件检验。

[第二母态复算脚本](../../system/scripts/nd135_second_parent.py)与[数值回执](../../outputs/l4/20261219-nd135-second-parent.json)记录输入哈希、回代、负对照和端点检验。

## 2026-12-20 近能门线身份审计

新增脚本 `system/scripts/nd135_gate_identity_audit.py` 固定 2019 VoR、2021 TiP、2021 勘误、2025 作者稿和接受稿五个输入哈希，并复算近能路径。

- 2021 表 I 的 TiP1 15/2− 母态为 1127.1→716.9 的 410.2 keV 和 1127.1→560.3 的 566.8 keV。
- 同一 2021 表还列出 1836.0→1270.0 的 566.0 keV。
- 2019/勘误路径保留 1269.8→560.5 的 709.3 keV。2021 表另列 1836.0→1127.1 的 708.9 keV。
- 566.0/566.8 相差 0.8 keV，709.3/708.9 相差 0.4 keV。四条路径的印刷能量均各自闭合，不能以能量闭合消除近线混入。
- 勘误明确 709.3 保持不变，566.2 改为 566.0，D6 的 841.4→841.2、998.1→997.5，并新增 558.9 与 953.2。

公开论文没有给出这两组近线的门宽、峰形协方差或响应转移权重。因而 709 门可能同时响应两条不同路径的判断仍是风险边界，不能估计污染比例，也不能直接改写 751.8/907.9 的作者比值。2025 DOI 获取器复用了已归档作者稿，未新增 APS 最终排版的独立证据。

同一回执还显示，两组候选路径的能量和分别为 `566.0+709.3=1275.3 keV` 与
`566.8+708.9=1275.7 keV`。两者相差仅 0.4 keV，均与各自印刷能级闭合。这个
结果支持“能量闭合不是身份判别器”的负结论。只有逐门峰形、门宽和响应转移权重才能
判断 709 keV 门中的两条路径占比，进而评估 751.8/907.9 比值的可比性。

## 2026-12-20 D6 勘误传播核查

对 2019 原刊、2021 勘误、2021 TiP 原文以及 2025 作者稿和接受稿执行了有界关键词核对。2019/勘误中的 `841.2`、`997.5`、新增 `558.9` 和 `953.2` 均属于 D6 高自旋表。2025 论文的正文、图 1/4 和 Table I 中没有使用这些 D6 跃迁，也没有把它们作为 1468.4-keV 新态的门或分支输入。

因此，D6 勘误不会直接传播到 2025 的 `751.8/907.9` 相对分支比。2025 分支比的主要剩余风险仍是 2021 TiP 低自旋门中的 `566.8/566.0` 和 `708.9/709.3` 近能路径、目标线 751.8 缺少独立多极性栏，以及同一 JUROGAM II 谱系的共同响应协方差。

该核查是版本与文本范围的负结果，不能替代原始门谱检查。

## Reproducibility

复算入口为 `python3 -B system/scripts/nd135_gate_identity_audit.py`，回执为 `outputs/l4/20261220-nd135-gate-identity-audit.json`。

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

- 2021 年的 1051.8 或 284.3 keV 门能否给出两支的共同归一，复核 518 与 709 门的近能双线影响？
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
| 2026-12-19 | ND135-E2 第二母态 | 待找同末态分支 | provisional | 1127.1 keV 两支可检验额外选择规则，刊表误差范围内存在同向与正交两解。优先复核原门和相位。 | [[lv-2021-tilted-precession-135nd]] |

## Codex Self-Audit

P0 为同一母态和 751.8 keV 的 E2 假设。P1 为相位、上门和共同归一的误差。旧记录采用含机构封面的接受稿，正文页码比该 PDF 物理页少 1。查新范围为本库、APS 题录及两版作者稿，未以相同数据验证唯一的微观机制。

第二母态由 Codex 直接目核上述图表。2026-12-19 以 135Nd、TiP1、1127.1、410.2、566.8、1468、混合比与库仑激发为检索词，核对本库馆藏及 APS、Liverpool、Crossref 等公开记录。本轮未找到给出四条 E2 闭合相位或逐门协方差的独立实测。按原刊跨表匹配两支的置信度较高，受 518、709 门组分和选根限制，$R_{15}$ 仅作中等置信的条件复算。相位界与精度例属本库推导，未作独立实验确认。
