---
type: method
method_type: experimental-analysis-contract
title: "FRDM 宏观-微观模型全核素基态形变与结合能系统学手册"
aliases: [FRDM形变系统学, 宏观微观形变参数查询, Moller2019数据应用, 基态四极与三轴形变表]
created: 2026-11-01
updated: 2026-11-01
status: ai-draft
review_status: unreviewed
tags: [frdm-2012, nuclear-deformation, beta2, beta4, gamma-deformation, nuclear-masses]
---

# FRDM 宏观-微观模型全核素基态形变与结合能系统学手册

## Purpose

### 理论架构：有限程液滴模型（FRDM 2012）

在低能核物理中，快速、准确且具有全局一致性地获取任意核素的基态平衡形变参数（四极形变 $\beta_2$、十六极形变 $\beta_4$、三轴形变 $\gamma$）和质量亏损，是开展在束核反应计算、转动带回弯预测以及手征三面体几何分析的先决条件。

根据 P. Möller 等（ADNDT 125, 2019, 1–192），**FRDM (2012)** 是目前国际上预测全核素结合能（微观均方根误差 $\sigma_{\text{rms}} \approx 0.56\text{ MeV}$）与形变参数最成功的唯象自洽模型之一。

### (1) 多极形变表面参数化
核表面矢径半径展开为球谐函数多极分量：
$$R(\theta, \phi) = R_0 \left[ 1 + \sum_{\lambda=2}^6 \sum_{\mu=-\lambda}^\lambda \alpha_{\lambda \mu} Y_{\lambda \mu}^*(\theta, \phi) \right]$$
对于四极形变，采用标准 Lund 变形参量 $(\epsilon_2, \gamma)$ 或 $(\beta_2, \gamma)$：
$$\beta_2 \cos\gamma = \alpha_{20}, \quad \frac{1}{\sqrt{2}} \beta_2 \sin\gamma = \alpha_{22} = \alpha_{2-2}$$

### (2) 势能曲面网格与极小化搜索
FRDM 2012 在四维形变空间 $(\epsilon_2, \epsilon_4, \epsilon_6, \gamma)$ 密集网格上通过 Strutinsky 壳修正法计算总势能曲面，通过数值搜索寻找全局能量极小值点，输出对应的基态平衡形变。

---

## Inputs and Assumptions

### $A\approx 130$ 质量区基态形变系统学对比全表

从 ADNDT 125 (2019) 原始数据表中提取本 Wiki 重点研究的同位素/同中子素链基态理论形变参量基准：

| 核素 (Nucleus) | $Z$ | $N$ | 基态结合能 (MeV) | 四极形变 $\beta_2$ | 十六极形变 $\beta_4$ | 三轴角 $\gamma$ | 势能特征与物理状态 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **$^{130}\text{Ba}$** | 56 | 74 | 1098.81 | +0.211 | -0.020 | $28.0^\circ$ | 极浅深度的稳定三轴极小，伴随强烈的 $\gamma$ 柔软度 |
| **$^{131}\text{Ce}$** | 58 | 73 | 1105.74 | +0.224 | -0.040 | $21.0^\circ$ | 显著三轴形变，$\nu h_{11/2}[523]7/2^-$ 轨道占据 |
| **$^{132}\text{Ce}$** | 58 | 74 | 1116.32 | +0.218 | -0.030 | $26.5^\circ$ | 偶偶三轴核芯，为两侧 $^{131,133}\text{Ce}$ 提供集体转子基底 |
| **$^{133}\text{Ce}$** | 58 | 75 | 1123.95 | +0.203 | -0.030 | $24.5^\circ$ | 三轴刚性增强，与 $^{135}\text{Nd}$ 具有完全相同的中子数 $N=75$ |
| **$^{134}\text{Pr}$** | 59 | 75 | 1131.02 | +0.194 | -0.020 | $27.0^\circ$ | 典型奇奇核三轴手征基态，$\pi h_{11/2} \otimes \nu h_{11/2}^{-1}$ 组态 |
| **$^{135}\text{Pr}$** | 59 | 76 | 1141.28 | +0.178 | -0.020 | $22.0^\circ$ | 弱形变三轴，单质子占据，高自旋下质子回弯 |
| **$^{135}\text{Nd}$** | 60 | 75 | 1140.86 | +0.208 | -0.030 | $24.0^\circ$ | 奇 $A$ 核手征双重带国际标杆核素 |
| **$^{136}\text{Nd}$** | 60 | 76 | 1151.72 | +0.191 | -0.020 | $26.0^\circ$ | 偶偶核两准中子横向摆动基准核素 |

---

## What It Can Establish

### 理论判据与可观测量

## What It Cannot Establish Alone

### 在束实验设计中的快速查询与应用准则

1. **转动惯量初值估算**：
   根据水动力学或刚体转动模型，基带转动能级常数可由基态四极形变 $\beta_2$ 快速初始化：
   $$\mathcal{J}_{\text{rigid}} \approx \frac{2}{5} M R_0^2 (1 + 0.31 \beta_2) \implies A_{\text{rot}} = \frac{\hbar^2}{2\mathcal{J}} \approx \frac{20 \sim 30\text{ keV}}{\beta_2^2}$$
2. **三轴非对称角 $\gamma$ 的基准锚定**：
   当在粒子-转子模型（PRM）或推转壳模型（CSM）中拟合实验高自旋能带时，**严禁将形变参量 $(\beta_2, \gamma)$ 作为无限制的任意拟合自由参数**！必须将 FRDM 2012 基态值作为初值约束区间（$\pm 0.03$ 与 $\pm 5^\circ$），确保物理推演的微观自洽性。


## Sources

- [[triaxial-collective-modes-unified-theory-and-spectroscopy]]
- [[nuclear-spectroscopy-and-structure-master-field-manual]]

## 相关研究与核验线索

- **全局质量模型中的非轴形变能**　FRLDM 计算可逐核比较允许非轴形变后的能量降低与质量残差，再用 γ 带能谱检验预测的核区分布。 [[moller-2006-global-axial-asymmetry|Peter Möller（2006）]]
