---
type: synthesis
title: "JCNP 协变密度泛函微观势能面与跨质量区三轴刚软性演化专题"
aliases: [JCNP势能面研究, CDFT三轴刚软性, jcnp-cdft-pes-triaxial-softness]
created: 2026-11-07
updated: 2026-12-17
status: active
review_status: unreviewed
scope: cdft-potential-energy-surfaces-and-triaxial-rigidity-softness
confidence: low
previous_confidence: high
sources: [nuclearmap-jcnp-pc-pk1, zamfir-casten-1991-gamma-softness-triaxiality, poves-2020-limits-assigning-nuclear-shape, frauendorf-2024-wobbling-review, ding-2012-phd-thesis-127-128i-high-spin, qiang-2019-high-spin-130-131ba-87zr, che-2007-high-spin-108-112ru-134-135ba]
tags: [jcnp, cdft, pes, triaxiality, gamma-softness, moments-of-inertia]
---

# JCNP 协变密度泛函微观势能面与跨质量区三轴刚软性演化专题

## Question and Scope

JCNP 核图给出的平衡形变，能在多大程度上约束六个质量区的 $\gamma$ 刚软性？2026-11-01 的 NuclearMap 快照可以逐核核对一批偶偶核的平均场形变字段，另有 $^{132,134}\mathrm{Ce}$ 的两张势能图。**六区势垒大小及刚软性排序的置信度为低**。确定极小点后，还需知道离开极小点的能量代价，以及指定量子态在这一势阱中的展宽。

## Evidence Matrix

下表按 [[nuclearmap-jcnp-pc-pk1]] 所存 `nuclearmap-obs.js` 的 `RHB(Z,N)` 函数逐行核对。数对按核素顺序列出 `obs[0]` 和 `obs[1]`，沿用来源页 NMAP-2、3 对 $(\beta,\gamma)$ 的解释，角度单位为度。行号指这份快照。各行共享同一计算框架，不能据此估计泛函间的系统误差。

| 质量区 | 核素与脚本行号 | 快照中的数对 | 对原判断的约束 |
| --- | --- | --- | --- |
| $A\approx60$ | $^{66}\mathrm{Ge}$ 第 267 行，$^{68}\mathrm{Se}$ 第 296 行 | $(0.25,60)$，$(0.26,60)$ | 两项都落在扁椭轴端。第二个极小和通往它的鞍点仍需二维网格定位。 |
| $A\approx80$ | $^{76,78}\mathrm{Kr}$ 第 331–332 行，$^{78,80}\mathrm{Sr}$ 第 365–366 行 | 四项均为 $(0.00,0)$ | 在所报精度下 $\beta=0$，此时 $\gamma$ 无法区分形状。旧稿的共同三轴极小缺乏支持。 |
| $A\approx100$ | $^{104,106}\mathrm{Ru}$ 第 486–487 行，$^{106,108}\mathrm{Pd}$ 第 524–525 行 | Ru 为 $(0.26,24)$、$(0.27,28)$，Pd 为 $(0.18,0)$、$(0.17,0)$ | 同一区域内极小位置已有差异。四个点均缺沿 $\gamma$ 路径的能量起伏。 |
| $A\approx130$ | $^{130,132}\mathrm{Ba}$ 第 726–727 行，$^{132,134}\mathrm{Ce}$ 第 763–764 行，$^{134,136}\mathrm{Nd}$ 第 810–811 行 | Ba 为 $(0.19,12)$、$(0.16,0)$，Ce 为 $(0.22,17)$、$(0.17,0)$，Nd 为 $(0.24,21)$、$(0.20,21)$ | $N=76$ 时 Ba、Ce 的轴端解与 Nd 的非轴解并存。第 755–803 行的 Ce 分支缺 $N=75$ 条目。 |
| $A\approx160$ | $^{168}\mathrm{Er}$ 第 1026 行，脚本第 1070、1126 行分别进入 $Z=70,72$ 分支 | Er 为 $(0.36,0)$，无 $Z=71$ 分支 | $^{163,165}\mathrm{Lu}$ 的高自旋三轴超形变带需要各自转频和组态下的计算。Er 基态不能约束 Lu 的第二势阱。 |
| $A\approx190$ | $^{192,194}\mathrm{Pt}$ 第 1299–1300 行，$^{196}\mathrm{Hg}$ 第 1350 行 | $(0.16,39)$，$(0.15,39)$，$(0.12,60)$ | 扁椭侧的非轴位置和轴端位置都出现。手征性还需指定能带的角动量几何和跃迁证据。 |

## Synthesis

**铈同位素的平衡形变。** 在同一清单的 `132Ce_Z058N074_pes.png` 和 `134Ce_Z058N076_pes.png` 中，红星分别位于非轴区和 $\gamma=0^\circ$ 边界，与脚本第 763、764 行相符。两图的色标均为 0–10 MeV。图像与脚本是同一计算的两种呈现。星标和色阶足以区分两核极小的位置，却缺少复算鞍点高度和插值误差所需的逐点能量。用两个偶偶邻核约束 $^{133}\mathrm{Ce}$ 时，奇中子阻塞、配对和转动频率都可能改变极小位置。

**低自旋偶偶核的谱学检验。** 取同一条 $\gamma$ 带中自旋为 $J$ 的能级激发能 $E(J_\gamma^+)$，以 $2_1^+$ 态的激发能归一化。[[zamfir-casten-1991-gamma-softness-triaxiality]] 刊页 267 式 (2) 及下文给出

$$
S(4,3,2)=\frac{E(4_\gamma^+)-2E(3_\gamma^+)+E(2_\gamma^+)}{E(2_1^+)}.
$$

Wilets–Jean 极限给出 $-2$，$\gamma=30^\circ$ 的 Davydov 刚性转子给出 $+1.67$。刊页 268 图 2 显示，弱的 $\gamma$ 依赖就能显著改变交错量，因此中间值仍可对应软势。应用时需核对带归属、相邻态混合及带内外 $E2$ 矩阵元。相关判据见 [[gamma-soft-vs-gamma-rigid-diagnostics]] 和 [[gamma-soft-deformation-evidence-map]]。

## Counter-evidence

- **有效角接近 $30^\circ$ 仍可有明显涨落。** [[poves-2020-limits-assigning-nuclear-shape]] 的 arXiv:1906.07542v2 第 3 页表 I、第 4 页第 VI 节给出 $^{76}\mathrm{Ge}$ 的有效角 $28^\circ$ 和 $18^\circ$–$36^\circ$ 的范围。后者由组态相互作用壳模型的质量四极不变量及 $\cos(3\gamma)$ 涨落映射而来，描述该模型态的展宽。$18^\circ$ 是全宽，不能当作实验标准误差或换算成邻核的势垒。
- **偶偶核芯的软性不足以排除奇核摆动。** [[frauendorf-2024-wobbling-review]] 的 arXiv:2405.02747v1 第 24–25 页图 44、45 及相邻讨论中，作者用相同参数的三轴投影壳模型同时解释 $^{134}\mathrm{Ce}$ 的偶自旋下移和 $^{135}\mathrm{Pr}$ 的横向摆动特征。另两种软芯耦合计算给出不同的摆动能趋势。这一模型分歧限制了跨核推论，具体带的判别仍依赖带间 $E2/M1$ 分量与竞争组态。

## Model Dependence

快照 `nuclearmap-theory.html` 第 143–147 行说明，PC-PK1 三轴相对论 Hartree–Bogoliubov（RHB）计算采用有限程可分离配对力，约束质量四极矩得到 $E_{\mathrm{RHB}}(\beta,\gamma)$。第 150–160 行给出五维集体哈密顿量。集体势从总能面扣除零点运动能，振动质量采用推转近似，转动惯量采用 Inglis–Belyaev 公式。局域化程度取决于集体势和动能两部分。仅有这一路径的四极约束也无法判定八极方向的软度。曲面术语见 [[collective-quadrupole-pes-and-gamma-softness]]。

以同一能量面 $V$ 上的极小点 $m$ 和连接两个势阱的鞍点 $s$ 为例，势垒取 $\Delta V=V(s)-V(m)$。固定 $\beta$ 的截线起伏、沿 $V_{\min}(\gamma)=\min_\beta V(\beta,\gamma)$ 的能量起伏 和通往另一势阱的鞍点高度可能不同。若只见单谷，宜给出指定路径、角区间和能量变化，另报极小附近的曲率及角度单位。

## Confidence Notes

- **高**，限于所存脚本的逐行读数、两幅 Ce 图的星标位置及原文明确给出的模型定义。表中数位只反映文件精度。
- **中**，限于把这两种 Ce 平衡形变作为相邻偶偶核芯的候选输入。输入来自单一泛函，尚缺配对变化和奇粒子极化的定量比较。
- **低**，对应页首 `confidence` 所指的六区三轴刚软性演化。各区缺少可比的逐核原始能量网格、指定路径的势垒和相同核态的动力学约束，跨区排序及据此判定手征、摆动的论断均缺依据。

## Limitations and Missing Evidence

逐核重判时需能从同版网格追溯能量零点、约束坐标、组态、转频及零点修正。先检验网格加密与配对变化能否改变极小或鞍点，再比较同一核态的集体概率分布、交错量和带内外 $E2$。若宽分布与窄分布在数据误差内同样可行，保留两解。只有在这些变化下仍能区分的核态，才有依据参与跨区比较。

## Sources

- [[nuclearmap-jcnp-pc-pk1]] 的 NMAP-1 至 NMAP-6 对应 `raw/figures/gpt/learning-daily/20261101-day29-133ce-nuclearmap-pes/manifest.json` 所列四件原件。表中其余核素由本页回读同一脚本补列。
- [[ding-2012-phd-thesis-127-128i-high-spin]] 印刷页 63–65 表 5.2、图 5.7 给出 $^{127}\mathrm{I}$ 的组态限定势能面。[[che-2007-high-spin-108-112ru-134-135ba]] 印刷页 95 用总 Routhian 面（TRS）计算解释 $^{108,112}\mathrm{Ru}$ 的形变。[[qiang-2019-high-spin-130-131ba-87zr]] 印刷页 75 讨论 $^{130,131}\mathrm{Ba}$ 的高自旋组态。这三篇论文提供不同核态和计算条件的对照，均不足以补齐 JCNP 六区网格。

## Evolution Log

2026-12-17，Codex 复核。旧稿曾把六区数表作为确定的形变和势垒系统学，修订前页级判断为中。$^{132}\mathrm{Ce}$ 旧列的 $23^\circ$ 与快照第 763 行的 $17^\circ$ 冲突，约 400 keV 的旧势垒缺少鞍点坐标和能量记录。现用逐核字段取代原数表，六区排序改判为低。
