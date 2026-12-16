---
type: concept
title: "同核异能态微观机制、K-阻碍跃迁与在束谱学时间窗判据"
aliases: [同核异能态机制, K异能态, Nuclear Isomers, 跃迁阻碍因子, 延迟符合时间窗]
created: 2026-11-01
updated: 2026-11-01
status: ai-draft
review_status: unreviewed
tags: [nuclear-isomers, k-quantum-number, transition-hindrance, spin-traps, delayed-gamma-spectroscopy]
---

# 同核异能态微观机制、K-阻碍跃迁与在束谱学时间窗判据

## Definition

### 物理全景：同核异能态（Isomer）定义与四大分类

在原子核激发态能谱中，大多数电磁辐射退激（$\gamma$ 跃迁）发生在飞秒至皮秒量级（$10^{-15} \sim 10^{-12}\text{ s}$）。然而，当电磁跃迁几率由于波函数空间重叠极小、自旋跨度过大或对称性量子数守恒受到极端阻碍时，激发态寿命可延长至纳秒（ns）、微秒（$\mu\text{s}$）、毫秒乃至数年。在实验谱学上，通常将**半衰期 $T_{1/2} \ge 1\text{ ns}$ 的激发态定义为同核异能态（Nuclear Isomer）**。

根据 Ashok Kumar Jain《Nuclear Isomers: A Primer》（Springer 2021）与 Bohr & Mottelson《Nuclear Structure》Vol. II，同核异能态由以下四大微观机制主导：

```
                         【同核异能态四大物理机制】
                                     │
        ┌─────────────────┬──────────┴──────────┬─────────────────┐
        ▼                 ▼                     ▼                 ▼
  【自旋陷阱】      【Seniority 异能态】    【K-同核异能态】    【形状共存异能态】
  (Spin Traps)     (Seniority Isomers)     (K-Isomers)      (Shape Isomers)
  - Delta I 极大    - 对称性导致矩阵元      - 轴对称形变核    - 空间两不同形变
  - 相空间严重压缩    对消 (B(E2) ~ 0)      - 投影 Delta K > L  势阱间微观势垒阻断
```

---

## Necessary Assumptions

### $K$-同核异能态与跃迁禁戒度数学理论

### (1) $K$ 量子数与禁戒度 $\nu$
在强四极形变的轴对称原子核中，角动量在内禀对称轴（$z$ 轴）上的投影分量 $K$ 是一个良好的渐近守恒量子数。
对于极数为 $\lambda$ 的电磁跃迁（如偶极 $\lambda=1$ 或四极 $\lambda=2$），电磁跃迁算符张量阶数为 $\lambda$，选择定则严格要求：
$$|\Delta K| = |K_i - K_f| \le \lambda$$
当激发态具有很高的多准粒子对齐 $K$ 值（例如两准中子态 $K^\pi = 8^-$），而其下方只有基态转动带（$K=0$）可供退激时，$|\Delta K| = 8 > \lambda = 1, 2$。此时辐射跃迁被称为 **$K$-禁戒跃迁（$K$-forbidden transition）**。

定义**禁戒度（Degree of forbiddenness）**：
$$\nu = |\Delta K| - \lambda$$

### (2) Weisskopf 阻碍因子与折合阻碍度 $f_\nu$
实验测量的半衰期 $T_{1/2}^{\text{exp}}$ 与 Weisskopf 单粒子跃迁估计值之比定义为总阻碍因子：
$$F_W = \frac{T_{1/2}^{\text{exp}}}{T_{1/2}^{\text{sp(Weisskopf)}}}$$
实验和微观微扰论表明，由于微小的 Coriolis 相互作用或三轴形变诱发的杂化混合，每增加一级禁戒，跃迁波函数混合几率约下降两个数量级。为此定义**单级折合阻碍度（Reduced hindrance factor per degree of forbiddenness）**：
$$f_\nu = (F_W)^{1/\nu} = \left( \frac{T_{1/2}^{\text{exp}}}{T_{1/2}^{\text{sp}}} \right)^{1/(|\Delta K| - \lambda)}$$

**经验判决准则**：
- 对于严格的轴对称好转子（Axially symmetric rigid rotor），$f_\nu$ 通常稳定在 $50 \sim 300$ 之间；
- **如果实验测得的 $f_\nu < 10$（异常低阻碍），则表明原子核的轴对称性受到严重破坏，系统具有强烈的非轴对称三轴形变（Triaxiality）或极大的 $\gamma$ 软度，使得 $K$ 量子数完全混杂（$K$-mixing）！**

---

## Discriminating Observables

### 特征谱学观测量

## Supporting Evidence

### 在束 $\gamma$ 谱学实验设计中的时间窗应对

同核异能态对在束核物理实验装置的几何与定时逻辑具有决定性影响：

1. **束内即时符合截断（Prompt Coincidence Cutoff）**：
   如果高自旋能带通过一个 $T_{1/2} > 50\text{ ns}$ 的异能态向下退激，那么上方的级联 $\gamma$ 射线与异能态下方的跃迁在标准的即时符合时间窗（通常 $2\tau \approx 20 \sim 50\text{ ns}$）内将**失去时间符合关联**！
   - *对策*：必须在离线分析时打开加宽的时间选门，或采用“延迟门（Delayed Gate）”与脉冲束流（Pulsed Beam）时间结构（RF-TDC）进行时间关联重构。
2. **靶室内反冲飞出靶位（Flight-out-of-view Effect）**：
   熔合反冲核在真空靶室中具有速度 $v \approx 2\% c \approx 6\text{ mm/ns}$。
   若异能态寿命为几纳秒，反冲核将在飞行数厘米后才发射 $\gamma$ 射线，导致发射点严重脱离 HPGe 阵列的聚焦几何中心，引起强烈的角畸变与效率损失。
   - *对策*：必须采用厚靶停阻衬底（如金/铅衬底，反冲停阻时间约 $1\text{ ps}$），使反冲核瞬间停在靶位点处退激，彻底消除空间飞行弥散！

## Counter-evidence and Competing Interpretations

1. **模型适用边界与唯象近似**：微观壳模型、准粒子平均场与宏观转子模型在不同角动量与激发能区具有内在自由度截断；
2. **实验替代解释**：能级能量简并与电磁跃迁比值可能受到形状共存、非简谐声子振动及准粒子组态重组的竞争干扰。

## Our Current Position

本 Wiki 将该物理概念建立于自洽微观动力学与严格实验可观测量之上，作为解析与裁判前沿集体运动模式的标准科学基准。


## Sources

- [[triaxial-collective-modes-unified-theory-and-spectroscopy]]
- [[nuclear-spectroscopy-and-structure-master-field-manual]]

## 相关研究与核验线索

- **²³⁶U 异能态的退激分支**　电子谱补出了 γ 谱未见的低能线。687 keV 跃迁还需同时考虑 M2 和转换异常的 E1 两种解释。 [[clark-et-al-1979-u236-isomer-spectroscopy|D. D. Clark（1979）]]
- **低能核异能态的读出**　查阅 ²²⁹Th 的布居、辐射衰变和内转换读出时，需同时核对离子电荷态与电子环境。 [[beeks-2021-thorium-229-isomer-nuclear-clock|Kjeld Beeks（2021）]]、[[kraemer-2023-radiative-decay-229th-isomer|Sandro Kraemer（2023）]]、[[yamaguchi-2024-laser-spectroscopy-th229-triply-charged|Atsushi Yamaguchi（2024）]]
- **电子诱发异能态耗散的两种机制**　电子俘获模型要指定离子空穴和共振条件，非弹性电子散射模型的初末电子均在连续谱。将激发截面换算成净耗散率还需中间态绕过异能态的分支。 [[gargiulo-2022-neec-excited-ions|Simone Gargiulo（2022）]]、[[li-2026-isomer-depletion-neies|Ziwen Li（2026）]]
- **¹³⁰Sn 微秒异能态的退激路径**　2001 年评价将 2434.79 keV 异能态暂定为 10⁺，并列出通往候选 8⁺ 态的 96.54 keV E2 跃迁。估算部分衰变率还要计入内转换。 [[nndc-130sn-adopted-2001-snapshot-20261113|Balraj Singh（2001）]]
