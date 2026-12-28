---
type: method
method_type: experimental-analysis-contract
title: "手征双重带与摆动运动的实验判据、争议证伪与裁判法典"
aliases: [手征摆动判据与证伪, 摆动实验判据法典, 135Pr证伪反转分析, 实验谱学五道门]
created: 2026-11-01
updated: 2026-12-28
status: ai-draft
review_status: unreviewed
tags: [wobbling-criteria, chiral-doublet-bands, 135pr-controversy, linear-polarization, falsification-protocol]
---

# 手征双重带与摆动运动的实验判据、争议证伪与裁判法典

## Purpose

### 国际背景与学术危机反思

在 2015–2021 年期间，国际核物理界在 $A\approx 130$ 质量区掀起了寻找“低自旋摆动运动（Low-spin wobbling）”的热潮，先后报道了 $^{135}\text{Pr}, {}^{133}\text{La}, {}^{187}\text{Au}, {}^{127}\text{Xe}, {}^{105}\text{Pd}, {}^{133}\text{Ba}$ 等十余个核素。

然而，根据 Petrache 2024 专著（特别是由郭松、吕冰锋撰写的第 5 章，以及 Nomura 撰写的第 11 章），这一批低自旋摆动主张面临着严重的**实验与理论双重危机**：
1. **混合比的多解**。仅拟合一个角分布系数可能留下两支。检验哪一支与数据相容，要比较偏振、角分布和其他独立观测的实际预测。
2. **理论危机（$\gamma$ 软核假象）**：微观自洽模型表明这些核素的有效三轴势能面极浅，具有强烈的 $\gamma$ 柔软度，原本宣称的“摆动带”在物理本质上是准粒子与大振幅 $\gamma$ 振动声子耦合（$\gamma \otimes qp$）的产物。

为避免重蹈覆辙，本 Wiki 结合 Petrache 2024 专著总结确立严密的**“五道门”实验裁判法典**。

---

## Inputs and Assumptions

### 手征双重带的黄金裁判判据（“孟杰判据”）

宣称一对能带为手征双重带（Chiral Doublet Bands），必须严格同时满足以下**四大判据**：

1. **能级能量近简并（Energy Near-Degeneracy）**：
   两带各能级能量差 $\Delta E(I) = E_2(I) - E_1(I)$ 在中高自旋区通常保持在几十至一两百 keV 内，且呈现平缓或平台特征。
2. **相同的动力学转动惯量与回弯行为（Identical Moments of Inertia）**：
   动力学转动惯量 $\mathcal{J}^{(2)}(I) = 4 / (E_\gamma(I \to I-2) - E_\gamma(I-2 \to I-4))$ 随转动频率 $\hbar\omega$ 的演化高度重合，且在相近频率处发生粒子对解耦回弯。
3. **带内电磁跃迁几率高度对称（Electromagnetic Symmetry）**：
   带内 $B(E2)$ 强度相近，且带间跃迁与带内跃迁的约化矩阵元呈现特征的交错反相波动（$B(M1)_{\text{in}}$ 与 $B(M1)_{\text{out}}$ 具有选择定则对称性）。
4. **自旋-能量奇偶交错效应（$S(I)$ 参量收敛）**：
   定义能量交错参量 $S(I) = [E(I) - E(I-1)] / 2I$。手征带对该参量在两带间展现对称性收敛，而非传统旋称伙伴带的剧烈反向劈裂。

---

## What It Can Establish

### 理论判据与可观测量

## What It Cannot Establish Alone

### 摆动运动激发的“五道门”裁判准则

只有当一个候选带顺序跨越以下五道严苛的裁判门时，方可被确认为真实的量子摆动运动：

```
[第 1 道门：能量间距准则]
   ├── 摆动能量 Ew(I) = E(I, nw=1) - [E(I-1, nw=0) + E(I+1, nw=0)]/2
   └── 必须具有物理合理的频率（TW 下 dEw/dI < 0，LW 下 dEw/dI > 0）
            │ (通过)
            ▼
[第 2 道门：自旋宇称与级联选择定则]
   ├── 摆动声子激发使自旋改变 1（Delta I = 1）
   └── 两带宇称严格相同（pi(nw=1) == pi(nw=0)），严防将负宇称八极或单极态误认！
            │ (通过)
            ▼
[第 3 道门：电磁多极性与混合比分支]
   ├── 由具体模型给出带间跃迁的多极混合和绝对强度预期
   └── 按各支的偏振、角比或内转换响应比较，保留无法区分的分支
            │ (通过)
            ▼
[第 4 道门：集体增强跃迁几率比值]
   ├── B(E2; nw=1 -> nw=0) / B(E2; in-band) 必须满足集体进动特征（通常为 0.2 ~ 0.5）
   └── 必须测定绝对激发态寿命（DSAM 或 RDM），排除单粒子跃迁阻碍假象！
            │ (通过)
            ▼
[第 5 道门：三轴势能刚性验证]
   └── 微观理论计算（CDFT/TAC/PRM）必须证实核芯在对应自旋下具有明确的 gamma 刚性，
       排除大振幅 gamma 振动软核耦合假象！
            │ (全部通过)
            ▼
    【综合比较摆动与竞争解释的证据】
```

---

## 4. 经典分支争议案例：$^{135}\text{Pr}$ 的横向摆动与伙伴带解释

在 2015 年，Matta 等在 PRL 中提出 $^{135}\text{Pr}$ 的横向摆动解释；后续实验与再分析对连接线的混合比分支给出不同结果。

### 747 keV 连接线

1. [[matta-2015-transverse-wobbling-135pr]] 图 2、3 和表 I 的 747.0 keV 线为 $17/2^-\to15/2^-$。Gammasphere 角分布给出 $\delta=-1.24(13)$，INGA 测到计数不对称度 $A=+0.047(12)$。
2. [[lv-2022-evidence-against-wobbling-135pr]] 第 3 页图 2(a) 用 $-1.24,-0.64$ 比较旧角分布。新测 747.3 keV 的 $P=+0.04^{+0.08}_{-0.13}$ 与 $R_{ac}=0.37(4)$ 联合给出 $\delta=-0.47^{+0.09}_{-0.22}$。偏振中心值为正，联合结果的 M1 辐射份额约为 $82\%$。
3. [[sensharma-2026-evolution-chirality-transverse-wobbling-135pr]] 图 12 在固定 $\sigma/I=0.2$ 条件下重分析旧数据，偏好大模解。比较三者须区分独立测量和同源重拟合。

2026-12-28 撤回本页旧算例的假设角系数、按正负号选根和联合显著性。[[pr135-gammasphere-vs-jurogam-joint-likelihood-audit-20261101]] 记录了错误输入与核对过程。线偏振所能约束的分支取决于 [[gamma-ray-linear-polarization]] 的完整响应。


## Sources

- [[triaxial-collective-modes-unified-theory-and-spectroscopy]]
- [[nuclear-spectroscopy-and-structure-master-field-manual]]
