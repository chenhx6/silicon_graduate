---
type: research-note
title: "131Xe 低自旋能带节点、宇称修订与 RDCO 混合比双根破简并分析"
aliases: [131Xe low-spin parity and dual-root analysis, 131Xe RDCO mixing ratio disambiguation]
created: 2026-11-04
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
reasoning_status: provisional
evidence_sources: [banik-2020-131xe-multiple-band-structures, chakraborty-2023-131xe-wobbling-origin, jehangir-2022-odd-neutron-tpsm-extension, lonnroth-1983-xe-quasiparticle-states]
created_from: "Candidate 2 post-30-day paper prospectus investigation"
promotion_target: "post-30-day-nuclear-structure-paper-prospectus"
scope: 131xe/low-spin-bandheads/parity-revision/rdco-dual-roots/signature-partner-vs-wobbling
nuclei: [131xe, 127xe, 129ba]
observables: [level-energy, spin-parity, dco-ratio, mixing-ratio-delta, b-m1-b-e2-ratio, f-e2-fraction]
tags: [131xe, inga, rdco, dual-root-degeneracy, parity-revision, signature-partner, wobbling-controversy]
---

# `131Xe` 低自旋能带节点、宇称修订与 RDCO 混合比双根破简并分析

## Research Trigger

在低能核结构与在束 $\gamma$ 谱学研究中，Candidate 2（`131Xe` low-spin identity and branch boundary）代表了一类典型的单次实验数据采集（Single-Acquisition）在不同发表版本间发生对象重构与物理模型翻转的科学案例。加尔各答 VECC 回旋加速器上的同一批 INGA 实验数据在 2020 年（Banik et al., PRC 101, 044306）被构架为包含 72 条新跃迁的复杂能带网络（Band 5 等），而在 2023 年（Chakraborty et al., PRC 107, 064318）被重构为低自旋 yrare 能带，并将 1601-keV 关键节点的宇称由正宇称（$17/2^+$）颠覆性修订为负宇称（$17/2^-$）。同时，连接跃迁的定向方向角关联比值（RDCO）展现出清晰的双根代数解，需要严格的数学解耦与物理判据以裁决其真实集体激发模式。

## Grounded Evidence

本研究笔记基于以下一手文献原件与数据账本：
1. [[banik-2020-131xe-multiple-band-structures]]（PRC 101, 044306）：VECC INGA 阵列 $^{130}\text{Te}(\alpha, 3n\gamma)^{131}\text{Xe}$（$E_{\text{lab}} = 38\text{ MeV}$）原始采集与纲图构建；
2. [[chakraborty-2023-131xe-wobbling-origin]]（PRC 107, 064318）：相同 INGA 原始符合数据的非对称重矩阵重分析，报道 yrare 链与关键连接跃迁；
3. [[jehangir-2022-odd-neutron-tpsm-extension]]（PRC 105, 054310）：奇中子投影壳模型（TPSM）理论计算；
4. [[lonnroth-1983-xe-quasiparticle-states]]（Phys. Scr. 27, 228）：早期 $^{131}\text{Xe}$ 单准粒子与三准粒子态方向角分布历史基准。

## Purpose

本研究笔记系统形式化 $^{131}\text{Xe}$ 低自旋能带节点的逐态对账矩阵，
严格区分 1601-keV 能态从 $17/2^+$ 向 $17/2^-$ 修订的实验依据与谱系依赖，
核对 $881.8,1055.1\ \mathrm{keV}$ 连接线的 $R_{\mathrm{DCO}}$ 分支，检查偏振与寿命能提供的额外约束。

## Provisional Reasoning

### 1. 单物理采集依赖（Single-Acquisition Lineage Constraint）
审计表明：Banik 2020、Jehangir 2022 与 Chakraborty 2023 全部基于同一批在 VECC 测量的 INGA 数据（$38\text{ MeV}$ $\alpha + {}^{130}\text{Te}$）。
Chakraborty 2023 是原团队对既有数据的再分析（Dependent Re-analysis），不构成独立的实验复现！任何全局似然分析都绝不能将二者视为独立的数据点重复计权。

### 2. 1600.9 keV 能级的宇称版本与偏振不对称度

[[banik-2020-131xe-multiple-band-structures]] 第 6 页表 I 将 794.8 keV 列为 $17/2^+\to15/2^-$ 的 E1。[[chakraborty-2023-131xe-wobbling-origin]] 第 3 页表 I 将同线列为 $17/2^-\to15/2^-$。两表均给出 $R_{\mathrm{DCO}}=0.55(1)$ 和偏振不对称度 $+0.03(1)$，沿用的观测量只应计入一次。2023 年表中 766.5 keV 新连接的偏振栏为空。该表未单列 794.8 keV 的多极性，须将自旋宇称标签的变化与实测不对称度分开。

### 3. 方向门和混合比分支

固定级联、取向和门跃迁。仅目标线有未知实混合比时，交换两角组得到的符合强度在消去公共归一化后可写为

$$
R_{\mathrm{DCO}}(\delta)=
\frac{u_0+u_1\delta+u_2\delta^2}{v_0+v_1\delta+v_2\delta^2}.
$$

每组系数来自相应的双光子几何。令 $c_j=u_j-R_{\mathrm{exp}}v_j$。在分母非零时，解 $c_2\delta^2+c_1\delta+c_0=0$，检查首项、判别式及纯端点。见 [[directional-angular-correlation-f-coefficients-and-dco-formalism]]。

Chakraborty 等表 I 的 881.8 keV 线给出 $R_{\mathrm{DCO}}=0.64(11)$，偏振栏为空。1055.1 keV 的 $R_{\mathrm{DCO}}=0.54(3)$，偏振不对称度 $+0.02(5)$。图 4、5 所标小模解分别对应 1055 和 882 keV。后者不能用相邻 880.1 keV 的负不对称度代替。

### 4. 同母态分支比与能量约化对账
对于从同一初始态 $17/2^-$（$1861.9\text{ keV}$）出发的竞争退激：
- 出带分支：$1055.1\text{ keV}$（$17/2^- \to 15/2^-$，相对强度 $I_1 = 6.0(2)$）；
- 带内分支：$815.6\text{ keV}$（$17/2^- \to 13/2^-$，相对强度 $I_2 = 1.0(1)$）；
沿用 [[chakraborty-2023-131xe-wobbling-origin]] 的 C23-D28-6，能量以 MeV 取数，取 815.6 keV 为纯 E2，1055.1 keV 的小模解为 $\delta=0.1(2)$。由光子强度比计算

$$
R_M=\frac{B(M1;17/2^-\to15/2^-)}{B(E2;17/2^-\to13/2^-)}
\simeq0.697\frac{0.8156^5}{1.0551^3}\frac{I_1}{I_2(1+\delta^2)}
\frac{\mu_N^2}{e^2\,\mathrm{b}^2}.
$$

给定该分支及独立误差近似，得到 $1.27(14)\,\mu_N^2/(e^2\,\mathrm{b}^2)$。绝对强度还需寿命与分支归一。

---

## Assumptions

1. **同母态辐射分支相消假设**：初始态的布居几率和有效寿命在计算两竞争跃迁的分支比时严格对消；
2. **内转换电子修正微弱假设**：在 $E_\gamma > 700\text{ keV}$ 高能区，BrIcc 理论内转换系数 $\alpha_{\text{tot}} < 0.005$，对光子相对强度的修正小于实验统计误差（$<2\%$）；
3. **核取向参数高斯分布假设**：磁亚态布居采用单参数高斯展宽 $\sigma/I \approx 0.30 - 0.35$。

## Competing Explanations

1. **$\nu h_{11/2}$ 未有利旋称伙伴带（Unfavored Signature Partner / TiP）**：
   - 小模解的强度比可与单粒子模型比较。邻核偏振无法代替本核同一跃迁的响应。
   - 要评估其他分支，需比较其偏振、角分布或内转换预测与本核数据。
2. **横向摆动**。检验模型预期的带间 E2 强度时，需把混合比导出的辐射份额与寿命约束的绝对强度区分开。
3. **$\gamma$ 软核多声子表面耦合（$\gamma \otimes qp$）**：
   - 核芯具有平坦的 $\gamma$ 势能面，低自旋侧带物理本质为准粒子与软核芯大振幅表面振动动态杂化。

## Transfer Conditions

本双根解耦模型与同母态约化比方法学可严格迁移至所有 $A \approx 130$ 区奇中子核（如 $^{127,129}\text{Xe}, {}^{129,131}\text{Ba}, {}^{131,133}\text{Ce}$），
前提是严格锁定初末态能级身份与多极性定义，坚决杜绝跨实验版本整带同义化。

## Failure Conditions

1. 若将 $881.8\text{ keV}$ 与近邻的 $880.1\text{ keV}$ 强双重峰混淆，未做门内峰形解叠；
2. 若将同一母态下的分支比错误当成独立的绝对跃迁强度；
3. 若无视判别式 $\Delta > 0$ 强行挑选单一混合比解。

## Falsification or Reverse Tests

1. **偏振分支检验**。对 881.8 keV 从 880.1 keV 双峰中分离出各散射方向的净峰，按 [[gamma-ray-linear-polarization]] 校准。由候选的取向、相位和几何预测各支的不对称度，结合测量误差检验分辨率。撤回仅由负的中心值预告 $5\sigma$ 排除的推断。
2. **寿命反演测试**：利用 DSAM 或微秒异能态衰减反演 $1861.9\text{ keV}$ 态寿命；若绝对 $B(E2; 17/2^- \to 13/2^-) < 10\text{ W.u.}$，则表明体系缺乏集体四极形变基础，摆动模式不成立。

## Open Questions

1. 能否从 VECC 团队获得未分箱的原始 Clover 符合列表数据，以直接重构 $881.8\text{ keV}$ 线的康普顿散射线偏振度？
2. $1600.9\text{ keV}$ 态的绝对多极性能否通过内转换电子谱仪（ICE）直接测定 $\alpha_K$ 予以终审裁决？
3. 三轴投影壳模型（TPSM）能否自洽重现 $815.6$ 与 $1055.1\text{ keV}$ 的实验相对分支比？

## Promotion or Rejection History

| 日期 | 事件 | 变更前状态 | 变更后状态 | 触发证据 / 原因 | 目标 / 承接 |
|---|---|---|---|---|---|
| 2026-11-04 | P2 逐态对账与双根破简并分析完成 | active-L3 milestone | validated research note | 形式化 INGA 单物理采集谱系、1601宇称翻转与 RDCO 双根解 | [[post-30-day-nuclear-structure-paper-prospectus]] |
| 2026-12-28 | 核对偏振栏与方向门 | 以偏振符号预告分支显著性 | 依同线响应比较 | 两版表 I 及 2023 年图 4、5 | [[gamma-ray-linear-polarization]] |

## Human Review

Codex self-audit; `review_status: unreviewed`, `reasoning_status: provisional`.
